"""Tests for texts_registry.rights_clears.
Run: python cic/engine/tests_texts_registry.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import texts_registry as tr

results = []


def check(label, ok):
    results.append((label, ok))
    print(("PASS " if ok else "FAIL ") + label)


check("public domain clears", tr.rights_clears("Public Domain (pd-us-by-date: published 1844)"))
check("public domain with a scanner's NC licence clears",
      tr.rights_clears("Public Domain (published 1844). The record carries creativecommons.org/licenses/by-nc-sa/2.5/scotland/"))
check("CC BY 4.0 clears", tr.rights_clears("CC BY 4.0 (attribution: Dysinger)"))
check("CC BY-SA clears", tr.rights_clears("CC BY-SA 4.0"))
check("owner-declared free clears", tr.rights_clears("Owner-declared free: \"may be reproduced without permission\""))
check("CC BY-NC does not clear", not tr.rights_clears("CC BY-NC 4.0"))
check("CC BY-NC-SA does not clear", not tr.rights_clears("CC BY-NC-SA 4.0"))
check("CC BY-NC-ND does not clear", not tr.rights_clears("cc by-nc-nd 4.0"))
check("non-commercial wording does not clear", not tr.rights_clears("CC BY, non-commercial use only"))
check("blank does not clear", not tr.rights_clears(""))
check("copyright does not clear", not tr.rights_clears("Copyright 2007"))

failed = [l for l, ok in results if not ok]
print(f"{len(results) - len(failed)}/{len(results)} passed")
sys.exit(1 if failed else 0)
