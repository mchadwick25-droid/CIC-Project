# V9 reading: filed replies and tables

The redone V9 reading of the V7 answers (Answering-From-Sources Decision-Log 80 and 81), filed after scoring, once blindness no longer mattered. The findings are in [../Decision_Report.md](../Decision_Report.md).

| Path | What it holds |
|---|---|
| `tables.md`, `tables.json` | The harness's score tables (`python -m engine.m3.v7_read score`) |
| `analysis.json` | The paired A-to-B comparison with its noise floor, how many findings survived the third reader, and the overlap with the October findings |
| `replies/reader-1/`, `replies/reader-2/` | The blind replies, one per item |
| `replies/adjudicator/` | The third reader's rulings |
| `replies/after-october/` | The errors each reader added after seeing the October reviews of A |
| `key/` | The item key, the seed, the seeded-copy key, and the batch plans for reads, rulings and follow-ups |
| [`horizon/`](horizon/README.md) | Mark's horizon finding: all 210 answers with the traced cases marked, and where each one's later content entered |

- **Hashes.** `key/key.json` SHA-256 `943598bb5cf40af1548ed59abd9b5e7b4db69b901f6126b8d2c953bbc78f9fb7`; `key/seed_key.json` `4347aec38be66ed59825f164f19e4e7036ee639882c20cc3208a2e84e47d21eb`.
- **Question wording withheld.** Every run of five or more words from an item's question is replaced by "[question wording withheld]", in 94 of the 833 reply files. Probe texts stay out of this folder (`../Test_Plan.md` §5).
- **The full working set** is on branch `claude/v9-reads-backup-s9wsjbkr`, which is never checked out or merged. It holds the requests, the unredacted replies, the replies superseded by the Irenaeus fix, and both exports.
