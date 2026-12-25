"""Rebuild findings.jsonl and examined-correct.jsonl: the first pass (commit 1714166c), then both reviews, the correction pass, two missed
records and the random sample. Run from the repository root: python3 <this folder>/update_findings.py <reviewer 1 verdicts> <reviewer 2 verdicts>"""
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
import corrections as C
import sample_results as S

REL = HERE.resolve().relative_to(pathlib.Path.cwd().resolve())
BASE = [json.loads(x) for x in subprocess.run(["git", "show", f"1714166c:{REL}/findings.jsonl"], check=True, capture_output=True, text=True).stdout.split("\n") if x]
GOOD = [json.loads(x) for x in subprocess.run(["git", "show", f"1714166c:{REL}/examined-correct.jsonl"], check=True, capture_output=True, text=True).stdout.split("\n") if x]
n = lambda i: f"W1c-{i:03d}"
# The severity each reviewer gave where it differs from the worker's (their verdict files give it in words).
SEV1 = {15: "minor", 40: "major", 41: "major", 58: "major", 63: "major", 64: "minor", 65: "major"}
SEV2 = {4: "major", 7: "major", 27: "minor", 33: "minor", 34: "major", 41: "major", 51: "minor", 53: "minor", 54: "major", 55: "major", 58: "major", 63: "major",
        64: "minor", 65: "major", 70: "major", 82: "major", 84: "minor", 85: "minor", 92: "minor"}
