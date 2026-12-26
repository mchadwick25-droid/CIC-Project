---
workstream: <name>
status: current
branch: <branch the next session starts from>
replaces: []
approved:
  - <decision still in force>
unfinished:
  - <work>
waiting:
  - <decision for Mark>
allowance: <what is left, and of what cap>
---
# Handoff — <topic> — <YYYY-MM-DD>

From session: <link> · World or workstream: <code or name> · Branch / PR: <branch>, <PR link>

For a world moving from the Library thread to its build thread, use `World_Build_Handoff_Manifest_Template.md` instead.

`tools/continuity.py` shows the header above to every new session. Set `status: closed` when the work ends, and list under `replaces` the commit of any other version this page takes over.

## 1. Done, and how it was checked

| What was done | How it was checked |
|---|---|
| | |

Every row needs a check you can point to: a command and its result, a file, a commit, a review.

## 2. Not done

What was in scope and isn't finished, and why.

## 3. Re-check before you trust it

- <claim> — <how to check it>

Anything checked only once, checked in a hurry, or resting on a source not yet read.

## 4. Waiting on Mark

- <decision> — <options already shown, and where>

## 5. Next step

<one action: what to open, what to run, what to produce>

## 6. Spend

Allowance share used: <share>. Metered: <dollars, live-test name and cap, or "none">.
