#!/bin/sh
# Brings the Library's search to this computer and prints how to use it.
set -e
from="repos/mchadwick25-droid/cic-project/contents"
branch="claude/friendly-rubin-mfhxoh"
to="${SECOND_LOOK:-$HOME/second-look}"
mkdir -p "$to"
get() { gh api -H "Accept: application/vnd.github.raw" "$from/$1?ref=$branch" > "$to/${1##*/}"; }
get Sandbox/historical-library/portable/ask.py
get Sandbox/historical-library/portable/recover.py
get Build/Ministry/Features/Historical-Library/Second_Look.md
cat "$to/Second_Look.md"
python3 "$to/ask.py" ready
