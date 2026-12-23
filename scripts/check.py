#!/usr/bin/env python3
"""Zero-dependency validator for EM OS (Engineering Manager Operating System).

Checks:
  1. Internal Markdown links across tracked files
  2. Skill frontmatter and AGENTS.md / skills/README.md routing consistency
  3. YAML frontmatter and folder index synchronization (projects, decisions, operations, cadence)
  4. Staleness warnings (stale project briefs, past-due decision revisits, overdue weekly follow-ups)
  5. Privacy / HR leak guardrails on tracked user records (supports --staged for git pre-commit)
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

VALID_PROJECT_STATUSES = {
    "proposed",
    "on-track",
    "at-risk",
    "blocked",
    "paused",
    "done",
    "cancelled",
}
ACTIVE_PROJECT_STATUSES = {"proposed", "on-track", "at-risk", "blocked", "paused"}
VALID_DECISION_STATUSES = {"proposed", "accepted", "superseded", "deprecated"}
VALID_INCIDENT_STATUSES = {"open", "monitoring", "closed"}
VALID_QUARTER_STATUSES = {"draft", "agreed", "superseded"}

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")

PRIVACY_FILENAME_PATTERNS = [
    re.compile(r"(^|[-_/])(1on1|1-on-1|one-on-one|pip|perf-review|compensation|salary)([-_/.]|$)", re.I),
]

PRIVACY_CONTENT_PATTERNS = [
    ("performance improvement plan / PIP", re.compile(r"\b(performance improvement plan|PIP)\b")),
    ("compensation / salary figure", re.compile(r"\b(base salary|base pay|merit increase|equity grant|comp band|salary adjustment)\b", re.I)),
    ("performance rating / calibration", re.compile(r"\b(performance rating|calibration rating|exceeds expectations|below expectations|needs improvement)\b", re.I)),
    ("medical / protected leave", re.compile(r"\b(medical leave|FMLA|parental leave dates|sick leave balance)\b", re.I)),
    ("US SSN pattern", re.compile(r"\b\d{3}-\d{2}-\d{4}\b")),
]

# Tracked scaffolding folders exempt from privacy keyword checks (they explain the privacy rules).
PRIVACY_EXEMPT_PREFIXES = ("templates/", "skills/", "docs/", "examples/", "scripts/", ".github/")
PRIVACY_EXEMPT_FILES = {"README.md", "AGENTS.md", "CLAUDE.md", "LICENSE", "CONTRIBUTING.md", "CHANGELOG.md"}


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def parse_frontmatter(text: str) -> tuple[dict[str, str] | None, str]:
    """Parse simple single-level YAML frontmatter (stdlib only)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        return None, text

    data: dict[str, str] = {}
    for raw in lines[1:end_idx]:
        line = raw.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, val = line.split(":", 1)
        val = val.strip()
        # Strip inline YAML comments outside quotes
        if val and val[0] not in ('"', "'") and " #" in val:
            val = val.split(" #", 1)[0].strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in ('"', "'"):
            val = val[1:-1]
        data[key.strip()] = val
    body = "\n".join(lines[end_idx + 1 :])
    return data, body


def parse_date(value: str) -> dt.date | None:
    if not value or not DATE_RE.match(value):
        return None
    try:
        return dt.date.fromisoformat(value)
    except ValueError:
        return None


def strip_code(text: str) -> str:
    """Remove fenced code blocks and inline code spans before scanning links."""
    out: list[str] = []
    in_fence = False
    for line in text.splitlines():
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append(re.sub(r"`[^`]*`", "", line))
    return "\n".join(out)


def check_links(files: list[Path], report: Report) -> None:
    for path in files:
        if path.suffix != ".md" or not path.exists():
            continue
        text = strip_code(path.read_text(encoding="utf-8"))
        for match in LINK_RE.finditer(text):
            raw_target = match.group(1).strip()
            if not raw_target or raw_target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_part = raw_target.split("#", 1)[0].strip()
            if not target_part:
                continue
            resolved = (path.parent / target_part).resolve()
            if not resolved.exists():
                report.error(f"Broken link in {rel(path)}: ({raw_target})")


def check_skills(report: Report) -> None:
    skills_dir = ROOT / "skills"
    if not skills_dir.exists():
        report.error("Missing skills/ directory.")
        return

    agents_text = (ROOT / "AGENTS.md").read_text(encoding="utf-8") if (ROOT / "AGENTS.md").exists() else ""
    skills_readme = (skills_dir / "README.md").read_text(encoding="utf-8") if (skills_dir / "README.md").exists() else ""

    for skill_md in sorted(skills_dir.glob("em-*/SKILL.md")):
        folder_name = skill_md.parent.name
        fm, _ = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        if not fm:
            report.error(f"Missing YAML frontmatter in {rel(skill_md)}")
            continue
        if fm.get("name") != folder_name:
            report.error(f"Skill name '{fm.get('name')}' does not match folder '{folder_name}' in {rel(skill_md)}")
        if not fm.get("description"):
            report.error(f"Missing description in {rel(skill_md)}")
        expected_ref = f"skills/{folder_name}/SKILL.md"
        if expected_ref not in agents_text:
            report.error(f"Skill not routed in AGENTS.md: {expected_ref}")
        if f"{folder_name}/SKILL.md" not in skills_readme:
            report.error(f"Skill not listed in skills/README.md: {folder_name}")


