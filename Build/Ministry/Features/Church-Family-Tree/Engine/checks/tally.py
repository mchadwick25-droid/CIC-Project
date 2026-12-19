"""Count the reports on one brief and keep its record (steps/coordinator.md).

    python checks/tally.py <brief folder> start <kind>
    python checks/tally.py <brief folder> plan | brief | recheck | outside
    python checks/tally.py <brief folder> settled
    python checks/tally.py <brief folder> usage <hand> <tokens> [--continued]
    python checks/tally.py <brief folder> ruling <plan|recheck|outside|replan>
    python checks/tally.py <brief folder> outcome <released|exception|pulled-back>
    python checks/tally.py --judged <judged folder>
    python checks/tally.py --lessons <the Church Family Tree folder>
    python checks/tally.py --waiting <the Church Family Tree folder>

`plan` records a plan test and prints PASS or PLAN: PLAN when both seats fault the plan or the script finds a broken
shape; where one seat faults it, PASS, its objection kept for the writer. A third test is one of the three rounds, and
a plan that fails it prints MARK. `brief` records the one
full check and prints PASS, MEND or MARK. A finding that stops (Bar.md, How findings are given) must be mended;
every other finding, structural ones too, guides the one mend and never stops the brief. `recheck` records the one
narrow recheck of the mend and prints PASS, OPEN or MARK. `outside` records the outside review and the
check of its mend, after a recheck that printed PASS or OPEN or whose MARK Mark settled, and
prints PASS or MARK (steps/outside-review.md). `brief` and `recheck` keep the brief and its
`Evidence.md`, as checked, in `checked/`. `settled` records that Mark chose on each line
still open at the last MARK. Each prints the tokens spent so far, for the final
report; spend never stops a step. `ruling` records one more plan
test, recheck, outside review or re-plan Mark has ordered; a round he orders is beyond the three. `usage --continued` counts, for a hand that runs on,
only the rise since its last report.
`--waiting` prints the waiting list: each Told elsewhere piece whose home does not exist,
with its source lines and the briefs that leave it out (Length.md).
`--judged` sets each check's answers beside Mark's verdicts (steps/judged-set.md).
"""
from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_brief  # noqa: E402
import check_record  # noqa: E402

SEATS = ("scholar", "pastor", "teacher", "reassessing", "seeker", "skeptic")
PLAN_SEATS = ("seeker", "skeptic")
LIMIT = {"plan": 3, "brief": 1, "recheck": 1, "outside": 1}
PLAN_FREE = 2
CHECKS = ("brief", "recheck", "outside")
ROUNDS = 3
STORY_EDIT = "Story-Edit.md"
SOURCE_REPORTS = ("Source-Check.md", "Claims-Check.md")
SEVERAL = 3
STOP = frozenset(range(1, 10)) | {22}
TELLING = 110
STORY_TELLING = 145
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

    One seat blocks on a list, on talking down, on hearing something twice or a jump back, on not staying, or on a retelling that does not match.
    A list heard by fewer than SEVERAL seats is mended in the brief; by SEVERAL, it goes to Mark.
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
            (head.get("once_in_order") == "no", 13, "hears something twice or a jump back in time"),
            (head.get("stay") == "no", 20, "would not stay"),
            (needs_match and head.get("match") != "yes", 10, f"match is {head.get('match') or 'not given'}"),
        ]
        for hit, bar, what in alone:
            if hit:
                lines.append(f"{seat} {what} (bar {bar})")
                cited.add(bar)
        points = [26] if head.get("whose") == "writers" else []
        points += [24] if head.get("witness") == "broken" else []
        points += [11] if head.get("part_one") == "episode" else []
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


def structural(folder: Path, name: str) -> list[str]:
    """The structural findings a report counts: they guide the mend, the plan changed first where they touch it (steps/write.md, Mend)."""
    path = folder / name
    count = header(path).get("structural", "0") if path.exists() else "0"
    return [] if count == "0" else [f"{name}: structural {count}: the plan is changed where it touches, then the text (steps/write.md, Mend)"]


def stopping(path: Path) -> bool:
    """A report stops the brief when a finding it gives is rigor (1 to 9) or a false belief (22), or names no bar (Bar.md, How findings are given)."""
    head = header(path)
    cited = bars(head.get("bars", ""))
    return head.get("not_held", "0") != "0" or bool(cited & STOP) or (head.get("findings", "0") != "0" and not cited)


