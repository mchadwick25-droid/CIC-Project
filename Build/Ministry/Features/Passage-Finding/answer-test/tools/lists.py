"""Write stand-in list files for one arm's pending requests: each line a request path and the reply path to write.
usage: lists.py <work_dir_of_arm> <out_prefix> <per_list>"""
import sys
from pathlib import Path
work, prefix, per = Path(sys.argv[1]), sys.argv[2], int(sys.argv[3])
pairs = []
for prompt in sorted((work / "pending").glob("*.prompt.txt")):
    key = prompt.name[: -len(".prompt.txt")]
    ext = "json" if prompt.read_text(encoding="utf-8").startswith("Reply with one JSON object") else "txt"
    reply = work / "replies" / f"{key}.{ext}"
    if not reply.exists():
        pairs.append(f"{prompt} {reply}")
(work / "replies").mkdir(exist_ok=True)
n = max(1, -(-len(pairs) // per))
for i in range(n):
    Path(f"{prefix}_{i + 1}.txt").write_text("\n".join(pairs[i::n]) + "\n", encoding="utf-8")
print(len(pairs), "pending in", n, "list(s)")
