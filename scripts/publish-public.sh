#!/usr/bin/env bash
#
# publish-public.sh — sync this private vault's PUBLIC content to
# github.com/younggulsong/my-wiki, always stripping the investing domain.
#
# What it does:
#   1. clones/pulls the public repo into a work dir
#   2. rebuilds its wiki/ from this local vault, MINUS all investing content
#   3. regenerates the knowledge-graph image
#   4. runs a HARD safety grep — aborts if any investing marker survives
#   5. shows the diff and, on confirmation, commits + pushes
#
# The public repo stays the source of truth for README, LICENSE, the deploy
# workflow, and assets — this script only refreshes the notes + graph.
#
# Usage:  ./scripts/publish-public.sh
set -euo pipefail

REPO_URL="https://github.com/younggulsong/my-wiki.git"
LOCAL="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"   # this private vault
WORK="${TMPDIR:-/tmp}/my-wiki-publish"
MARKERS='investing|투자|auto_trader|trend_sensor|KRX|Upbit|퀀트|백테스트|공매도'

echo "▶ vault:  $LOCAL"
echo "▶ public: $REPO_URL"

# 1. fresh checkout of the public repo -----------------------------------------
rm -rf "$WORK"
git clone -q "$REPO_URL" "$WORK"

# 2. rebuild wiki/ from local, stripping investing -----------------------------
rm -rf "$WORK/wiki"
mkdir -p "$WORK/wiki/concepts" "$WORK/wiki/moc" "$WORK/wiki/sources"

# concept notes: skip any whose frontmatter domain includes "investing"
for f in "$LOCAL"/wiki/concepts/*.md; do
  if head -20 "$f" | grep -m1 '^domain:' | grep -qi 'investing'; then continue; fi
  cp "$f" "$WORK/wiki/concepts/"
done

# MOCs: skip the Investing MOC
for f in "$LOCAL"/wiki/moc/*.md; do
  [[ "$(basename "$f")" == "Investing"* ]] && continue
  cp "$f" "$WORK/wiki/moc/"
done

# sources: skip investing-domain / trading sources
for f in "$LOCAL"/wiki/sources/*.md; do
  if head -20 "$f" | grep -m1 '^domain:' | grep -qi 'investing'; then continue; fi
  if grep -qiE "$MARKERS" "$f"; then continue; fi
  cp "$f" "$WORK/wiki/sources/"
done

# index.md: drop the "## 개념 — Investing" block, then any residual marker lines
awk 'BEGIN{skip=0}
     /^## / && $0 ~ /Investing/ {skip=1}
     /^## / && $0 !~ /Investing/ {skip=0}
     !skip {print}' "$LOCAL/wiki/index.md" \
  | grep -viE "$MARKERS" > "$WORK/wiki/index.md"

# log.md: drop whole "## [...]" entry blocks that mention any marker
awk -v pat="$MARKERS" '
     /^## / { # flush previous block
       if (block != "" && !(block ~ pat)) printf "%s", block
       block=""
     }
     { block = block $0 ORS }
     END { if (block != "" && !(block ~ pat)) printf "%s", block }' \
     "$LOCAL/wiki/log.md" > "$WORK/wiki/log.md"

# 3. regenerate the knowledge graph -------------------------------------------
if command -v python3 >/dev/null && python3 -c 'import networkx,matplotlib,numpy' 2>/dev/null; then
  ( cd "$WORK" && python3 scripts/knowledge_graph.py )
else
  echo "⚠ skipping graph regen (need: pip install networkx matplotlib numpy)"
fi

# 4. HARD safety gate ----------------------------------------------------------
echo "▶ safety scan for investing markers…"
if grep -rniE "$MARKERS" "$WORK" --include="*.md" 2>/dev/null; then
  echo "✘ ABORT: investing markers found above. Nothing pushed."
  exit 1
fi
echo "✓ clean — no investing content"

# 5. review + push -------------------------------------------------------------
cd "$WORK"
git add -A
if git diff --cached --quiet; then
  echo "✓ public repo already up to date. Nothing to do."
  exit 0
fi
echo "▶ staged changes:"
git diff --cached --stat
read -r -p "Push these to $REPO_URL ? [y/N] " ans
if [[ "${ans:-N}" =~ ^[Yy]$ ]]; then
  git commit -q -m "Sync wiki content from vault ($(date +%Y-%m-%d))"
  git push -q origin main
  echo "✓ pushed."
else
  echo "✗ aborted by user. Work tree left at: $WORK"
fi