def sorted_faults(folder: Path, names: tuple[str, ...]) -> tuple[list[str], list[str]]:
    """Return (the reports' findings that stop the brief, those that guide the mend)."""
    stop, guide = report_faults(folder, names)[0], []
    for name in names:
        if not stopping(folder / name):
            guide += [line for line in stop if line.startswith(f"{name}:")]
    return [line for line in stop if line not in guide], guide


def guiding(lines: list[str]) -> list[str]:
    return [f"guides the mend: {line}" for line in lines]


def stops(folder: Path, names: tuple[str, ...]) -> list[str]:
    """Each report's stops: a scene the plan sent to the card that a check holds must come back (Bar.md, How findings are given)."""
    return [f"{name}: stops {header(folder / name)['stops']}, for Mark" for name in names
            if (folder / name).exists() and header(folder / name).get("stops", "0") != "0"]


def report_faults(folder: Path, names: tuple[str, ...]) -> tuple[list[str], set[int]]:
    lines: list[str] = []
    cited: set[int] = set()
    for name in names:
        if not (folder / name).exists():
            raise SystemExit(f"{name} is not written (steps/coordinator.md, The order)")
        found, bars_cited = source_faults(folder / name)
        lines += found
        cited |= bars_cited
    return lines, cited


def needed(folder: Path, stage: str, seats: tuple[str, ...]) -> dict[str, Path]:
    reports = seat_reports(folder, stage)
    missing = [seat for seat in seats if seat not in reports]
    if missing:
        raise SystemExit(f"no {stage} report from: {', '.join(missing)}")
    return {seat: reports[seat] for seat in seats}


def script_faults(folder: Path) -> tuple[list[str], list[str]]:
    """What the two scripts find: a broken limit, and a record out of step with its brief (checks/check_record.py)."""
    broken, counted = check_brief.run(folder)
    alarms = [line for line in counted if line.startswith("ALARM")]
    record = [f"check_record.py: {line}" for line in check_record.run(folder) if not line.startswith("look")]
    return (["check_brief.py: a hard limit is broken (bar 21)"] if broken else []) + record, alarms


def beside_seats(alarms: list[str], reports: dict[str, Path]) -> list[str]:
    """Each alarm with the seats' answer on talking down, which settles it (standard/accessibility.md, The floor)."""
    down = sum(1 for path in reports.values() if header(path).get("talks_down") == "yes")
    return [f"{alarm} (talks down: {down} of {len(reports)} seats)" for alarm in alarms]


def judge(folder: Path, stage: str) -> tuple[str, list[str]]:
    """Return (PASS, PLAN, MEND, OPEN or MARK, the lines behind it) for a plan test, the full check, the recheck or the outside review."""
    if stage == "plan":
        faults = {seat: seat_faults({seat: path})[0] for seat, path in needed(folder, "plan", PLAN_SEATS).items()}
        heard = [line for lines in faults.values() for line in lines]
        shape = came_of_them_faults(folder)
        if shape or all(faults.values()):
            return "PLAN", shape + heard + telling_notes(folder)
        return "PASS", [f"kept for the writer: {line}" for line in heard] + telling_notes(folder)
    if stage == "brief":
        edited = (STORY_EDIT,) if (folder / STORY_EDIT).exists() else ()
        lines, guide = sorted_faults(folder, SOURCE_REPORTS + edited)
        reports = needed(folder, "brief", SEATS)
        broken, alarms = script_faults(folder)
        alarms = beside_seats(alarms, reports)
        lines += broken
        guide = guiding(structural(folder, STORY_EDIT) + guide + seat_faults(reports)[0])
        held = stops(folder, SOURCE_REPORTS)
        if held:
            return "MARK", held + lines + guide + alarms
        return ("MEND" if lines or guide else "PASS"), lines + guide + alarms
    if stage == "outside":
        if not (folder / "Outside-Review.md").exists():
            raise SystemExit("Outside-Review.md is not written: Mark pastes the review there (steps/outside-review.md)")
        answered = check_record.table_after((folder / "Evidence.md").read_text(encoding="utf-8"), "The outside review")[1:]
        name = "Outside-Check.md"
        lines, guide = sorted_faults(folder, (name,)) if answered else ([], [])
        guide = structural(folder, name) + guide if answered else guide
    else:
        name = "Recheck.md"
        lines, guide = sorted_faults(folder, (name,))
    held = stops(folder, ("Recheck.md", "Outside-Check.md"))
    broken, alarms = script_faults(folder)
    lines += broken
    guide = guiding(guide)
    if held:
        return "MARK", held + lines + guide + alarms
    if stage == "outside":
        return ("MARK" if lines else "PASS"), lines + guide + alarms
    return ("OPEN" if lines else "PASS"), lines + guide + alarms


