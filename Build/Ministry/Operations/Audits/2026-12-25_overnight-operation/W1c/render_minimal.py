"""Write a changed record as the smallest edit to its original file: only the words that differ change; layout, quoting and line breaks stay."""
import difflib
import json
import re

import yaml


def split(raw):
    front, body = raw[4:].split("\n---", 1)
    return front + "\n", body


def tokens(s):
    """[(separator before, token)]; a blank line inside folded text is its own token."""
    return re.findall(r"(\s*)(\S+)", s)


def merge(old, new, indent, wrap):
    """old: raw text between the scalar's edges; new: escaped new value. Keep old separators for unchanged words."""
    def toks(s, folded):
        out = []
        for i, (sep, t) in enumerate(tokens(s)):
            para = (sep.count("\n") >= 2) if folded else ("\n" in sep)
            if i and para:
                out.append((sep, "\0"))
                sep = ""
            out.append((sep, t))
        return out
    a, b = toks(old, True), toks(new, False)
    lead = a[0][0] if a else ""
    out = lead
    first, dirty = True, False  # dirty: the line being written holds new words, so it may be wrapped

    def put(sep, t):
        nonlocal out, first, dirty
        if t == "\0":
            out += "\n\n" + " " * indent
            first = True
            return
        if first:
            sep = ""
            first = False
        elif not sep:
            sep = " "
        if "\n" in sep:
            dirty = False
        if wrap and dirty and sep == " ":
            line = out.rsplit("\n", 1)[-1]
            if len(line) + 1 + len(t) > wrap:
                sep = "\n" + " " * indent
        out += sep + t
    sm = difflib.SequenceMatcher(None, [t for _, t in a], [t for _, t in b], autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for sep, t in a[i1:i2]:
                put(sep, t)
            continue
        elif op in ("replace", "insert"):
            for _, t in b[j1:j2]:
                dirty = True
                put(" ", t)
    return out


def scalar(raw, node, new):
    s, e = node.start_mark.index, node.end_mark.index
    span = raw[s:e]
    if not isinstance(new, str):
        return s, e, "null" if new is None else str(new).lower() if isinstance(new, bool) else str(new)
    new = "\n".join(re.sub(r"[ \t]+", " ", x).rstrip() for x in new.strip("\n").split("\n"))
    if node.style in (">", "|"):
        head, rest = span.split("\n", 1)
        trail = rest[len(rest.rstrip()):]
        rest = rest.rstrip()
        ind = len(rest) - len(rest.lstrip(" "))
        if node.style == "|":
            return s, e, head + "\n" + "\n".join((" " * ind + x) if x else "" for x in new.split("\n")) + trail
        w = max(100, max(len(x) for x in rest.split("\n")) if rest.count("\n") > 2 else 100)
        return s, e, head + "\n" + merge(rest, new, ind, min(w, 110)) + trail
    if node.style == '"':
        esc = json.dumps(new, ensure_ascii=False)[1:-1]
        inner = span[1:-1]
        m = re.search(r"\n( *)\S", inner)
        return s, e, '"' + merge(inner, esc, len(m.group(1)) if m else 0, 105 if m else 0) + '"'
    if node.style == "'":
        inner = span[1:-1]
        m = re.search(r"\n( *)\S", inner)
        return s, e, "'" + merge(inner, new.replace("'", "''").replace("\n", "\n\n"), len(m.group(1)) if m else 0, 105 if m else 0) + "'"
    end = s + len(span.rstrip())
    inner = raw[s:end]
    if re.search(r":(\s|$)|\s#", new) or "\n" in new or not re.match(r"[A-Za-z0-9(]", new):
        m = re.search(r"\n( *)\S", inner)
        body = merge(inner, new.replace("'", "''"), len(m.group(1)) if m else 0, 105 if m else 0)
        return s, end, "'" + body + "'"
    m = re.search(r"\n( *)\S", inner)
    return s, end, merge(inner, new, len(m.group(1)) if m else 0, 105 if m else 0)


def block_item(item, col):
    pad = " " * col
    q = lambda v: v if isinstance(v, str) and re.match(r"^[A-Za-z0-9][^:#\n]*$", v) and not re.fullmatch(r"[\d.]+", v) else json.dumps(v, ensure_ascii=False)
    if isinstance(item, dict):
        lines = [f"{k}: {q(v)}" for k, v in item.items()]
        return pad + "- " + ("\n" + pad + "  ").join(lines)
    return pad + "- " + q(item)


def norm(v):
    if isinstance(v, str):
        return re.sub(r"\s+", " ", v).strip()
    if isinstance(v, list):
        return [norm(x) for x in v]
    if isinstance(v, dict):
        return {k: norm(x) for k, x in v.items()}
    return v


def walk(raw, node, old, new, edits, path=""):
    if norm(old) == norm(new):
        return
    if isinstance(old, dict) and isinstance(new, dict):
        if set(old) - set(new):
            raise SystemExit(f"{path}: key removed {set(old) - set(new)}")
        for kn, vn in node.value:
            walk(raw, vn, old[kn.value], new[kn.value], edits, f"{path}.{kn.value}")
        for k in new:
            if k not in old:
                if path or not isinstance(new[k], list):
                    raise SystemExit(f"{path}: new key {k}")
                anchor = next((kn for kn, _ in node.value if kn.value in ("use_note", "retrieval", "exchange")), None)
                at = anchor.start_mark.index if anchor else len(raw)
                edits.append((at, at, f"{k}:\n" + "\n".join(block_item(x, 0) for x in new[k]) + "\n"))
        return
    if isinstance(old, list) and isinstance(new, list):
        keep = min(len(old), len(new))
        if len(new) < len(old):
            raise SystemExit(f"{path}: list item removed")
        for i in range(keep):
            walk(raw, node.value[i], old[i], new[i], edits, f"{path}[{i}]")
        if len(new) > keep:
            if node.flow_style and not node.value:
                s = node.start_mark.index
                s = len(raw[:s].rstrip())
                col = node.start_mark.column if False else 0
                parent = re.search(r"\n( *)\S[^\n]*$", raw[:s])
                col = len(parent.group(1)) if parent else 0
                edits.append((s, node.end_mark.index, "\n" + "\n".join(block_item(x, col) for x in new)))
            elif node.flow_style:
                end = node.end_mark.index - 1
                edits.append((end, end, "".join(", " + json.dumps(x, ensure_ascii=False) for x in new[keep:])))
            else:
                last = node.value[-1]
                end = len(raw[:last.end_mark.index].rstrip())
                line = raw.rfind("\n", 0, node.value[-1].start_mark.index) + 1
                col = len(re.match(r" *", raw[line:]).group(0))
                edits.append((end, end, "\n" + "\n".join(block_item(x, col) for x in new[keep:])))
        return
    if isinstance(node, yaml.ScalarNode):
        edits.append(scalar(raw, node, new))
        return
    raise SystemExit(f"{path}: cannot edit {type(old)} to {type(new)}")


def render(raw, new, new_body=None):
    front, body = split(raw)
    old = yaml.safe_load(front)
    edits = []
    walk(front, yaml.compose(front, Loader=yaml.SafeLoader), old, new, edits)
    for s, e, t in sorted(edits, reverse=True):
        front = front[:s] + t + front[e:]
    got = yaml.safe_load(front)
    if norm(got) != norm(new):
        for k in new:
            if norm(got.get(k)) != norm(new[k]):
                raise SystemExit(f"{new['id']}.{k}: render mismatch\n{norm(got.get(k))}\n{norm(new[k])}")
    if new_body is not None and new_body.strip() != body.strip("\n").strip():
        body = "\n" + merge(body.strip("\n"), new_body.strip("\n"), 0, 80) + "\n"
    return "---\n" + front.rstrip("\n") + "\n---" + body
