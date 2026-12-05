"""Count the reports on one brief and keep its record (steps/coordinator.md).

    python checks/tally.py <brief folder> start <kind>
    python checks/tally.py <brief folder> plan | brief
    python checks/tally.py <brief folder> recheck <plan|brief>
    python checks/tally.py <brief folder> usage <hand> <tokens>
    python checks/tally.py <brief folder> ruling <plan|brief>
    python checks/tally.py <brief folder> outcome <released|exception|pulled-back>
    python checks/tally.py --judged <judged folder>
    python checks/tally.py --lessons <work folder>

`plan` and `brief` each record one full round in `Record.json` and print PASS,
MEND, PLAN, FIXES or MARK with the counts behind it. The plan and the brief have
three full rounds each. `recheck` records the one check of the fixes that follows
the third and prints PASS or MARK. `ruling` records one more round Mark has ordered.
`--judged` sets each check's answers beside Mark's verdicts (steps/judged-set.md).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_brief  # noqa: E402

SEATS = ("scholar", "pastor", "teacher", "reassessing", "seeker", "skeptic")
ROUNDS = 3
SEVERAL = 3
TELLING = 110
PLAN_WORDS = 1200
OUTCOMES = ("released", "exception", "pulled-back")
HEADER_LINE = re.compile(r"^(\w+):\s*(.*)$")
FINDING_ROW = re.compile(r"^\|\s*(\d+(?:\s*,\s*\d+)*)\s*\|")


def header(path: Path) -> dict[str, str]:
    """The `key: value` lines a report opens with."""
    found: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        match = HEADER_LINE.match(line.strip())
        if match:
            found[match.group(1)] = match.group(2).strip().lower()
        elif found and line.strip() and not line.startswith("```"):
            break
    return found


def bars(text: str) -> set[int]:
    return {int(n) for n in re.findall(r"\d+", text)}


def finding_rows(path: Path) -> list[set[int]]:
    return [bars(m.group(1)) for line in path.read_text(encoding="utf-8").splitlines() if (m := FINDING_ROW.match(line.strip()))]


def seat_reports(folder: Path, stage: str, sub: str = "seats") -> dict[str, Path]:
    return {seat: folder / sub / f"{stage}-{seat}.md" for seat in SEATS if (folder / sub / f"{stage}-{seat}.md").exists()}


def seat_faults(reports: dict[str, Path], needs_match: bool = True) -> tuple[list[str], set[int]]:
    """Return (one line for each blocking answer or shared point, the bar numbers cited).

    One seat blocks on a list, on talking down, or on a retelling that does not match.
    A list heard by fewer than SEVERAL seats is mended in the brief; by SEVERAL, it goes back to the plan.
    The writers' story, a broken witness and an episode for part one block when SEVERAL seats give them.
    The rows a seat lists are notes for the author and do not block.
    """
    lines: list[str] = []
    cited: set[int] = set()
    shared: dict[int, set[str]] = {}
    for seat, path in reports.items():
        head = header(path)
        alone = [
            (head.get("story_or_list") == "list", 14, "hears a list"),
            (head.get("talks_down") == "yes", 23, "hears a brief that talks down"),
            (needs_match and head.get("match") != "yes", 10, f"match is {head.get('match') or 'not given'}"),
        ]
        for hit, bar, what in alone:
            if hit:
                lines.append(f"{seat} {what} (bar {bar})")
                cited.add(bar)
        points = [26] if head.get("whose") == "writers" else []
        points += [24] if head.get("witness") == "broken" else []
        points += [10] if head.get("part_one") == "episode" else []
        for bar in points:
            shared.setdefault(bar, set()).add(seat)
    for bar, seats in sorted(shared.items()):
        if len(seats) >= SEVERAL:
            lines.append(f"bar {bar} is heard by {len(seats)} seats: {', '.join(sorted(seats))}")
            cited.add(bar)
    return lines, cited


def source_faults(path: Path) -> tuple[list[str], set[int]]:
    head = header(path)
    lines = [f"{path.name}: {key} {head[key]}" for key in ("not_held", "findings") if head.get(key, "0") != "0"]
    return lines, bars(head.get("bars", "")) if lines else set()


RECHECK = {"plan": "Plan-Recheck.md", "brief": "Recheck.md"}
SECOND = {
    "Plan-Check.md": "Plan-Second-Reading.md",
    "Source-Check.md": "Second-Reading.md",
    "Plan-Recheck.md": "Plan-Recheck-Second-Reading.md",
    "Recheck.md": "Recheck-Second-Reading.md",
}


def standing_faults(folder: Path, report: str) -> tuple[list[str], set[int]]:
    """A source finding counts only once the second reading has failed to overturn it (steps/second-reading.md)."""
    if not source_faults(folder / report)[0]:
        return [], set()
    second = folder / SECOND[report]
    if not second.exists():
        raise SystemExit(f"{report} has findings and {second.name} is not written: run steps/second-reading.md")
    return source_faults(second)


def judge(folder: Path, stage: str, fixes: bool = False) -> tuple[str, list[str]]:
    """Return (PASS, MEND, PLAN or MARK, the lines behind it). `fixes` judges the check of the fixes."""
    report = RECHECK[stage] if fixes else "Plan-Check.md" if stage == "plan" else "Source-Check.md"
    lines, cited = standing_faults(folder, report)
    reports = seat_reports(folder, stage)
    missing = [seat for seat in SEATS if seat not in reports]
    if missing:
        raise SystemExit(f"no {stage} report from: {', '.join(missing)}")
    seat_lines, seat_bars = seat_faults(reports)
    lines += seat_lines
    cited |= seat_bars
    if stage == "plan":
        lines += telling_faults(folder)
    alarms: list[str] = []
    if stage == "brief":
        broken, counted = check_brief.run(folder)
        alarms = [line for line in counted if line.startswith("ALARM")]
        if broken:
            lines.append("check_brief.py: a hard limit is broken (bar 21)")
            cited.add(21)
    if not lines:
        return "PASS", alarms
    if fixes:
        return "MARK", lines + alarms
    lists = sum(1 for line in seat_lines if line.endswith("hears a list (bar 14)"))
    if stage == "plan" or 26 in cited or lists >= SEVERAL:
        return "PLAN", lines + alarms
    return "MEND", lines + alarms


def words_in(text: str) -> int:
    return sum(1 for token in text.split() if re.search(r"[A-Za-z0-9]", token))


def telling_faults(folder: Path) -> list[str]:
    """A part told past TELLING words will not fit its 525; a plan past PLAN_WORDS retells its rows (steps/plan.md)."""
    path = folder / "Short-Telling.txt"
    if not path.exists():
        raise SystemExit("Short-Telling.txt is not written: run steps/plan.md")
    parts = [p for p in re.split(r"(?m)^Part \d+\b.*$", path.read_text(encoding="utf-8")) if p.strip()]
    counts = [words_in(part) for part in parts]
    plan = words_in((folder / "Plan.md").read_text(encoding="utf-8")) if (folder / "Plan.md").exists() else 0
    long_plan = [f"Plan.md has {plan} words ({PLAN_WORDS} at most): it retells its rows (steps/plan.md)"] if plan > PLAN_WORDS else []
    return long_plan + [
        f"part {n} of the short telling has {words} words ({TELLING} at most): the part will not fit (Length.md)"
        for n, words in enumerate(counts, 1)
        if words > TELLING
    ]


def read_record(folder: Path) -> dict:
    return json.loads((folder / "Record.json").read_text(encoding="utf-8"))


def write_record(folder: Path, record: dict) -> None:
    (folder / "Record.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")


def round_of(folder: Path, side: str, fixes: bool = False) -> int:
    """Each side has ROUNDS full rounds, then one check of the fixes (steps/coordinator.md, Rounds)."""
    record = read_record(folder)
    ordered = record.get("ordered", {}).get(side, 0)
    stage = f"{side} recheck" if fixes else side
    used = sum(1 for r in record["rounds"] if r["stage"] == stage)
    limit = (1 if fixes else ROUNDS) + ordered
    if used >= limit:
        print(f"MARK: the {side}'s {'check of the fixes is' if fixes else f'{limit} rounds are'} used. No further round is tried.")
        return 1
    word, lines = judge(folder, side, fixes)
    if not fixes and word != "PASS" and used + 1 >= limit:
        lines.append(f"round {limit} of {limit} for the {side} is used")
        word = "MARK" if word == "PLAN" and side == "brief" else "FIXES"
    record["rounds"].append({"stage": stage, "result": word})
    if side == "brief":
        record["parts"] = len(check_brief.parts_of(folder)[1])
    write_record(folder, record)
    print(f"{word}: {'the check of the fixes' if fixes else f'round {used + 1} of {limit}'} for the {side}")
    print("\n".join(lines))
    return 0 if word == "PASS" else 1


def judged(root: Path) -> int:
    """For each sitting (a `seats*` folder), count the verdicts its seats, the source check and the script reach."""
    reached: dict[str, list[int]] = {}
    for folder in sorted(p for p in root.iterdir() if (p / "Verdict.md").exists()):
        verdict = header(folder / "Verdict.md")
        base: list[str] = []
        if (folder / "Source-Check.md").exists():
            base += standing_faults(folder, "Source-Check.md")[0]
        if check_brief.run(folder)[0]:
            base.append("check_brief.py: a hard limit is broken")
        for sitting in sorted(p.name for p in folder.iterdir() if p.is_dir() and p.name.startswith("seats")):
            reports = seat_reports(folder, "brief", sitting)
            lines = base + seat_faults(reports, needs_match=False)[0]
            want = verdict.get("verdict")
            heard = [header(path) for path in reports.values()]
            named = all(
                any(head.get(key) == value for head in heard)
                for key, value in (("talks_down", "yes"), ("story_or_list", "list"), ("witness", "broken"))
                if verdict.get(key) == value
            )
            hit = (bool(lines) and named) if want == "failed" else not lines if want == "good" else None
            score = reached.setdefault(sitting, [0, 0])
            if hit is not None:
                score[0] += hit
                score[1] += 1
            mark = {True: "reached", False: "MISSED", None: "for Mark's eye"}[hit]
            print(f"{folder.name} [{sitting}] Mark: {want}; checks: {'blocked' if lines else 'passed'}; {mark}")
            for line in lines:
                print(f"    {line}")
    for sitting, (hits, total) in reached.items():
        print(f"{sitting}: reached {hits} of {total} good and failed verdicts")
    return 0


def lessons(work: Path) -> int:
    """Print each bar line cited in more than one brief under `work`, as a table for Mark to rule on."""
    cited: dict[int, set[str]] = {}
    for folder in sorted(p for p in work.iterdir() if (p / "Record.json").exists()):
        found: set[int] = set()
        for name in ("Plan-Check.md", "Source-Check.md", "Plan-Recheck.md", "Recheck.md"):
            if (folder / name).exists():
                found |= source_faults(folder / name)[1]
        for stage in ("plan", "brief"):
            found |= seat_faults(seat_reports(folder, stage))[1]
        for bar in found:
            cited.setdefault(bar, set()).add(folder.name)
    print("| Bar line | Briefs | Mark's ruling |\n|---|---|---|")
    for bar, slugs in sorted(cited.items()):
        if len(slugs) > 1:
            print(f"| {bar} | {', '.join(sorted(slugs))} | |")
    return 0


def main(argv: list[str]) -> int:
    if len(argv) == 3 and argv[1] == "--judged":
        return judged(Path(argv[2]))
    if len(argv) == 3 and argv[1] == "--lessons":
        return lessons(Path(argv[2]))
    if len(argv) < 3:
        print(__doc__)
        return 2
    folder, command, rest = Path(argv[1]), argv[2], argv[3:]
    if command == "start" and len(rest) == 1:
        folder.mkdir(parents=True, exist_ok=True)
        write_record(folder, {"kind": rest[0], "parts": None, "rounds": [], "outcome": "", "usage": {}})
        return 0
    if command in ("plan", "brief") and not rest:
        return round_of(folder, command)
    if command == "recheck" and rest in (["plan"], ["brief"]):
        return round_of(folder, rest[0], fixes=True)
    record = read_record(folder)
    if command == "usage" and len(rest) == 2:
        record["usage"][rest[0]] = record["usage"].get(rest[0], 0) + int(rest[1])
    elif command == "ruling" and rest in (["plan"], ["brief"]):
        record.setdefault("ordered", {})[rest[0]] = record.get("ordered", {}).get(rest[0], 0) + 1
    elif command == "outcome" and rest and rest[0] in OUTCOMES:
        record["outcome"] = rest[0]
    else:
        print(__doc__)
        return 2
    write_record(folder, record)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