def check_projects(today: dt.date, stale_days: int, report: Report) -> None:
    proj_dir = ROOT / "projects"
    if not proj_dir.exists():
        return
    index_text = (proj_dir / "README.md").read_text(encoding="utf-8") if (proj_dir / "README.md").exists() else ""
    archive_split = index_text.split("## Archive", 1)
    active_section = archive_split[0]
    archive_section = archive_split[1] if len(archive_split) > 1 else ""

    for md in sorted(proj_dir.glob("*.md")):
        if md.name == "README.md":
            continue
        fm, _ = parse_frontmatter(md.read_text(encoding="utf-8"))
        if not fm:
            report.error(f"Missing YAML frontmatter in {rel(md)}")
            continue
        if fm.get("type") != "project":
            report.error(f"Expected 'type: project' in {rel(md)}")
        status = fm.get("status", "")
        if status not in VALID_PROJECT_STATUSES:
            report.error(f"Invalid status '{status}' in {rel(md)}")
        if md.name not in index_text:
            report.error(f"Unindexed project brief (missing from projects/README.md): {rel(md)}")
        elif status in {"done", "cancelled"} and md.name in active_section and md.name not in archive_section:
            report.warn(f"Completed/cancelled project still in Active table: {rel(md)} (status: {status})")

        last_verified = parse_date(fm.get("last_verified", ""))
        if not last_verified:
            report.error(f"Invalid or missing last_verified date (YYYY-MM-DD) in {rel(md)}")
        elif status in ACTIVE_PROJECT_STATUSES:
            age = (today - last_verified).days
            if age > stale_days:
                report.warn(f"Stale project brief ({age}d since last_verified={last_verified}): {rel(md)}")


def check_decisions(today: dt.date, report: Report) -> None:
    dec_dir = ROOT / "decisions"
    if not dec_dir.exists():
        return
    index_text = (dec_dir / "README.md").read_text(encoding="utf-8") if (dec_dir / "README.md").exists() else ""

    for md in sorted(dec_dir.glob("*.md")):
        if md.name == "README.md":
            continue
        fm, _ = parse_frontmatter(md.read_text(encoding="utf-8"))
        if not fm:
            report.error(f"Missing YAML frontmatter in {rel(md)}")
            continue
        if fm.get("type") != "decision":
            report.error(f"Expected 'type: decision' in {rel(md)}")
        status = fm.get("status", "")
        if status not in VALID_DECISION_STATUSES:
            report.error(f"Invalid status '{status}' in {rel(md)}")
        if md.name not in index_text:
            report.error(f"Unindexed decision (missing from decisions/README.md): {rel(md)}")
        if not parse_date(fm.get("date", "")):
            report.error(f"Invalid or missing date (YYYY-MM-DD) in {rel(md)}")
        revisit = parse_date(fm.get("revisit_date", ""))
        if status == "accepted" and revisit:
            days_until = (revisit - today).days
            if days_until < 0:
                report.warn(f"Decision past revisit_date ({revisit}): {rel(md)}")
            elif days_until <= 7:
                report.warn(f"Decision revisit due in {days_until}d ({revisit}): {rel(md)}")


def check_operations(today: dt.date, report: Report) -> None:
    ops_dir = ROOT / "operations"
    if not ops_dir.exists():
        return
    index_text = (ops_dir / "README.md").read_text(encoding="utf-8") if (ops_dir / "README.md").exists() else ""

    for md in sorted(ops_dir.glob("*.md")):
        if md.name == "README.md":
            continue
        fm, _ = parse_frontmatter(md.read_text(encoding="utf-8"))
        if not fm:
            report.error(f"Missing YAML frontmatter in {rel(md)}")
            continue
        if fm.get("type") != "incident-follow-up":
            report.error(f"Expected 'type: incident-follow-up' in {rel(md)}")
        status = fm.get("status", "")
        if status not in VALID_INCIDENT_STATUSES:
            report.error(f"Invalid status '{status}' in {rel(md)}")
        if md.name not in index_text:
            report.error(f"Unindexed incident follow-up (missing from operations/README.md): {rel(md)}")
        next_review = parse_date(fm.get("next_review", ""))
        if status != "closed" and next_review and next_review < today:
            report.warn(f"Open incident follow-up past next_review ({next_review}): {rel(md)}")