def words_in(text: str) -> int:
    return sum(1 for token in text.split() if re.search(r"[A-Za-z0-9]", token))


def told_short(folder: Path) -> list[int]:
    """The words in each part of the short telling."""
    path = folder / "Short-Telling.txt"
    if not path.exists():
        raise SystemExit("Short-Telling.txt is not written: run steps/plan.md")
    parts = [p for p in re.split(r"(?m)^Part \d+\b.*$", path.read_text(encoding="utf-8")) if p.strip()]
    return [words_in(part) for part in parts]


def plan_length(folder: Path) -> int | None:
    """The length a tradition's plan gives its brief (templates/Plan.md, Length: about <n> words), or None."""
    path = folder / "Plan.md"
    found = re.search(r"Length:\s*about\s*([\d,]+)\s*words", path.read_text(encoding="utf-8")) if path.exists() else None
    return int(found.group(1).replace(",", "")) if found else None


def telling_notes(folder: Path) -> list[str]:
    """Every count in the plan is a flag, given as a note (steps/plan.md, The fit; Length.md).

    The plan past PLAN_WORDS; each part told past TELLING words (a story, STORY_TELLING; a tradition told whole,
    TELLING for each PART_WORDS of the length its plan gives).
    """
    plan = words_in((folder / "Plan.md").read_text(encoding="utf-8")) if (folder / "Plan.md").exists() else 0
    notes = [f"note: Plan.md has {plan} words, past the flag of about {PLAN_WORDS:,}: the plan shows it needs the room (steps/plan.md)"] if plan > PLAN_WORDS else []
    kind = read_record(folder).get("kind")
    tellings = told_short(folder)
    length = plan_length(folder)
    if kind == "story":
        top = STORY_TELLING
    elif kind == "tradition" and len(tellings) == 1 and length:
        top = round(TELLING * length / check_brief.PART_WORDS)
    else:
        top = TELLING
    return notes + [
        f"note: part {n} of the short telling has {words} words, past the flag of about {top}: each piece shows it earns its place, and nothing is cut to fit (Length.md)"
        for n, words in enumerate(tellings, 1)
        if words > top
    ]


def came_of_them_faults(folder: Path) -> list[str]:
    """What came of them is gathered, given its weight in the plan, and its heaviest told in part one (Focus.md; standard/telling.md, Parts)."""
    research = (folder / "Research.md").read_text(encoding="utf-8") if (folder / "Research.md").exists() else ""
    came = [row for row in check_record.table_after(research, "What came of them")[1:] if any(row)]
    if not came:
        return ["Research.md lists nothing under What came of them: what later witnesses carried on and used, heaviest first (Focus.md)"]
    plan = (folder / "Plan.md").read_text(encoding="utf-8") if (folder / "Plan.md").exists() else ""
    out = [] if re.search(r"(?mi)^\|\s*What came of them", plan) else ["Plan.md weights give What came of them no row (steps/plan.md, The weights)"]
    part_one = re.search(r"(?ms)^##\s+Part 1\b(.*?)(?=^##\s)", plan + "\n## ")
    rows_line = re.search(r"(?m)^\*\*Rows\b.*$", part_one.group(1)) if part_one else None
    told = set(check_record.ROW_ID.findall(rows_line.group(0))) if rows_line else set()
    heaviest = set(check_record.ROW_ID.findall(came[0][-1]))
    if heaviest and not heaviest & told:
        out.append(f"part one tells none of the heaviest thing that came of them ({', '.join(sorted(heaviest))}): {came[0][0][:60]} (standard/telling.md, Parts)")
    return out


def read_record(folder: Path) -> dict:
    return json.loads((folder / "Record.json").read_text(encoding="utf-8"))


def write_record(folder: Path, record: dict) -> None:
    (folder / "Record.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")


def spent(record: dict) -> int:
    """The tokens a brief has spent: reported, never a reason to stop (Rulings M21)."""
    return sum(record["usage"].values())


