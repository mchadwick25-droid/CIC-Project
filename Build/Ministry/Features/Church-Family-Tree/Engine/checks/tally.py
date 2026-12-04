"""Count the reports on one brief and keep its record (steps/coordinator.md).

    python checks/tally.py <brief folder> start <kind>
    python checks/tally.py <brief folder> plan | brief | recheck
    python checks/tally.py <brief folder> usage <hand> <tokens>
    python checks/tally.py <brief folder> outcome <released|exception|pulled-back>
    python checks/tally.py --judged <judged folder>

`plan`, `brief` and `recheck` each record one round in `Record.json` and print
PASS, MEND, PLAN or MARK with the counts behind it. A fourth round is refused.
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
FORM_BARS = {14, 26}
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
    """Return (one line for each blocking answer, the bar numbers cited)."""
    lines: list[str] = []
    cited: set[int] = set()
    for seat, path in reports.items():
        head = header(path)
        answers = [
            (head.get("story_or_list") == "list", 14, "hears a list"),
            (head.get("whose") == "writers", 26, "hears the writers' story"),
            (head.get("talks_down") == "yes", 23, "hears a brief that talks down"),
            (head.get("witness") == "broken", 24, "hears a judge or recruiter"),
            (needs_match and head.get("match") != "yes", 10, f"match is {head.get('match') or 'not given'}"),
        ]
        for hit, bar, what in answers:
            if hit:
                lines.append(f"{seat} {what} (bar {bar})")
                cited.add(bar)
        for row in finding_rows(path):
            lines.append(f"{seat} sends back a line (bar {', '.join(map(str, sorted(row)))})")
            cited |= row
    return lines, cited


def source_faults(path: Path) -> tuple[list[str], set[int]]:
    head = header(path)
    lines = [f"{path.name}: {key} {head[key]}" for key in ("not_held", "findings") if head.get(key, "0") != "0"]
    return lines, bars(head.get("bars", "")) if lines else set()


def judge(folder: Path, stage: str) -> tuple[str, list[str]]:
    """Return (PASS, MEND or PLAN, the lines behind it)."""
    if stage == "recheck":
        lines, _ = source_faults(folder / "Recheck.md")
        return ("MARK" if lines else "PASS"), lines
    report = "Plan-Check.md" if stage == "plan" else "Source-Check.md"
    lines, cited = source_faults(folder / report)
    reports = seat_reports(folder, stage)
    missing = [seat for seat in SEATS if seat not in reports]
    if missing:
        raise SystemExit(f"no {stage} report from: {', '.join(missing)}")
    seat_lines, seat_bars = seat_faults(reports)
    lines += seat_lines
    cited |= seat_bars
    if stage == "brief":
        broken, _ = check_brief.run(folder)
        if broken:
            lines.append("check_brief.py: a hard limit is broken (bar 21)")
            cited.add(21)
    if not lines:
        return "PASS", lines
    if stage == "plan" or cited & FORM_BARS:
        return "PLAN", lines
    return "MEND", lines


def read_record(folder: Path) -> dict:
    return json.loads((folder / "Record.json").read_text(encoding="utf-8"))


def write_record(folder: Path, record: dict) -> None:
    (folder / "Record.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")


def round_of(folder: Path, stage: str) -> int:
    record = read_record(folder)
    if len(record["rounds"]) >= ROUNDS:
        print(f"MARK: {ROUNDS} rounds are used. No fourth round is tried.")
        return 1
    word, lines = judge(folder, stage)
    if word not in ("PASS", "MARK") and len(record["rounds"]) + 1 >= ROUNDS:
        lines.append(f"round {ROUNDS} of {ROUNDS} is used")
        word = "MARK"
    record["rounds"].append({"stage": stage, "result": word})
    if stage == "brief":
        record["parts"] = len(check_brief.parts_of(folder)[1])
    write_record(folder, record)
    print(f"{word}: round {len(record['rounds'])} of {ROUNDS}, {stage}")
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
            lines = base + seat_faults(seat_reports(folder, "brief", sitting), needs_match=False)[0]
            want = verdict.get("verdict")
            hit = bool(lines) if want == "failed" else not lines if want == "good" else None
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


def main(argv: list[str]) -> int:
    if len(argv) == 3 and argv[1] == "--judged":
        return judged(Path(argv[2]))
    if len(argv) < 3:
        print(__doc__)
        return 2
    folder, command, rest = Path(argv[1]), argv[2], argv[3:]
    if command == "start" and len(rest) == 1:
        folder.mkdir(parents=True, exist_ok=True)
        write_record(folder, {"kind": rest[0], "parts": None, "rounds": [], "outcome": "", "usage": {}})
        return 0
    if command in ("plan", "brief", "recheck") and not rest:
        return round_of(folder, command)
    record = read_record(folder)
    if command == "usage" and len(rest) == 2:
        record["usage"][rest[0]] = record["usage"].get(rest[0], 0) + int(rest[1])
    elif command == "outcome" and rest and rest[0] in OUTCOMES:
        record["outcome"] = rest[0]
    else:
        print(__doc__)
        return 2
    write_record(folder, record)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