WITHDRAWN = {
    5: "Withdrawn. The world's own record licenses Confessions VIII and IX.7 only. Chapter IX.6 is outside that, so 'we did not write how it felt' stands. The candidate is removed. If Mark widens the licence, the finding returns.",
    8: "Withdrawn. The circus is in Rufinus, Church History XI.18, about 402 (ad ludos circenses invitari populum), and the Library holds the Latin. The candidate for W1c-009 now keeps the circus and cites Rufinus, whom the record had called not vendorable.",
}
HELD = {
    5: "Whether to widen the Confessions licence to IX.6.",
    6: "Whether to license Chrysostom's Homily X on Romans. The candidate uses Leo alone. With the licence, his different reading of the verse could be added.",
    12: "Whether to license Chrysostom's Homily VII on Romans. The candidate is taken out until then.",
    13: "Whether to map Augustine's Letter 93 to this world. The sentence on confiscation depends on it. The Donatists' own appeal is also in the Correction of the Donatists, which is mapped.",
    23: "Whether to map Augustine's On the Proceedings of Pelagius as an outside witness. The candidate depends on it.",
    24: "Whether to map Augustine's On the Proceedings of Pelagius as an outside witness. The candidate depends on it.",
    36: "Whether to map Hippolytus, Against Noetus, to this world. The lines on Noetus depend on it. The lines on Theodotus rest on Eusebius, a later witness.",
    41: "New record: whether to add it.",
    43: "The wording speaks to someone who may be asking from dread. Mark's eye first.",
    54: "The rule in witt.force.parishes-state-as-reported must be settled with this change.",
    55: "The rule in witt.force.parishes-state-as-reported must be settled with this change.",
    56: "The rule in witt.force.parishes-state-as-reported must be settled with this change.",
    58: "Touches the standing ruling on the 1543 treatise.",
    63: "New record on a sensitive subject: whether to add it.",
    65: "New record on a sensitive subject: whether to add it.",
}
NOTE = {
    3: "use_note.means no longer says that neither woman left words.",
    4: "Augustine is now an outside witness, 'not one of our teachers'. Reviewer 2 is right that he struggled to act on what he saw, not to believe it, and the text says so.",
    6: "Chrysostom taken out. The text gives the teaching to Leo and does not claim that every teacher shared it.",
    7: "use_note.means corrected. Ambrose's Letter LVII to Eugenius added. It says that he refused two sets of envoys and then granted it to the men who had asked; the altar itself rests on Paulinus, and the text says so.",
    9: "Rufinus, about 402, is now the earliest named witness of the public penance and of the tears. The circus is kept.",
    10: "use_note corrected. 'Some mothers refused to' is gone: Chrysostom praises a type of mother, and he does so for letting a child die. A guard bars passing that on.",
    11: "use_note.means corrected.",
    13: "'Before he chose patience' is gone: Augustine gives no date. The text says that he wrote against the Donatists.",
    17: "The guard that forbade the ruling is replaced. use_note.means and the tension now name both the ruling and Fabiola. A new guard bars using the ruling as advice, or passing on Jerome's doubts about the woman who said she was forced.",
    18: "New guards, as for W1c-017.",
    16: "New guard: the rebuke is reported, and is never said to a grieving visitor as counsel.",
    20: "'Treated no living person's end as sealed' is restored.",
    21: "A position still said 'hope in every particular case'. Corrected.",
    23: "modern_contrast and the guard on naming the attackers corrected.",
    26: "use_note.means corrected.",
    27: "The guard on forgiving his enemies is restored.",
    30: "The spoken text now says that Christians wrote the account.",
    32: "The spoken text now says that Christians wrote the account.",
    36: "The doubt about dates now names Noetus. A guard on councils is restored.",
    37: "The spoken text now says that Christians wrote the account.",
    40: "Servetus is taken out of this record. The imprisonment is told as the mandate tells it: for persisting. The guard on Scripture alone is restored.",
    41: "'Had him recognized' is wrong and is gone. That he brought about the arrest stands: 'at my instigation, one of the Syndics ordered him to be conducted to prison' (letter to Sulzer, lines 19944-19945). 'For years' is gone.",
    43: "Added from the Second Helvetic Confession, the world's own text: hope well of all, and count no one rashly among the lost (lines 662-665). New guard.",
    44: "use_note corrected. No source shows borrowing, and none shows its absence.",
    45: "The second position corrected.",
    52: "use_note corrected.",
    54: "A line said no woman's word is held. It now names both of Katharina's sayings, to agree with W1c-102.",
    56: "The position that said 'not a report from any actual parish' corrected.",
    58: "New guard: Luther's wish is never repeated as just or as counsel.",
    59: "'Life with God' is now 'eternal salvation', the catechism's own words. Article IX is added as the source for infants.",
    63: "Barnabas is taken out. 'Share a table or a roof' now follows Justin's words. New guard.",
    64: "'Stirred up the crowd' is now 'stirred up strife over his body'.",
    65: "The judgment on his feelings and the guess at his motive are gone. New guard.",
    70: "The Edessa woman is taken out of the spoken text: she is outside this world, and a story of hurrying to die could harm a visitor. The clergy whom Valens had burned at sea are told instead, and they had not sought death.",
    73: "Leo is taken out. He speaks to people who have had others jailed in revenge. New guard: no counsel that a harmed person must forgive.",
    75: "'Long before Damasus built in stone' is gone, to agree with W1c-074.",
    81: "Serapion is now 'soon after our years'. Irenaeus carries the point.",
    82: "The original guard on forgiving someone unrepentant is restored, and one against pressing a harmed person is added.",
    83: "The tension that kept the old claim corrected.",
    87: "Polycarp's letter went out with the letters of Ignatius. It is a second voice, not a fully independent one.",
    88: "Any wording should say that Irenaeus wrote from Gaul and may read a later office back.",
    92: "'Its own word' is now 'another word'.",
    98: "rzg.limit.material-culture-and-worship-space also said in its use_note that no text describes the furnishing. Corrected.",
    104: "The guard that named 'the 9th of July' corrected.",
    105: "The guard that said no eyewitness account is held corrected.",
    106: "The Leisnig chest is added, from the editors' summary.",
    109: "The text says that these glimpses come through the editors.",
}
PROPOSED = {
    12: "If the homily is licensed: Being made righteous, he said, is not of works, but of faith. He also said it is not right to trust in faith only.",
    15: "We tell of no bishop after Ambrose who used the refusal of the sacrament against an emperor.",
}


def reviews(paths):
    out = {}
    for name, path, sev in (("reviewer 1", paths[0], SEV1), ("reviewer 2", paths[1], SEV2)):
        for line in open(path, encoding="utf-8"):
            r = json.loads(line)
            fid = r["finding_id"]
            if fid.startswith("W1c-"):
                row = {"by": name, "verdict": r["verdict"]}
                if int(fid[-3:]) in sev:
                    row["severity"] = sev[int(fid[-3:])]
                out.setdefault(fid, []).append(row)
    return out


def severity(row, revs):
    """Take the reviewers' grade where every reviewer who saw the finding lowered it to the same grade; otherwise keep the worker's."""
    got = {r.get("severity") for r in revs}
    return got.pop() if revs and len(got) == 1 and None not in got else row["severity"]