def after_recheck(record: dict) -> bool:
    """The outside review follows a recheck that printed PASS or OPEN, or whose MARK Mark settled."""
    last = record["rounds"][-1:]
    if not last or last[0]["stage"] != "recheck":
        return False
    return last[0]["result"] != "MARK" or record.get("settled", [])[-1:] == ["recheck"]


def keep_checked(folder: Path) -> None:
    """Keep the brief and its record as checked, for the next check to set beside the mend (checks/check_record.py)."""
    kept = folder / "checked"
    shutil.rmtree(kept, ignore_errors=True)
    kept.mkdir()
    whole, parts = check_brief.parts_of(folder)
    names = [whole.name] + [f"{folder.name}.part{n}.txt" for n in range(1, len(parts) + 1) if len(parts) > 1]
    for name in [*names, "Evidence.md"]:
        if (folder / name).exists():
            shutil.copy2(folder / name, kept / name)


def limit_of(record: dict, stage: str) -> int:
    """A stage's rounds: its own, those Mark ordered, and those a re-plan opened."""
    return LIMIT[stage] + record.get("ordered", {}).get(stage, 0) + record.get("again", {}).get(stage, 0)


def rounds_left(record: dict) -> int:
    """Of the three rounds of checking, and any Mark ordered beyond them, how many are left.

    A re-plan's full check is one of them, and so is each plan test past PLAN_FREE in one planning (steps/plan.md).
    """
    checks = sum(1 for r in record["rounds"] if r["stage"] in CHECKS)
    ordered = record.get("ordered", {}).get("plan", 0)
    marks = record.get("replan_at")
    if marks is None:
        plans = sum(1 for r in record["rounds"] if r["stage"] == "plan")
        past = max(0, plans - PLAN_FREE * (1 + record.get("replans", 0)) - ordered)
    else:
        bounds = [0, *marks, len(record["rounds"])]
        tests = [sum(1 for r in record["rounds"][a:b] if r["stage"] == "plan") for a, b in zip(bounds, bounds[1:])]
        past = max(0, sum(max(0, n - PLAN_FREE) for n in tests) - ordered)
    return ROUNDS + record.get("extra", 0) - checks - past


def open_replan(record: dict) -> None:
    """Open one more of each stage already run, and a whole planning's tests, so the brief is planned, tested, written and checked again (steps/discover.md, steps/plan.md)."""
    again = record.setdefault("again", {})
    for stage in LIMIT:
        fresh = LIMIT["plan"] if stage == "plan" else 1
        need = sum(1 for r in record["rounds"] if r["stage"] == stage) + fresh - limit_of(record, stage)
        if need > 0:
            again[stage] = again.get(stage, 0) + need
    record["replans"] = record.get("replans", 0) + 1
    record.setdefault("replan_at", []).append(len(record["rounds"]))


def round_of(folder: Path, stage: str) -> int:
    """A plan is tested, and tested once more if written again; a brief has three rounds of checking: one full check, one recheck and one outside review, or a re-plan Mark orders in place of one."""
    record = read_record(folder)
    if stage == "outside" and not after_recheck(record):
        print("the outside review runs only after a recheck that printed PASS or OPEN, or whose MARK Mark settled (steps/outside-review.md)")
        return 1
    for name, step in (("Discovery.md", "plan"), (STORY_EDIT, "brief")):
        if stage == step and not (folder / name).exists():
            print(f"{name} is not written (steps/coordinator.md, The order)")
            return 1
    print(f"spent {spent(record):,} tokens")
    limit = limit_of(record, stage)
    done = sum(1 for r in record["rounds"] if r["stage"] == stage)
    if done >= limit:
        print(f"MARK: the {stage} has had its {limit}. No further one is tried.")
        return 1
    if (stage in CHECKS or done >= PLAN_FREE) and rounds_left(record) < 1:
        print(f"MARK: the brief has had its three rounds of checking. Mark may order one more: ruling {stage}.")
        return 1
    word, lines = judge(folder, stage)
    if word == "PLAN" and done + 1 >= limit:
        word = "MARK"
        lines.append("the plan failed its last test: Mark rules on it, and no brief is written from it (steps/plan.md)")
    elif word == "PLAN" and done + 2 == limit:
        lines.append("the plan failed twice: write it a third time from Discovery.md; its test is one of the three rounds (steps/plan.md)")
    record["rounds"].append({"stage": stage, "result": word})
    if stage != "plan":
        record["parts"] = len(check_brief.parts_of(folder)[1])
    if stage in ("brief", "recheck"):
        keep_checked(folder)
    write_record(folder, record)
    print(f"{word}: {stage} {done + 1} of {limit}")
    print("\n".join(lines))
    return 0 if word == "PASS" else 1


