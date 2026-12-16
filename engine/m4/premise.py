"""The premise catalogue: the world's own statements the reader may cite
when a question takes for granted something they contradict.

A false-premise flag is only as good as its ground, so the reader never
names a premise on its own judgement alone. It is handed this catalogue,
one line per record, and must cite one id from it; code keeps the flag
only when that id is here (engine.m5.routing.vetted_premise). The
catalogue holds the record types in which a world states what it holds
and where its evidence is uncertain: contested claims, honest limits and
doctrinal witnesses. Each line is the record's own `use_note.means`, the
same reviewed gist the voice's ground shows. Built from the compiled
repository, which carries only voiced records, so every id it lists is one
the voice may be handed and may cite.
"""

PREMISE_RECORD_TYPES = ("contested_claim", "honest_limit", "doctrinal_witness")


def catalogue_entries(repository_records: dict[str, dict]) -> dict[str, str]:
    """{record id: its use_note.means}, for every premise-type record that
    has one, in id order."""
    entries = {}
    for rid in sorted(repository_records):
        record = repository_records[rid]
        if record.get("record_type") not in PREMISE_RECORD_TYPES:
            continue
        means = " ".join(((record.get("use_note") or {}).get("means") or "").split())
        if means:
            entries[rid] = means
    return entries


def reader_catalogue(entries: dict[str, str]) -> str:
    """The catalogue as the reader's prompt lists it: "id: statement"."""
    return "\n".join(f"{rid}: {means}" for rid, means in entries.items())
