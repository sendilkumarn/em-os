.PHONY: help setup check check-strict week project decision incident quarter retro profile

help:
	@echo "EM OS commands:"
	@echo "  make setup                                   Create /local folders and link .agents/skills"
	@echo "  make check                                   Validate links, skills, frontmatter, index sync & privacy"
	@echo "  make check-strict                            Same as check, failing on staleness/overdue warnings"
	@echo "  make week [DATE=YYYY-MM-DD] [TEAM=Name]      Scaffold weekly review (snaps to Monday)"
	@echo "  make project SLUG=name [OWNER=...]           Create project brief + index row"
	@echo "  make decision SLUG=name [OWNER=...]          Create dated decision + index row"
	@echo "  make incident SLUG=name [SEV=SEV2]           Create incident follow-up + index row"
	@echo "  make quarter Q=YYYY-QN [TEAM=Name]           Create quarterly plan"
	@echo "  make retro Q=YYYY-QN [TEAM=Name]             Create quarterly retrospective"
	@echo "  make profile                                 Scaffold gitignored local/manager-profile.md"

setup:
	./scripts/setup.sh

check:
	python3 scripts/check.py

check-strict:
	python3 scripts/check.py --strict

week:
	python3 scripts/new.py week $(if $(DATE),--date $(DATE),) $(if $(TEAM),--team "$(TEAM)",)

project:
	@test -n "$(SLUG)" || (echo "Usage: make project SLUG=short-name [OWNER=...]" >&2; exit 2)
	python3 scripts/new.py project "$(SLUG)" $(if $(TITLE),--title "$(TITLE)",) $(if $(OWNER),--owner "$(OWNER)",) $(if $(Q),--quarter "$(Q)",)

decision:
	@test -n "$(SLUG)" || (echo "Usage: make decision SLUG=short-name [OWNER=...]" >&2; exit 2)
	python3 scripts/new.py decision "$(SLUG)" $(if $(TITLE),--title "$(TITLE)",) $(if $(OWNER),--owner "$(OWNER)",)

incident:
	@test -n "$(SLUG)" || (echo "Usage: make incident SLUG=short-name [SEV=SEV2]" >&2; exit 2)
	python3 scripts/new.py incident "$(SLUG)" $(if $(TITLE),--title "$(TITLE)",) $(if $(SEV),--severity "$(SEV)",) $(if $(OWNER),--owner "$(OWNER)",)

quarter:
	@test -n "$(Q)" || (echo "Usage: make quarter Q=2026-Q3 [TEAM=Name]" >&2; exit 2)
	python3 scripts/new.py quarter "$(Q)" $(if $(OWNER),--owner "$(OWNER)",) $(if $(TEAM),--team "$(TEAM)",)

retro:
	@test -n "$(Q)" || (echo "Usage: make retro Q=2026-Q2 [TEAM=Name]" >&2; exit 2)
	python3 scripts/new.py retro "$(Q)" $(if $(OWNER),--owner "$(OWNER)",) $(if $(TEAM),--team "$(TEAM)",)

profile:
	python3 scripts/new.py profile
