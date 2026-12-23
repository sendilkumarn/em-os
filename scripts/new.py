#!/usr/bin/env python3
"""Zero-dependency scaffolder for EM OS records.

Creates dated Markdown records from templates/ and keeps folder index tables in sync.
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.strip().lower()).strip("-")
    if not slug:
        raise ValueError("Slug must contain at least one alphanumeric character.")
    return slug


def title_from_slug(slug: str) -> str:
    return " ".join(part.capitalize() for part in slug.split("-"))


def parse_date(raw: str | None) -> dt.date:
    if not raw:
        return dt.date.today()
    return dt.date.fromisoformat(raw)


def current_quarter(day: dt.date) -> str:
    q = (day.month - 1) // 3 + 1
    return f"{day.year}-Q{q}"


def monday_of(day: dt.date) -> dt.date:
    return day - dt.timedelta(days=day.weekday())


def write_new(path: Path, content: str, force: bool) -> None:
    if path.exists() and not force:
        print(f"Refusing to overwrite existing file: {path.relative_to(ROOT)} (pass --force to overwrite)", file=sys.stderr)
        sys.exit(1)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"Created {path.relative_to(ROOT)}")


def insert_table_row(index_path: Path, section_heading: str | None, row: str, filename: str) -> None:
    text = index_path.read_text(encoding="utf-8")
    if filename in text:
        print(f"Index already references {filename}; left {index_path.relative_to(ROOT)} unchanged.")
        return

    lines = text.splitlines()
    start_idx = 0
    if section_heading:
        for i, line in enumerate(lines):
            if line.strip() == section_heading:
                start_idx = i + 1
                break

    insert_at = None
    in_table = False
    for i in range(start_idx, len(lines)):
        stripped = lines[i].strip()
        if stripped.startswith("## ") and section_heading:
            break
        if stripped.startswith("|"):
            in_table = True
            insert_at = i + 1
        elif in_table:
            break

    if insert_at is None:
        lines.append(row)
    else:
        lines.insert(insert_at, row)

    index_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Updated {index_path.relative_to(ROOT)}")


def cmd_week(args: argparse.Namespace) -> None:
    ref = parse_date(args.date)
    mon = monday_of(ref)
    today = dt.date.today().isoformat()
    mon_str = mon.isoformat()
    tpl = (ROOT / "templates/weekly-review.md").read_text(encoding="utf-8")
    content = (
        tpl.replace("week_of: YYYY-MM-DD", f"week_of: {mon_str}")
        .replace('team: ""', f'team: "{args.team}"')
        .replace("reviewed_on: YYYY-MM-DD", f"reviewed_on: {today}")
        .replace("# Week of [Monday date]", f"# Week of {mon_str}")
    )
    write_new(ROOT / "cadence" / f"{mon_str}-weekly.md", content, args.force)


def cmd_project(args: argparse.Namespace) -> None:
    slug = slugify(args.slug)
    title = args.title or title_from_slug(slug)
    today = dt.date.today()
    today_str = today.isoformat()
    quarter = args.quarter or current_quarter(today)
    milestone = args.milestone or (today + dt.timedelta(days=14)).isoformat()

    tpl = (ROOT / "templates/project-brief.md").read_text(encoding="utf-8")
    content = (
        tpl.replace('owner: ""', f'owner: "{args.owner}"')
        .replace("last_verified: YYYY-MM-DD", f"last_verified: {today_str}")
        .replace("next_milestone: YYYY-MM-DD", f"next_milestone: {milestone}")
        .replace("quarter: YYYY-QN", f"quarter: {quarter}")
        .replace("# [Initiative]", f"# {title}")
        .replace("- **YYYY-MM-DD**: Created brief.", f"- **{today_str}**: Created brief.")
    )
    dest = ROOT / "projects" / f"{slug}.md"
    write_new(dest, content, args.force)
    row = f"| [{title}]({slug}.md) | {args.owner or 'TBD'} | proposed | {milestone} | {today_str} |"
    insert_table_row(ROOT / "projects/README.md", "## Active initiatives", row, f"{slug}.md")


def cmd_decision(args: argparse.Namespace) -> None:
    slug = slugify(args.slug)
    title = args.title or title_from_slug(slug)
    day = parse_date(args.date)
    day_str = day.isoformat()
    revisit = args.revisit or (day + dt.timedelta(days=30)).isoformat()

    tpl = (ROOT / "templates/decision.md").read_text(encoding="utf-8")
    content = (
        tpl.replace("date: YYYY-MM-DD", f"date: {day_str}")
        .replace('owner: ""', f'owner: "{args.owner}"')
        .replace("revisit_date: YYYY-MM-DD", f"revisit_date: {revisit}")
        .replace("# [Decision]", f"# {title}")
    )
    filename = f"{day_str}-{slug}.md"
    write_new(ROOT / "decisions" / filename, content, args.force)
    row = f"| {day_str} | [{title}]({filename}) | proposed | {args.owner or 'TBD'} | {revisit} |"
    insert_table_row(ROOT / "decisions/README.md", None, row, filename)


def cmd_incident(args: argparse.Namespace) -> None:
    slug = slugify(args.slug)
    title = args.title or title_from_slug(slug)
    day = parse_date(args.date)
    day_str = day.isoformat()
    next_review = args.next_review or (day + dt.timedelta(days=7)).isoformat()
    severity = args.severity.upper()

    tpl = (ROOT / "templates/incident-follow-up.md").read_text(encoding="utf-8")
    content = (
        tpl.replace('incident_id: ""', f'incident_id: "{args.id}"')
        .replace("date: YYYY-MM-DD", f"date: {day_str}")
        .replace("severity: SEV2 # SEV1 | SEV2 | SEV3", f"severity: {severity}")
        .replace('owner: ""', f'owner: "{args.owner}"')
        .replace("next_review: YYYY-MM-DD", f"next_review: {next_review}")
        .replace("# Incident Follow-up: [Short Title]", f"# Incident Follow-up: {title}")
    )
    filename = f"{day_str}-{slug}.md"
    write_new(ROOT / "operations" / filename, content, args.force)
    row = f"| {day_str} | [{title}]({filename}) | {severity} | open | {args.owner or 'TBD'} | {next_review} |"
    insert_table_row(ROOT / "operations/README.md", "## Incident follow-ups", row, filename)


def cmd_quarter(args: argparse.Namespace) -> None:
    q = args.quarter.upper()
    if not re.match(r"^\d{4}-Q[1-4]$", q):
        print("Quarter must match YYYY-QN (e.g., 2026-Q3).", file=sys.stderr)
        sys.exit(2)
    today_str = dt.date.today().isoformat()
    team = args.team or "Team"
    tpl = (ROOT / "templates/quarterly-plan.md").read_text(encoding="utf-8")
    content = (
        tpl.replace("quarter: YYYY-QN", f"quarter: {q}")
        .replace('owner: ""', f'owner: "{args.owner}"')
        .replace("last_reviewed: YYYY-MM-DD", f"last_reviewed: {today_str}")
        .replace("# [Team] [Year and Quarter] Plan", f"# {team} {q} Plan")
    )
    write_new(ROOT / "cadence" / f"{q}-plan.md", content, args.force)


def cmd_retro(args: argparse.Namespace) -> None:
    q = args.quarter.upper()
    if not re.match(r"^\d{4}-Q[1-4]$", q):
        print("Quarter must match YYYY-QN (e.g., 2026-Q2).", file=sys.stderr)
        sys.exit(2)
    today_str = dt.date.today().isoformat()
    team = args.team or "Team"
    plan_path = ROOT / "cadence" / f"{q}-plan.md"
    plan_ref = f"[{q} plan]({q}-plan.md)" if plan_path.exists() else f"`cadence/{q}-plan.md` (not yet in workspace)"
    tpl = (ROOT / "templates/quarterly-retro.md").read_text(encoding="utf-8")
    content = (
        tpl.replace("quarter: YYYY-QN", f"quarter: {q}")
        .replace('owner: ""', f'owner: "{args.owner}"')
        .replace("reviewed_on: YYYY-MM-DD", f"reviewed_on: {today_str}")
        .replace("# [Team] [Year and Quarter] Retrospective", f"# {team} {q} Retrospective")
        .replace("[Link to `cadence/YYYY-QN-plan.md`]", plan_ref)
    )
    write_new(ROOT / "cadence" / f"{q}-retro.md", content, args.force)


def cmd_profile(args: argparse.Namespace) -> None:
    tpl = (ROOT / "templates/manager-profile.md").read_text(encoding="utf-8")
    write_new(ROOT / "local/manager-profile.md", tpl, args.force)


def main() -> None:
    parser = argparse.ArgumentParser(description="Scaffold EM OS workspace files.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_week = sub.add_parser("week", help="Create a weekly review snapped to Monday")
    p_week.add_argument("--date", help="Any YYYY-MM-DD date in the target week (default: today)")
    p_week.add_argument("--team", default="", help="Team name")
    p_week.add_argument("--force", action="store_true")
    p_week.set_defaults(func=cmd_week)

    p_proj = sub.add_parser("project", help="Create a project brief and update projects/README.md")
    p_proj.add_argument("slug", help="Short kebab-case slug (e.g., billing-migration)")
    p_proj.add_argument("--title", help="Human-readable title")
    p_proj.add_argument("--owner", default="", help="Accountable owner")
    p_proj.add_argument("--quarter", help="Target quarter (e.g., 2026-Q3)")
    p_proj.add_argument("--milestone", help="Next milestone date YYYY-MM-DD")
    p_proj.add_argument("--force", action="store_true")
    p_proj.set_defaults(func=cmd_project)

    p_dec = sub.add_parser("decision", help="Create a dated decision record and update decisions/README.md")
    p_dec.add_argument("slug", help="Short kebab-case title")
    p_dec.add_argument("--title", help="Human-readable title")
    p_dec.add_argument("--owner", default="", help="Decision owner")
    p_dec.add_argument("--date", help="Decision date YYYY-MM-DD (default: today)")
    p_dec.add_argument("--revisit", help="Revisit date YYYY-MM-DD (default: +30d)")
    p_dec.add_argument("--force", action="store_true")
    p_dec.set_defaults(func=cmd_decision)

    p_inc = sub.add_parser("incident", help="Create an incident follow-up and update operations/README.md")
    p_inc.add_argument("slug", help="Short kebab-case title")
    p_inc.add_argument("--title", help="Human-readable title")
    p_inc.add_argument("--id", default="", help="Incident ticket ID (e.g., INC-412)")
    p_inc.add_argument("--severity", default="SEV2", help="SEV1 | SEV2 | SEV3")
    p_inc.add_argument("--owner", default="", help="Follow-up owner")
    p_inc.add_argument("--date", help="Incident date YYYY-MM-DD (default: today)")
    p_inc.add_argument("--next-review", help="Next review date YYYY-MM-DD (default: +7d)")
    p_inc.add_argument("--force", action="store_true")
    p_inc.set_defaults(func=cmd_incident)

    p_q = sub.add_parser("quarter", help="Create a quarterly plan under cadence/")
    p_q.add_argument("quarter", help="Quarter identifier (e.g., 2026-Q3)")
    p_q.add_argument("--owner", default="", help="Planning owner")
    p_q.add_argument("--team", default="", help="Team name")
    p_q.add_argument("--force", action="store_true")
    p_q.set_defaults(func=cmd_quarter)

    p_r = sub.add_parser("retro", help="Create a quarterly retrospective under cadence/")
    p_r.add_argument("quarter", help="Quarter identifier (e.g., 2026-Q2)")
    p_r.add_argument("--owner", default="", help="Retro owner")
    p_r.add_argument("--team", default="", help="Team name")
    p_r.add_argument("--force", action="store_true")
    p_r.set_defaults(func=cmd_retro)

    p_prof = sub.add_parser("profile", help="Scaffold private gitignored local/manager-profile.md")
    p_prof.add_argument("--force", action="store_true")
    p_prof.set_defaults(func=cmd_profile)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
