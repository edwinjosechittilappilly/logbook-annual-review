# Every command humans, agents and CI use. `make` lists them.

SHELL := /usr/bin/env bash
.SHELLFLAGS := -eu -o pipefail -c
.DEFAULT_GOAL := help
SCRIPTS := skills/selfeval/scripts
EXAMPLE := examples/ai-engineer-2026
# python-docx for build_docx.py, sync_docx.py and their tests; everything else is standard library.
PY := uv run --quiet --python 3.12 --with python-docx python

.PHONY: help install test lint format smoke example images check

help: ## List targets
	@awk 'BEGIN {FS = ":.*## "} /^[a-z-]+:.*## / {printf "  \033[36mmake %-8s\033[0m %s\n", $$1, $$2}' $(MAKEFILE_LIST)

install: ## Link the skills into ~/.claude/skills and ~/.agents/skills
	./install.sh

test: ## Unit tests (no network)
	$(PY) -m unittest discover -s tests -t tests

lint: ## ruff check, ruff format --check, shellcheck
	uvx ruff check skills tests docs
	uvx ruff format --check skills tests docs
	shellcheck install.sh

format: ## Apply ruff formatting
	uvx ruff format skills tests docs

images: ## Regenerate the README SVGs from docs/assets/readme/build.py
	python3 docs/assets/readme/build.py

smoke: ## Installer dry run in a scratch HOME; example workspace passes check.py and builds
	@tmp=$$(mktemp -d); trap 'rm -rf "$$tmp"' EXIT; \
	  HOME=$$tmp ./install.sh --dry-run >/dev/null; \
	  HOME=$$tmp ./install.sh >/dev/null && test -L $$tmp/.claude/skills/selfeval && test -L $$tmp/.agents/skills/selfeval-score; \
	  HOME=$$tmp ./install.sh --uninstall >/dev/null && test ! -e $$tmp/.claude/skills/selfeval; \
	  $(PY) $(SCRIPTS)/check.py $(EXAMPLE) >/dev/null; \
	  $(PY) $(SCRIPTS)/build_docx.py $(EXAMPLE) --out $$tmp/docx >/dev/null && test -s $$tmp/docx/report.docx; \
	  echo "smoke: install, uninstall, check and build ok"

example: ## Rebuild the example's Word copies
	$(PY) $(SCRIPTS)/build_docx.py $(EXAMPLE) --force

check: lint test smoke ## The pre-push gate
