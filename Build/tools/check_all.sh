#!/usr/bin/env bash
# Run every free check that CI runs, in one command, from the repo root.
# No model calls: the model keys are unset for the whole run.
#
#   tools/check_all.sh            all checks
#   tools/check_all.sh --quick    skip the frontend and the slowest engine suites
#
# Needs Python 3.11+, Node 20+, and the engine requirements:
#   pip install -r engine/m1/requirements.txt -r engine/m4/requirements.txt \
#     -r engine/provider/requirements.txt -r engine/m8/requirements.txt \
#     -r engine/api/requirements.txt pytest-xdist

set -u
cd "$(git rev-parse --show-toplevel)"
unset ANTHROPIC_API_KEY AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY AWS_SESSION_TOKEN

quick=0
[ "${1:-}" = "--quick" ] && quick=1

passed=()
failed=()

run() {
  local name="$1"; shift
  printf '%-44s ' "$name"
  local log start rc
  log="$(mktemp)"
  start=$(date +%s)
  "$@" >"$log" 2>&1
  rc=$?
  if [ $rc -eq 0 ]; then
    printf 'ok    (%ss)\n' "$(( $(date +%s) - start ))"
    passed+=("$name")
  else
    printf 'FAIL  (%ss)\n' "$(( $(date +%s) - start ))"
    tail -15 "$log" | sed 's/^/    /'
    failed+=("$name")
  fi
  rm -f "$log"
}

pyt() { python -m pytest "$@" -q -p no:cacheprovider; }

run "compiled packages (restore)"            python -m engine.m2.cli restore

run "tool tests"                             pyt tools/tests -n auto
run "cited paths resolve"                    python tools/check_paths.py --baseline tools/check_paths_baseline.txt
run "Open-Gaps numbers unique"               python tools/check_open_gaps_numbers.py
run "card containment"                       python tools/check_card_containment.py
run "no embedded world data"                 python tools/check_no_embedded_world_data.py --baseline tools/embedded-world-data-baseline.txt

run "census tests"                           node --test tools/tests/validate_census_*.test.mjs
run "tree text readability"                  python -m engine.m1.profile_readability --census
new_release() {
  local base; base="$(mktemp)"
  git show origin/main:cic-website/data/world-census.json >"$base" &&
    node tools/validate-census.mjs --base "$base" --atlas cft-website/index.html --tree cft-website/tree cic-website/data/world-census.json
}
run "census against main (IDs, release)"     new_release
run "spelling (files changed from main)"     python tools/check_spelling.py --base origin/main --enforce
run "live commentary (changed from main)"    python tools/check_live_commentary.py --base origin/main --enforce
run "tree site builds"                       node tools/build_tree_site.mjs
run "atlas (full)"                           python -m engine.m6.cli atlas-check
run "tree site tests"                        node --test cic-worker/worker.test.mjs Build/tools/generate_tree_pages.test.mjs tools/tests/slim_map_data.test.mjs
tree_pages_match() {
  node Build/tools/generate_tree_pages.mjs >/dev/null &&
    git diff --exit-code --stat -- cft-website/tree cft-website/sitemap.xml cft-website/robots.txt cic-website/sitemap.xml
}
run "tree pages match their generator"       tree_pages_match

for s in corpus_map_merge works_registry author_ids texts_registry renderings; do
  run "library: $s"                          python "cic/engine/$s.py" --check
done

world_gates() {
  local rc=0 code
  for code in $(ls records); do
    [ "$code" = worlds ] && continue
    [ -d "records/$code" ] || continue
    python -m engine.m10.cli records "$code" || rc=1
  done
  return $rc
}
run "world record gates"                     world_gates

run "cross-world tests"                      pyt Build/worlds/_cross-world/tests_gen_needs_ruling.py Build/worlds/_cross-world/tests_gen_wants_register.py
run "cross-world check"                      python -m engine.m1.cross_world
run "M9 waiver check"                        python -m engine.m9.cli check
run "seal isolation"                         python -m engine.canon.check_seal_isolation
run "admission conform"                      python -m engine.m3.admission_conform
run "M6 check"                               python -m engine.m6.cli check
run "package staleness"                      python -m engine.m2.cli staleness-check
run "site staleness"                         python -m engine.m2.site_cli staleness-check

suites="tests canon/tests m1/tests m2/tests m3/tests m5/tests m6/tests m8/tests m10 shape/tests provider/tests deeper/tests accounts/tests"
[ $quick -eq 0 ] && suites="$suites m4/tests m7 m9/tests api/tests"
for d in $suites; do
  run "engine/$d"                            pyt "engine/$d" -n auto
done
if [ $quick -eq 0 ]; then
  run "engine/api/tests (Go Deeper on)"      env CIC_TEST_DEEPER=1 python -m pytest engine/api/tests -q -n auto -p no:cacheprovider
  frontend() { (cd cic-poc/frontend && npm ci --silent && npx tsc --noEmit && npm test --silent); }
  run "frontend: install, types, tests"      frontend
fi

echo
echo "${#passed[@]} passed, ${#failed[@]} failed"
for f in "${failed[@]}"; do echo "  FAIL: $f"; done
[ ${#failed[@]} -eq 0 ]
