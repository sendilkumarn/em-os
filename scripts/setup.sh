#!/usr/bin/env sh
set -eu

ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$ROOT_DIR"

LINK_CLAUDE=0
INSTALL_HOOKS=0
INIT_PROFILE=0
FORCE=0

usage() {
  cat <<'EOF'
Usage: ./scripts/setup.sh [options]

Initialize EM OS locally:
  - Creates gitignored local/inbox/ and local/scratch/ directories
  - Links skills/em-* into .agents/skills/ (Codex, Antigravity, open Agent Skills standard)

Options:
  --claude    Also link skills into .claude/skills/ (Claude Code)
  --hooks     Install git pre-commit hook running scripts/check.py --staged
  --profile   Scaffold local/manager-profile.md from templates/manager-profile.md
  --force     Overwrite existing pre-commit hook if present
  -h, --help  Show this help message
EOF
}

while [ "$#" -gt 0 ]; do
  case "$1" in
    --claude) LINK_CLAUDE=1 ;;
    --hooks) INSTALL_HOOKS=1 ;;
    --profile) INIT_PROFILE=1 ;;
    --force) FORCE=1 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage >&2; exit 2 ;;
  esac
  shift
done

# 1. Create gitignored local scratch directories
mkdir -p local/inbox local/scratch
echo "Ready: local/inbox/ and local/scratch/ (gitignored)"

# 2. Link skills into target agent directories
link_skills() {
  target_dir="$1"
  mkdir -p "$target_dir"
  linked=0
  for skill_file in skills/em-*/SKILL.md; do
    [ -f "$skill_file" ] || continue
    folder=${skill_file%/SKILL.md}
    name=${folder##*/}
    dest="$target_dir/$name"
    if [ ! -e "$dest" ] && [ ! -L "$dest" ]; then
      ln -s "../../$folder" "$dest"
      linked=$((linked + 1))
    fi
  done
  echo "Linked $linked skill(s) into $target_dir/"
}

link_skills ".agents/skills"
if [ "$LINK_CLAUDE" -eq 1 ]; then
  link_skills ".claude/skills"
fi

# 3. Optional local manager profile
if [ "$INIT_PROFILE" -eq 1 ]; then
  if [ ! -f "local/manager-profile.md" ]; then
    cp templates/manager-profile.md local/manager-profile.md
    echo "Created local/manager-profile.md (gitignored)"
  else
    echo "Exists: local/manager-profile.md (kept untouched)"
  fi
fi

# 4. Optional git pre-commit hook
if [ "$INSTALL_HOOKS" -eq 1 ]; then
  if [ ! -d ".git" ]; then
    echo "Skipped --hooks: not a git repository yet. Run 'git init' first, then re-run with --hooks." >&2
  else
    hook_path=".git/hooks/pre-commit"
    if [ -e "$hook_path" ] && [ "$FORCE" -ne 1 ]; then
      echo "Skipped --hooks: $hook_path already exists (re-run with --force to replace)." >&2
    else
      mkdir -p .git/hooks
      cat <<'EOF' > "$hook_path"
#!/usr/bin/env sh
set -eu
python3 scripts/check.py --staged
EOF
      chmod +x "$hook_path"
      echo "Installed git pre-commit hook at $hook_path"
    fi
  fi
fi

echo "Done. Run 'python3 scripts/check.py' to verify the workspace."
