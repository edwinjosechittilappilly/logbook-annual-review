#!/usr/bin/env bash
# Logbook installer: links the selfeval skills into your agents' skill folders.
#
#   From a clone:   ./install.sh [--target claude,agents] [--copy] [--dry-run] [--uninstall]
#   Without one:    gh api repos/edwinjosechittilappilly/logbook-annual-review/contents/install.sh \
#                     -H 'Accept: application/vnd.github.raw' | bash
#
# Targets: claude -> ${CLAUDE_CONFIG_DIR:-~/.claude}/skills (Claude Code)
#          agents -> ~/.agents/skills (omp, Codex, Pi and other Agent Skills readers)
# Default: both. --copy copies instead of symlinking (for synced or sandboxed homes).
# Environment: LOGBOOK_REPO (owner/repo), LOGBOOK_HOME (checkout when not run from a clone, default ~/.logbook).
set -euo pipefail

REPO="${LOGBOOK_REPO:-edwinjosechittilappilly/logbook-annual-review}"
TARGETS="claude,agents"
MODE="link"
DRY=0
UNINSTALL=0
MARK=".logbook-installed"

say() { printf '\033[1m==> %s\033[0m\n' "$*"; }
warn() { printf '\033[33mwarning:\033[0m %s\n' "$*" >&2; }
die() {
  printf '\033[31merror:\033[0m %s\n' "$*" >&2
  exit 1
}
run() {
  if [ "$DRY" = 1 ]; then printf '  would: %s\n' "$*"; else "$@"; fi
}

while [ $# -gt 0 ]; do
  case "$1" in
    --target) TARGETS="${2:?--target needs a value}"; shift 2 ;;
    --target=*) TARGETS="${1#*=}"; shift ;;
    --copy) MODE=copy; shift ;;
    --dry-run) DRY=1; shift ;;
    --uninstall) UNINSTALL=1; shift ;;
    -h | --help) awk 'NR > 1 && !/^#/ {exit} NR > 1 {sub(/^# ?/, ""); print}' "$0" 2>/dev/null || true; exit 0 ;;
    *) die "unknown option: $1 (see --help)" ;;
  esac
done

# 1. Find the checkout: this clone, or clone/update into LOGBOOK_HOME.
script_dir=""
if [ -n "${BASH_SOURCE[0]:-}" ] && [ -f "${BASH_SOURCE[0]}" ]; then
  script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
fi
if [ -n "$script_dir" ] && [ -d "$script_dir/skills/selfeval" ]; then
  HOME_DIR="$script_dir"
else
  HOME_DIR="${LOGBOOK_HOME:-$HOME/.logbook}"
  if [ -d "$HOME_DIR/.git" ]; then
    say "Updating $HOME_DIR"
    run git -C "$HOME_DIR" pull --ff-only -q
  elif command -v gh >/dev/null 2>&1; then
    say "Cloning $REPO into $HOME_DIR"
    run gh repo clone "$REPO" "$HOME_DIR" -- -q
  else
    say "Cloning $REPO into $HOME_DIR"
    run git clone -q "https://github.com/$REPO.git" "$HOME_DIR"
  fi
fi

target_dir() {
  case "$1" in
    claude) echo "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills" ;;
    agents) echo "$HOME/.agents/skills" ;;
    *) die "unknown target: $1 (use claude, agents)" ;;
  esac
}

ours() {
  # True when $1 was written by this installer: a symlink into the checkout, or a copy carrying the marker.
  local dest="$1"
  if [ -L "$dest" ]; then
    case "$(readlink "$dest")" in "$HOME_DIR"/skills/*) return 0 ;; esac
    return 1
  fi
  [ -f "$dest/$MARK" ]
}

# 2. Link, copy or remove each skill in each target.
if [ ! -d "$HOME_DIR/skills" ]; then
  # Only reachable in a dry run before the first clone.
  printf '  would: link each folder in %s/skills into %s\n' "$HOME_DIR" "$TARGETS"
  exit 0
fi
skills=()
for d in "$HOME_DIR"/skills/*/; do skills+=("$(basename "$d")"); done

IFS=',' read -r -a targets <<<"$TARGETS"
for t in "${targets[@]}"; do
  dir="$(target_dir "$t")"
  say "${t}: $dir"
  [ "$UNINSTALL" = 1 ] || run mkdir -p "$dir"
  for name in "${skills[@]}"; do
    src="$HOME_DIR/skills/$name"
    dest="$dir/$name"
    if [ -e "$dest" ] || [ -L "$dest" ]; then
      if ! ours "$dest"; then
        warn "$dest exists and is not from Logbook; left alone"
        continue
      fi
      run rm -rf "$dest"
    fi
    [ "$UNINSTALL" = 1 ] && { echo "  removed $name"; continue; }
    if [ "$MODE" = copy ]; then
      run cp -R "$src" "$dest"
      run touch "$dest/$MARK"
    else
      run ln -s "$src" "$dest"
    fi
    echo "  $MODE $name"
  done
done

[ "$UNINSTALL" = 1 ] && { say "Uninstalled"; exit 0; }

# 3. Prerequisites for the scripts. Reported, never installed.
if ! python3 -c 'import sys; sys.exit(sys.version_info < (3, 11))' 2>/dev/null; then
  warn "Python 3.11+ not found: check.py, snapshot.py and init_workspace.py need it"
fi
command -v uv >/dev/null 2>&1 || warn "uv not found: Word copies need it (https://docs.astral.sh/uv/; brew install uv)"

say "Done. Open your agent and say: \"Start my self-evaluation\""
