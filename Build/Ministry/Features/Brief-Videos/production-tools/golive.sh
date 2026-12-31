#!/bin/bash
# golive.sh <pr> <sha> <slug> <title>: merge once every check is green, then wait for the page
R=repos/mchadwick25-droid/CIC-Project
for i in $(seq 1 60); do
 J=$(gh api "$R/commits/$2/check-runs?per_page=100" --jq '[.check_runs[]|select(.status!="completed")]|length as $p|"\($p)"'); B=$(gh api "$R/commits/$2/check-runs?per_page=100" --jq '[.check_runs[]|select(.conclusion!=null and .conclusion!="success" and .conclusion!="skipped" and .conclusion!="neutral")|.name]|join(",")'); N=$(gh api "$R/commits/$2/check-runs?per_page=100" --jq '.total_count')
 [ -n "$B" ] && { echo "FAILED CHECKS: $B"; exit 1; }
 [ "$J" = 0 ] && [ "$N" -ge 20 ] && break; sleep 10
done
[ "$J" = 0 ] || { echo "checks not finished"; exit 1; }
gh api "$R/commits/$2/check-runs?per_page=100" --jq '[.check_runs[]|.conclusion]|group_by(.)|map("\(.[0]) \(length)")|join(", ")'
gh api -X PUT $R/pulls/$1/merge -f merge_method=merge -f sha=$2 --jq '"merged \(.merged) \(.sha[:8])"' || exit 1
for s in ${@:3}; do for i in $(seq 1 90); do curl -sL -m 8 https://www.churchfamilytree.com/video/$s | grep -q ": sources and pictures" && { echo "LIVE $s $(date -u +%T)"; break; }; sleep 10; done; done