def main():
    revs, rows = reviews(sys.argv[1:3]), []
    for i, r in enumerate(BASE, 1):
        assert r["id"] == n(i)
        rv = revs.get(r["id"], [])
        r["origin"] = "risk order"
        r["first_severity"], r["severity"] = r["severity"], severity(r, rv)
        r["reviews"] = rv
        r["second_pass"] = NOTE.get(i, WITHDRAWN.get(i, ""))
        r["held_for_mark"] = HELD.get(i, "")
        r["withdrawn"] = i in WITHDRAWN
        if i in WITHDRAWN:
            r["status"] = "examined"
            r["proposed_wording"] = ""
        elif i in PROPOSED:
            r["proposed_wording"] = PROPOSED[i]
        elif r["candidate_file"] and i in NOTE:
            r["proposed_wording"] = "See candidate."
        if r["record_id"] in C.WITHDRAWN:
            r["candidate_file"] = ""
            r["status"] = "source_verified" if i not in WITHDRAWN else r["status"]
        if i == 41:
            r["source_lines"] += "; 19944-19946"
        rows.append(r)
    by = {r["id"]: r for r in rows}

    def add(origin, **k):
        base = dict.fromkeys(BASE[0], "")
        base.update(id=n(len(rows) + 1), world=k["record_id"].split(".")[0], confidence="Documented", known_or_new="new", origin=origin, first_severity=k["severity"],
                    reviews=[], second_pass="", held_for_mark="", withdrawn=False, status="source_verified")
        base.update(k)
        cand = HERE / "candidates" / base["world"] / f"{k['record_id']}.md"
        if cand.exists():
            base["candidate_file"], base["status"] = str(cand.relative_to(HERE)), "candidate_prepared"
        rows.append(base)

    add("risk order", record_id="ijc.dw.room-for-hesitation", severity="major", original_claim="A private believer's quiet doubt is something none of us wrote down.",
        problem="Missed in the first pass; reviewer 2 raised it. Confessions VIII, licensed for this world as an outside witness, tells of just such a man at Milan. A small correction: he is not one of 'us'.",
        defect_type="false absence claim", source_file="cic/texts/npnf101_augustine-confessions-letters.xml", source_lines="12322-12329; 12979-12990", source_passage=by["W1c-004"]["source_passage"],
        proposed_wording="See candidate.", dependencies="Same root as W1c-004.")
    add("risk order", record_id="rzg.witness.triple-refusal", severity="major", original_claim="Our own council turned to civil force against that third refusal in the years that followed, and we do not hide that.",
        problem="Missed in the first pass; reviewer 2 raised it. It says that nothing is hidden and leaves out prison and drowning.", defect_type="omission that changes meaning",
        source_file="cic/texts/zurich-council_actensammlung-zuercher-reformation-deu_egli1879.txt", source_lines="28360-28378; 33680-33755", source_passage="on alle gnad ertränken lassen",
        proposed_wording="See candidate.", dependencies="Same root as W1c-040.")
    for rid, v in S.R.items():
        if v[0] != "faulty" or len(v) < 9:
            continue
        add("random sample", record_id=rid, severity=v[1], original_claim=v[6], problem=v[4], defect_type="found in the random sample", source_file=v[2], source_lines=v[3],
            source_passage=v[7], proposed_wording=v[8], dependencies=f"Same root as {v[5]}." if v[5] else "")
    with open(HERE / "findings.jsonl", "w", encoding="utf-8") as fh:
        fh.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
    good = [dict(g, origin="risk order") for g in GOOD if not g["item"].startswith("ijc.dw.room-for-hesitation")]
    good.append({"item": "ijc.dw.baptism-threshold", "claims_checked": "'we did not write how it felt'", "source_file": "records/ijc/source/ijc.source.augustine-confessions.md",
                 "source_lines": "work field and BOUNDARY note", "note": "Holds under the present licence. See W1c-005, withdrawn.", "origin": "risk order"})
    good += [{"item": rid, "claims_checked": "every factual claim that the Library can test", "source_file": v[2], "source_lines": v[3], "note": v[4], "origin": "random sample"} for rid, v in S.R.items() if v[0] == "held"]
    with open(HERE / "examined-correct.jsonl", "w", encoding="utf-8") as fh:
        fh.writelines(json.dumps(g, ensure_ascii=False) + "\n" for g in good)
    live = [r for r in rows if not r["withdrawn"]]
    for o in ("risk order", "random sample"):
        print(o, {s: sum(r["severity"] == s for r in live if r["origin"] == o) for s in ("blocking", "major", "minor")})
    print(len(rows), "findings;", len(rows) - len(live), "withdrawn;", sum(bool(r["held_for_mark"]) for r in rows), "held;", len(good), "examined correct")
    print("reviewers differ on severity:", [r["id"] for r in rows if len({v.get("severity", r["first_severity"]) for v in r["reviews"]}) > 1])


if __name__ == "__main__":
    main()