def judged(root: Path) -> int:
    """For each sitting (a `seats*` folder), count the verdicts its seats, the source check and the script reach."""
    reached: dict[str, list[int]] = {}
    for folder in sorted(p for p in root.iterdir() if (p / "Verdict.md").exists()):
        verdict = header(folder / "Verdict.md")
        base: list[str] = []
        if (folder / "Source-Check.md").exists():
            base += source_faults(folder / "Source-Check.md")[0]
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
    for folder in check_brief.briefs_under(work, "Record.json"):
        found: set[int] = set()
        for name in (*SOURCE_REPORTS, STORY_EDIT, "Recheck.md", "Outside-Check.md"):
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


def waiting(work: Path) -> int:
    """Print the waiting list from each handover's Told elsewhere rows whose home does not exist (Length.md)."""
    homes: dict[str, dict[str, list[str]]] = {}
    for folder in check_brief.briefs_under(work, "Card-Handover.md"):
        told = check_record.table_after((folder / "Card-Handover.md").read_text(encoding="utf-8"), "Told elsewhere")[1:]
        research = folder / "Research.md"
        held = check_record.table_after(research.read_text(encoding="utf-8"), "Rows")[1:] if research.exists() else []
        where = {row[0]: row[4] for row in held if len(row) > 4}
        for piece, rows, home, exists in (row[:4] for row in told if len(row) >= 4):
            if not exists.lower().startswith("no"):
                continue
            entry = homes.setdefault(" ".join(home.lower().split()), {"home": [home], "pieces": [], "lines": [], "briefs": []})
            entry["pieces"].append(piece)
            entry["lines"] += [f"{row} {where.get(row, 'not in Research.md')}" for row in check_record.ROW_ID.findall(rows)]
            entry["briefs"].append(folder.name)
    print("# Waiting list\n\n| The home it needs | A piece of the record | Source lines | Briefs that leave it out |\n|---|---|---|---|")
    for entry in homes.values():
        cells = (entry["home"][0], "; ".join(entry["pieces"]), "; ".join(entry["lines"]), ", ".join(sorted(set(entry["briefs"]))))
        print("| " + " | ".join(cells) + " |")
    return 0


def main(argv: list[str]) -> int:
    if len(argv) == 3 and argv[1] == "--judged":
        return judged(Path(argv[2]))
    if len(argv) == 3 and argv[1] == "--lessons":
        return lessons(Path(argv[2]))
    if len(argv) == 3 and argv[1] == "--waiting":
        return waiting(Path(argv[2]))
    if len(argv) < 3:
        print(__doc__)
        return 2
    folder, command, rest = Path(argv[1]), argv[2], argv[3:]
    if command == "start" and len(rest) == 1:
        folder.mkdir(parents=True, exist_ok=True)
        write_record(folder, {"kind": rest[0], "parts": None, "rounds": [], "outcome": "", "usage": {}})
        return 0
    if command in LIMIT and not rest:
        return round_of(folder, command)
    record = read_record(folder)
    if command == "usage" and len(rest) in (2, 3) and rest[2:] in ([], ["--continued"]):
        hand, total = rest[0], int(rest[1])
        reported = record.setdefault("reported", {})
        last = reported.get(hand, 0) if rest[2:] else 0
        record["usage"][hand] = record["usage"].get(hand, 0) + max(total - last, 0)
        reported[hand] = total
        print(f"spent {spent(record):,} tokens")
    elif command == "ruling" and rest in (["plan"], ["recheck"], ["outside"]):
        record.setdefault("ordered", {})[rest[0]] = record.get("ordered", {}).get(rest[0], 0) + 1
        record["extra"] = record.get("extra", 0) + (rest[0] != "plan")
    elif command == "ruling" and rest == ["replan"]:
        open_replan(record)
        record["extra"] = record.get("extra", 0) + len(CHECKS)
    elif command == "settled" and not rest and record["rounds"][-1:] and record["rounds"][-1]["result"] == "MARK":
        record.setdefault("settled", []).append(record["rounds"][-1]["stage"])
    elif command == "outcome" and rest and rest[0] in OUTCOMES:
        record["outcome"] = rest[0]
    else:
        print(__doc__)
        return 2
    write_record(folder, record)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
