#!/bin/sh
# Read-only copy of the Library in library/. With file names, fetches those texts.
set -e
cd "$(dirname "$0")"
if [ ! -d library/.git ]; then
  git clone -q --depth 1 --filter=blob:none --no-checkout -b main "$(git remote get-url origin)" library
  git -C library remote set-url --push origin no-push
  git -C library sparse-checkout set --no-cone \
    '/cic/**' '!/cic/texts/*.txt' '/records/**' '!/records/*/voice_craft/**' '/cic-website/data/**' \
    '/Build/worlds/_cross-world/dossiers/**' \
    '/Build/worlds/*/*Doc*06*exicon*.md' '/Build/worlds/*/Lexicon-Chunks/**' \
    '/Build/Ministry/Features/Church-Family-Tree/Tradition-Briefs/**/Research.md'
  git -C library checkout -q
fi
for f in "$@"; do
  git -C library sparse-checkout add "/cic/texts/$f"
  ls "library/cic/texts/$f"
done