def check_cadence(today: dt.date, report: Report) -> None:
    cad_dir = ROOT / "cadence"
    if not cad_dir.exists():
        return
    weekly_files: list[Path] = []
    for md in sorted(cad_dir.glob("*.md")):
        if md.name == "README.md":
            continue
        fm, _ = parse_frontmatter(md.read_text(encoding="utf-8"))
        if not fm:
            report.error(f"Missing YAML frontmatter in {rel(md)}")
            continue
        rtype = fm.get("type", "")
        if rtype == "weekly-review":
            weekly_files.append(md)
            if not parse_date(fm.get("week_of", "")):
                report.error(f"Invalid or missing week_of date in {rel(md)}")
        elif rtype == "quarterly-plan":
            if fm.get("status", "") not in VALID_QUARTER_STATUSES:
                report.error(f"Invalid quarterly-plan status in {rel(md)}")
        elif rtype == "quarterly-retro":
            if not parse_date(fm.get("reviewed_on", "")):
                report.error(f"Invalid or missing reviewed_on date in {rel(md)}")
        else:
            report.error(f"Unexpected cadence record type '{rtype}' in {rel(md)}")

    # Check latest weekly review for overdue open follow-up rows
    if weekly_files:
        latest = weekly_files[-1]
        text = latest.read_text(encoding="utf-8")
        if "## Follow-ups" in text:
            section = text.split("## Follow-ups", 1)[1].split("\n## ", 1)[0]
            for line in section.splitlines():
                if not line.strip().startswith("|") or "---" in line:
                    continue
                cols = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cols) >= 4 and cols[0].lower() != "action":
                    action, owner, due_str, status = cols[0], cols[1], cols[2], cols[3].lower()
                    if status in {"done", "closed", "cancelled", "completed"}:
                        continue
                    if not owner:
                        report.warn(f"Follow-up missing owner in {rel(latest)}: '{action}'")
                    due_date = parse_date(due_str)
                    if due_date and due_date < today:
                        report.warn(f"Overdue follow-up ({due_date}) in {rel(latest)}: '{action}' (owner: {owner or 'NONE'})")


def check_privacy(files: list[Path], report: Report) -> None:
    for path in files:
        if not path.exists() or path.is_dir():
            continue
        rpath = rel(path)
        if rpath.startswith("local/") or rpath.startswith(PRIVACY_EXEMPT_PREFIXES) or rpath in PRIVACY_EXEMPT_FILES:
            continue
        for pat in PRIVACY_FILENAME_PATTERNS:
            if pat.search(rpath):
                report.error(f"Privacy guardrail: filename looks like private people/HR data in tracked folder: {rpath}")
        if path.suffix != ".md":
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for label, pat in PRIVACY_CONTENT_PATTERNS:
            if pat.search(text):
                report.error(
                    f"Privacy guardrail: potential {label} found in tracked file {rpath}. "
                    "Move private people/HR records to an approved HR system or gitignored /local/."
                )


def collect_tracked_markdown() -> list[Path]:
    files: list[Path] = []
    for p in ROOT.rglob("*.md"):
        rpath = rel(p)
        if rpath.startswith(("local/", ".git/", ".agents/", ".claude/")):
            continue
        files.append(p)
    return sorted(files)


def collect_staged_files() -> list[Path]:
    proc = subprocess.run(
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        return collect_tracked_markdown()
    return [ROOT / line.strip() for line in proc.stdout.splitlines() if line.strip()]


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate the EM OS workspace.")
    parser.add_argument("--stale-days", type=int, default=14, help="Days before an active project brief is flagged stale (default: 14)")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero on warnings as well as errors")
    parser.add_argument("--staged", action="store_true", help="Pre-commit mode: validate staged files (privacy + links + skills)")
    parser.add_argument("--no-privacy", action="store_true", help="Skip privacy guardrail checks")
    args = parser.parse_args()

    today = dt.date.today()
    report = Report()

    if args.staged:
        staged = collect_staged_files()
        md_files = [p for p in staged if p.suffix == ".md"]
        check_links(md_files, report)
        if not args.no_privacy:
            check_privacy(staged, report)
    else:
        md_files = collect_tracked_markdown()
        check_links(md_files, report)
        check_skills(report)
        check_projects(today, args.stale_days, report)
        check_decisions(today, report)
        check_operations(today, report)
        check_cadence(today, report)
        if not args.no_privacy:
            check_privacy(md_files, report)

    if report.errors:
        print(f"ERRORS ({len(report.errors)}):")
        for e in report.errors:
            print(f"  [ERROR] {e}")
    if report.warnings:
        print(f"WARNINGS ({len(report.warnings)}):")
        for w in report.warnings:
            print(f"  [WARN]  {w}")
    if not report.errors and not report.warnings:
        scope = "staged files" if args.staged else "workspace"
        print(f"OK: {scope} passed all checks.")

    if report.errors or (args.strict and report.warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
