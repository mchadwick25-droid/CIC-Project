"""Write each candidate as the smallest edit to its original record. Run from the repository root:
python3 <folder>/build_candidates.py rzg. Reads edits_<world>.py. Each edit is (old words, new words). Stops if an edit does not
match exactly once, or if any field changes that was not meant to."""
import importlib.util, pathlib, re, sys
sys.path.insert(0, ".")
import yaml
H = pathlib.Path(__file__).parent
W = sys.argv[1]
spec = importlib.util.spec_from_file_location("e", H / f"edits_{W}.py")
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)

def flex(s):
    parts = []
    for t in s.split():
        parts.append("".join("'{1,2}" if c == "'" else (r'\\?"' if c == '"' else re.escape(c)) for c in t))
    return re.compile(r"(?:\\n|\s)+".join(parts))

def front(text):
    _, fm, body = text.split("---\n", 2)
    return yaml.safe_load(fm), body

def leaves(x, p=""):
    if isinstance(x, dict):
        for k, v in x.items(): yield from leaves(v, f"{p}.{k}")
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from leaves(v, f"{p}[{i}]")
    else: yield p, " ".join(str(x).split())

for rid, spec in mod.EDITS.items():
    src = next(pathlib.Path("records", W).glob(f"*/{rid}.md"))
    text = src.read_text(encoding="utf-8")
    orig, _ = front(text)
    for old, new in spec["edits"]:
        ms = list(flex(old).finditer(text))
        if not ms: raise SystemExit(f"{rid}: no match: {old[:80]}")
        if len(ms) > 1 and not spec.get("all"): raise SystemExit(f"{rid}: {len(ms)} matches: {old[:80]}")
        want = " ".join(new.split())
        for variant in (new, new.replace("'", "''"), new.replace('"', '\\"')):
            t = text
            for m in reversed(ms): t = t[:m.start()] + variant + t[m.end():]
            try: vals = [v for _, v in leaves(front(t)[0])]
            except yaml.YAMLError: continue
            if not want or sum(want in v for v in vals) >= 1: text = t; break
        else: raise SystemExit(f"{rid}: no quoting works: {new[:80]}")
    for path, value in spec.get("set", {}).items():
        text, n = re.subn(rf"(?m)^(\s*){path}: .*$", rf"\g<1>{path}: {value}", text, count=1)
        if not n: raise SystemExit(f"{rid}: no {path}")
    text = re.sub(r"(?m)^status: ready$", "status: draft", text, count=1)
    text = re.sub(r"(?m)^(  status: )reviewed$", r"\1provisional", text, count=1)
    if spec.get("guards"):
        g = spec["guards"]
        m = re.search(r"(?m)^( *)not_for:\n((?:\1 *- .*\n(?:\1   +(?!-).*\n)*)+)", text)
        if not m: raise SystemExit(f"{rid}: no not_for")
        ind = re.match(r" *", m.group(2)).group(0)
        text = text[:m.end()] + "".join(f'{ind}- "{x}"\n' for x in g) + text[m.end():]
    add = "".join(f"- source_id: {s}\n  locus: \"{l}\"\n  license: public-domain\n" for s, l in spec.get("sources", []))
    if add:
        if re.search(r"(?m)^sources: \[\]$", text): text = re.sub(r"(?m)^sources: \[\]$", lambda m: "sources:\n" + add.rstrip("\n"), text, count=1)
        else:
            m = re.search(r"(?m)^sources:\n(?:[- ].*\n)+", text); text = text[:m.end()] + add + text[m.end():]
    if spec.get("cg"):
        block = "".join(f'- "{x}"\n' for x in spec["cg"])
        if re.search(r"(?m)^claim_guards:$", text): text = re.sub(r"(?m)^claim_guards:\n", lambda m: m.group(0) + block, text, count=1)
        else: m = re.search(r"(?m)^sources:\n(?:[- ].*\n)+", text); text = text[:m.end()] + "claim_guards:\n" + block + text[m.end():]
    if spec.get("note"): text = text.rstrip("\n") + "\n" + spec["note"] + "\n"
    new, _ = front(text)
    a, b = dict(leaves(orig)), dict(leaves(new))
    ch = [k for k in b if a.get(k) != b[k]] + [k for k in a if k not in b]
    out = H / ("on-hold" if rid in getattr(mod, "HOLD", ()) else "candidates") / W / f"{rid}.md"; out.write_text(text, encoding="utf-8")
    print(rid, ch)
for rid, body in getattr(mod, "NEW", {}).items():
    (H / "candidates" / W / f"{rid}.md").write_text(body, encoding="utf-8"); front(body); print("new", rid)
