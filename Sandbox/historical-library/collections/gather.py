"""Lists every research paper, picture, recording and film in the repository and in the branches that hold finished work.

python collections/gather.py --repo REPO --plan plan.json --blobs FOLDER --pictures FOLDER --picture-branch NAME --seen FOLDER --census FILE --entries FILE --out FOLDER

plan.json lists [branch, path, git object] for files that live only on other branches; --blobs holds those files by object name.
--pictures is the picture library; --seen holds the picture descriptions.
"""
import argparse
import ast
import collections
import glob
import hashlib
import json
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
OLD = "Archive/Church-Family-Tree-Old-Brief-System-2026-12-31/"
PICTURE, SOUND = (".jpg", ".jpeg", ".png", ".webp", ".gif", ".svg"), (".mp3", ".wav", ".flac", ".m4a", ".ogg")
WORLD_NAMES = {"cappadocian-trinitarian": "cappadocian-nicene-pastoral-monastic-tradition", "imperial-juridical": "imperial-juridical-christianity"}
ON_YOUTUBE = {"what-life-do-you-lead": "J3tZ8phhnAI"}
SERIES = {"post-apostolic-house-church": "post-apostolic-house-church", "what-life-do-you-lead": "justin-martyr"}
LINK = re.compile(r"cic/texts/([^\s`'\"|)\]},;]+)")
WORLD_DOC = re.compile(r"Doc_0?(\d+)_")


def write(path, rows):
    with open(path, "w", encoding="utf-8") as out:
        for row in rows:
            out.write(json.dumps({k: v for k, v in row.items() if v not in ("", None, [], {})}, ensure_ascii=False) + "\n")
    print(Path(path).name, len(rows))


class Shelf:
    def __init__(self, args):
        self.repo, self.blobs = Path(args.repo), Path(args.blobs)
        listed = subprocess.run(["git", "-C", args.repo, "ls-files", "-s", "-z"], capture_output=True, text=True, check=True).stdout
        self.files = []
        for line in listed.split("\0"):
            if line:
                about, path = line.split("\t")
                if not path.startswith(("cic/texts/", "Build/Ministry/Features/Historical-Library/", "Sandbox/historical-library/")):
                    self.files.append(("main", path, about.split()[1]))
        here = {(path, blob) for _, path, blob in self.files}
        self.files += [tuple(x) for x in json.load(open(args.plan)) if (x[1], x[2]) not in here]
        self.places = collections.defaultdict(list)
        for branch, path, blob in self.files:
            self.places[blob].append(branch + ":" + path)

    def file(self, branch, path, blob):
        return self.repo / path if branch == "main" and not (self.blobs / blob).exists() else self.blobs / blob

    def text(self, item):
        return self.file(*item).read_text(encoding="utf-8", errors="replace")


def research_kind(branch, path):
    name = path.rsplit("/", 1)[-1]
    parts = path.split("/")
    if re.match(r"(work|archive)/", path) and path.endswith((".md", ".txt")):
        kind = {"narrative.md": "narrative", "research.md": "research notes", "reference-brief.md": "reference brief", "plan.md": "story plan", "review.md": "review",
                "recording.md": "recording notes"}.get(name, "working paper")
        return kind, parts[1] if parts[0] == "work" else "", "work on its own branch"
    if path.startswith("benchmarks/"):
        return "narrative", "", "writing benchmark"
    if path.startswith(OLD):
        rest = path[len(OLD):].split("/")
        if rest[0] == "Tradition-Briefs" and len(rest) > 2:
            kinds = {"Research.md": "research notes", "Evidence.md": "evidence", "Plan.md": "story plan", "Record.json": "record", "Source-Check.md": "source check"}
            kind = kinds.get(name) or ("tradition brief" if name.endswith((".brief.txt", ".card.json")) else "")
            return (kind, rest[1], "retired system") if kind else None
        if rest[0] == "Who-Profiles" and name.endswith((".brief.txt", ".card.json", ".audio.txt")):
            return {"brief.txt": "person profile", "card.json": "person record", "audio.txt": "narration text"}[".".join(name.split(".")[-2:])], name.split(".")[0], "retired system"
        if rest[0] == "Council-Profiles" and name.endswith((".brief.txt", ".entry.json", ".card.json", ".audio.txt")):
            return ("council record" if name.endswith(".json") else "council profile" if name.endswith(".brief.txt") else "narration text"), name.split(".")[0], "retired system"
        return None
    if path.startswith("Build/worlds/_cross-world/dossiers/") and not name.startswith("_"):
        return "source dossier", name.split("_Source")[0], "current"
    if path.startswith("Build/worlds/") and len(parts) > 3 and not parts[2].startswith("_"):
        if "Review" in path or "/build/" in path:
            return None
        doc = WORLD_DOC.match(name)
        if doc and len(parts) == 4:
            return ["", "world identity", "source study", "lexicon", "formative convictions", "historical reconstruction", "lexicon", "integrated analysis", "forces study", "story inventory"][min(int(doc[1]), 9)], "world:" + parts[2], "current"
        for folder, kind in (("Lexicon-Chunks", "lexicon"), ("Story-Chunks", "story research"), ("Analysis", "historical reconstruction")):
            if folder in path:
                return kind, "world:" + parts[2], "current"
        if "World_Profile" in name or "World_Capsule" in name:
            return "world profile", "world:" + parts[2], "current"
        return None
    if path.startswith("Build/World-Builds/") and path.endswith(".md") and "Review" not in path:
        return "source study", parts[2].lower(), "draft"
    if path.startswith("records/") and len(parts) == 4:
        return "finding: " + parts[2].replace("_", " "), "world:" + parts[1], "current"
    if path.startswith("Build/Ministry/Features/Shared-Events/dossiers/"):
        return "event dossier", "", "current"
    if path.startswith("Build/tools/video_sources/") and path.endswith(".md"):
        return "film sources and notes", "film:" + name[:-3], "current"
    if name == "reference-document.md" and "/episodes/" in path:
        return "film reference document", "film:" + parts[-2], "current"
    if path.startswith(("Archive/Superseded-World-Documents/", "Archive/Superseded-World-Drafts", "Archive/Early-", "Archive/Alexandria-Build-History", "Archive/Syriac-Build", "Archive/Superseded-Records")) and path.endswith((".md", ".docx", ".txt")):
        return None if "Review" in path else ("earlier version", "", "superseded")
    if path.startswith("Archive/Church-Family-Tree-") and name.endswith((".brief.txt", ".card.json", "Research.md", "Evidence.md")):
        return "earlier version", "", "superseded"
    return None


NATURE = {"narrative": "creative narrative from sources", "narration text": "creative narrative from sources", "story plan": "creative narrative from sources", "finding: quote": "historical evidence",
          "finding: demonstration": "modern interpretation", "finding: voice craft": "modern interpretation", "finding: ambient": "modern interpretation"}


def title_of(text, path):
    for line in text[:3000].splitlines():
        if line.startswith("# "):
            return line[2:].strip()[:160]
    hit = re.search(r'^\s*"?(?:name|title|work|id)"?\s*:\s*["\']?([^"\'\n]{3,160})', text[:4000], re.M)
    return hit[1].strip(' ",') if hit else path.rsplit("/", 1)[-1]


def world_ids(repo):
    found = {}
    for path in glob.glob(str(repo / "records/worlds/*.yaml")):
        hit = re.search(r"^(?:atlas_id|world_id|census_id|slug|id)\s*:\s*['\"]?([a-z0-9-]{8,})", Path(path).read_text(), re.M)
        if hit:
            found[Path(path).stem] = hit[1]
    for path in glob.glob(str(repo / "records/*/source/*.md")):
        code = path.split("/")[-3]
        hit = re.search(r"^world_id:\s*(\S+)", Path(path).read_text()[:600], re.M)
        if hit:
            found.setdefault(code, hit[1])
    return {code: WORLD_NAMES.get(name, name) for code, name in found.items()}


def research(shelf, library, tree, subjects):
    worlds, rows, seen = world_ids(shelf.repo), [], {}
    stems = {Path(name).stem: key for name, key in library.items()}
    sources = {}
    for item in shelf.files:
        if re.match(r"records/[^/]+/source/", item[1]):
            text = shelf.text(item)
            sources[Path(item[1]).stem] = sorted({stems[Path(n).stem] for n in LINK.findall(text) if Path(n).stem in stems})
    for item in shelf.files:
        branch, path, blob = item
        kind = research_kind(branch, path)
        if not kind or kind[1] == "world:fix" or blob in seen:
            continue
        seen[blob] = True
        kind, subject, status = kind
        if subject.startswith("world:"):
            about = [worlds.get(subject[6:], subject)]
        elif subject.startswith("film:"):
            about = [subject]
        else:
            about = [s for s in [subject if subject in tree else subjects.get(subject, "")] if s]
        file = shelf.file(*item)
        text = "" if path.endswith(".docx") else shelf.text(item)
        named = {stems[Path(n.rstrip(".")).stem] for n in LINK.findall(text) if Path(n.rstrip(".")).stem in stems}
        named |= {stems[w] for w in re.findall(r"[A-Za-z0-9_.-]{14,}", text) for w in [Path(w.rstrip(".")).stem] if w in stems}
        for record in re.findall(r"source_id:\s*([\w.-]+)", text):
            named |= set(sources.get(record, []))
        rows.append({"id": "research:" + blob[:12], "kind": kind, "title": title_of(text, path), "nature": NATURE.get(kind, "modern research"), "status": status, "about": about,
                     "workstream": subject if not about else "", "branch": branch, "path": path, "git": blob, "bytes": file.stat().st_size, "words": len(text.split()),
                     "sources": sorted(named), "copies": [p for p in shelf.places[blob] if p != branch + ":" + path][:12]})
    recorded = set()
    for item in shelf.files:
        if item[1] == "recordings/manifest.json":
            for entry in json.loads(shelf.text(item)).values():
                recorded.add((item[0], entry.get("narrative")))
    spoken = {row["git"] for row in rows if row["kind"] == "narrative" and any((p.split(":", 1)[0], p.split(":", 1)[1]) in recorded for p in [row["branch"] + ":" + row["path"]] + row["copies"])}
    told = {re.sub(r"/[^/]+$", "", row["path"]) for row in rows if row["git"] in spoken}
    for row in rows:
        if row["status"] == "work on its own branch":
            folder = re.sub(r"/[^/]+$", "", row["path"])
            if row["git"] in spoken:
                row["status"] = "recorded text"
            elif row["kind"] == "narrative":
                row["status"] = "earlier draft" if folder in told else "draft, not recorded"
            else:
                row["status"] = "behind a recorded text" if folder in told else "behind a draft"
    return rows


def census(tree):
    rows = []
    for key, item in tree.items():
        texts = {k: item.get(k) for k in ("longDescription", "shortDescription", "why", "legacy", "teaser", "text", "caveat", "floorNote", "relationsSummary") if item.get(k)}
        kind = item.get("kind") or ("story" if "laneOrder" in item and "text" in item else "tradition")
        rows.append({"id": "tree:" + key, "kind": {"major-council": "council"}.get(kind, kind), "name": item.get("name") or item.get("title"), "short_name": item.get("shortName"),
                     "story_title": item.get("briefTitle"), "dates": item.get("dates") or item.get("year"), "start": item.get("start") or item.get("year"), "end": item.get("end") or item.get("year"),
                     "era": item.get("era"), "river": item.get("laneLabel"), "place": item.get("placeLabel"), "countries": [c["country"] for c in item.get("modernCountries") or []],
                     "place_ids": [c.get("placeId") for c in item.get("modernCountries") or [] if c.get("placeId")], "people": [p["person"] for p in item.get("people") or [] if isinstance(p, dict) and p.get("person")],
                     "related": item.get("relatedIds"), "told_within": item.get("toldWithin"), "stories": [s.get("title") for s in item.get("documentedStories") or [] if isinstance(s, dict)],
                     "words": sum(len(str(t).split()) for t in texts.values()), "summary": item.get("teaser") or item.get("shortDescription"), "review": item.get("reviewStatus"),
                     "status": item.get("status"), "page": "https://www.churchfamilytree.com/tree/" + key + ".html"})
    return rows


def seconds(path):
    got = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)], capture_output=True, text=True).stdout.strip()
    return round(float(got), 1) if re.match(r"[\d.]+$", got) else None


def sound_kind(path):
    name = Path(path).stem
    for test, kind in (("audio/docstories/", "story on a tradition's page"), ("audio/stories/", "story page"), ("audio/tree/", "tree page narration"), ("audio/worlds-tree/", "world page section"),
                       ("cic-website/audio/worlds/", "world page section"), ("audio/door/", "opening words"), ("audio/cards/", "card"), ("cic-website/audio/site/", "site page"),
                       ("/episodes/", "film narration"), ("recordings/", "narration master")):
        if test in path:
            break
    else:
        kind = "test or retired recording"
    if kind == "world page section":
        return kind, path.split("/")[-2]
    if kind == "story on a tradition's page":
        return kind, re.sub(r"-\d+$", "", name)
    if kind == "film narration":
        return kind, "film:" + path.split("/episodes/")[1].split("/")[0]
    return kind, name


def recordings(shelf, tree, subjects):
    worlds = world_ids(shelf.repo)
    groups, notes = collections.OrderedDict(), {}
    for item in shelf.files:
        if item[1].lower().endswith(SOUND):
            groups.setdefault(item[2], []).append(item)
        if item[1] == "recordings/manifest.json" or re.search(r"audio/.*manifest\.json$", item[1]):
            folder = item[1].rsplit("/", 1)[0]
            for key, entry in json.loads(shelf.text(item)).items():
                if isinstance(entry, dict):
                    parts = [(key, entry)] if "file" in entry or "chars" in entry else [(key + "/" + part, e) for part, e in entry.items() if isinstance(e, dict)]
                    for name, e in parts:
                        notes[(item[0], folder + "/" + e.get("file", name + ".mp3"))] = (name, e)
    timed = {}
    times = shelf.repo / "cft-website/audio/tree/paragraph-times.json"
    if times.exists():
        timed = json.loads(times.read_text())
    with ThreadPoolExecutor(8) as pool:
        lengths = dict(zip(groups, pool.map(lambda g: seconds(shelf.file(*g[0])), groups.values())))
    rows = []
    for blob, items in groups.items():
        branch, path, _ = items[0]
        kind, subject = sound_kind(path)
        note = next((notes[(b, p)] for b, p, _ in items if (b, p) in notes), ("", {}))
        if kind == "narration master":
            subject = note[0] or subject
        if kind == "opening words":
            subject = worlds.get(subject, subject)
        about = subject if subject.startswith("film:") or subject in tree else subjects.get(subject, "")
        entry = note[1]
        rows.append({"id": "sound:" + blob[:12], "kind": kind, "about": [about] if about else [], "name": subject if not about else "", "branch": branch, "path": path, "git": blob,
                     "bytes": shelf.file(*items[0]).stat().st_size, "seconds": lengths[blob], "text_sha256": entry.get("text_sha256"), "characters": entry.get("chars"),
                     "narrative": entry.get("narrative"), "narrative_branch": entry.get("narrativeBranch"), "voice": entry.get("voice") or entry.get("voiceId"), "synthetic_voice": bool(entry) or None,
                     "paragraph_starts": timed.get(subject, {}).get("starts") if kind == "tree page narration" else None, "copies": [b + ":" + p for b, p, _ in items[1:]][:12]})
    return rows


def shots(text, known):
    found, names = [], {}
    try:
        code = ast.parse(text)
    except SyntaxError:
        return found
    for node in code.body:
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant) and isinstance(node.targets[0], ast.Name):
            names[node.targets[0].id] = node.value.value
    for node in ast.walk(code):
        if isinstance(node, ast.Tuple) and len(node.elts) >= 2 and isinstance(node.elts[0], ast.Constant) and isinstance(node.elts[0].value, (int, float)) and isinstance(node.elts[1], ast.Call):
            for call in ast.walk(node.elts[1]):
                if isinstance(call, ast.Call) and call.args:
                    first = call.args[0]
                    value = first.value if isinstance(first, ast.Constant) else names.get(getattr(first, "id", ""), "")
                    if isinstance(value, str) and value + ".jpg" in known:
                        value += ".jpg"
                    if isinstance(value, str) and value.lower().endswith(PICTURE):
                        caption = (call.args[1].value if isinstance(call.args[1], ast.Constant) else names.get(getattr(call.args[1], "id", ""), "")) if len(call.args) > 1 else ""
                        found.append({"at": node.elts[0].value, "picture": value, "caption": caption if isinstance(caption, str) else ""})
    return sorted(found, key=lambda s: s["at"])


def films(shelf, subjects):
    told = {}
    for item in shelf.files:
        if item[1] == "recordings/manifest.json":
            for key, entry in json.loads(shelf.text(item)).items():
                told[item[0].split("recording-")[-1]] = subjects.get(key, "")
    folders = collections.defaultdict(lambda: collections.defaultdict(dict))
    for branch, path, blob in shelf.files:
        hit = re.match(r"Sandbox/Brief-Videos/episodes/([^/]+)/(.+)", path)
        if hit:
            folders[hit[1]][branch][hit[2]] = blob
    online, pages = {}, {}
    for item in shelf.files:
        if item[1] == "cft-website/video/manifest.json":
            for key, entry in json.loads(shelf.text(item)).items():
                online[entry.get("sources") or key] = (key, entry)
    rows, used = [], collections.defaultdict(list)
    for slug, versions in sorted(folders.items()):
        branch = "main" if "main" in versions else next((b for b in versions if b.endswith("video-" + slug)), sorted(versions)[0])
        parts = versions[branch]

        def read(name):
            return shelf.text((branch, "Sandbox/Brief-Videos/episodes/" + slug + "/" + name, parts[name])) if name in parts else ""

        code, about = read("shots.py"), read("description.txt")
        words = json.loads(read("words.json") or "[]")
        records = json.loads(read("pictures.json") or "{}")
        key, entry = online.get(slug, ("", {}))
        long = re.search(r"^DURATION\s*=\s*([\d.]+)", code, re.M)
        series = re.search(r"^SERIES\s*=\s*['\"](.+?)['\"]", code, re.M)
        pictures = {name[9:]: blob for name, blob in parts.items() if name.startswith("pictures/")}
        line = shots(code, pictures)
        for name, blob in pictures.items():
            used[blob].append({"film": slug, "as": name, "at": [s["at"] for s in line if s["picture"] == name]})
        rows.append({"id": "film:" + slug, "title": (about.splitlines() or [""])[0][:160] if about else (series[1] if series else slug), "about": [a for a in [key or told.get(slug) or SERIES.get(slug)] if a],
                     "about_from": "the film's page" if key else "the title, matched by machine", "branch": branch, "path": "Sandbox/Brief-Videos/episodes/" + slug, "seconds": entry.get("seconds") or (float(long[1]) if long else None), "youtube": entry.get("youtube") or ON_YOUTUBE.get(slug),
                     "finished_film": "not kept in the repository; " + ("on YouTube" if entry.get("youtube") or slug in ON_YOUTUBE else "no YouTube number recorded"),
                     "chapters": [{"at": a, "title": t.strip()} for a, t in re.findall(r"^(\d{1,2}:\d{2}(?::\d{2})?)\s+[-–—·]?\s*(.+)$", about, re.M)],
                     "spoken_words": len(words), "words_end": words[-1][1] if words else None, "pictures": len(pictures), "pictures_with_record": sum(n in records for n in pictures), "timeline": line,
                     "parts": {name: blob for name, blob in parts.items() if not name.startswith("pictures/")}, "versions": sorted(versions)})
    return rows, used


def pictures(shelf, args, used):
    library = json.load(open(Path(args.pictures) / "library.json"))
    seen = {}
    for path in glob.glob(args.seen + "/*.json"):
        seen.update(json.load(open(path)))
    rows, covered, covers = [], set(), {(f["film"], f["as"]): blob for blob, places in used.items() for f in places}
    for number, item in enumerate(library):
        data = (Path(args.pictures) / item["file"]).read_bytes()
        blob = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
        film_blobs = {covers[(u["film"], u["as"])] for u in item["used_in"] if (u["film"], u["as"]) in covers}
        covered |= film_blobs | {blob}
        look = seen[str(number)]
        rows.append({"id": "picture:" + item["id"], "kind": look["kind"], "evidence": look["evidence"], "caption": item["caption"], "credit": item["credit"], "source": item["source"], "note": item.get("note"),
                     "made": look["made"], "depicts": look["depicts"], "place": look["place"], "holder": look["holder"], "subjects": look["subjects"], "seen": look["seen"], "limits": look["limits"],
                     "query": look["mismatch"], "width": item["width"], "height": item["height"], "bytes": len(data), "git": blob, "sha256": hashlib.sha256(data).hexdigest(),
                     "branch": args.picture_branch, "path": item["file"], "film_copies": sorted(film_blobs - {blob}),
                     "used_in": [next((f for f in used.get(covers.get((u["film"], u["as"]), ""), []) if f["film"] == u["film"] and f["as"] == u["as"]), u) for u in item["used_in"]]})
    extra, other = [], []
    media = {m["file"]: m for path in Path(args.repo).glob("Build/Ministry/Communication/Brand-Assets/World-Media/world-media-sources.json") for m in json.loads(path.read_text()).values()}
    for blob, places in shelf.places.items():
        where = [p for p in places if p.lower().endswith(PICTURE)]
        if not where or blob in covered:
            continue
        branch, path = where[0].split(":", 1)
        row = {"id": "picture:" + blob[:12], "branch": branch, "path": path, "git": blob, "bytes": shelf.file(branch, path, blob).stat().st_size, "copies": where[1:12]}
        if "/episodes/" in path:
            slug, name = re.search(r"/episodes/([^/]+)/pictures/(.+)", path).groups() if "/pictures/" in path else ("", "")
            extra.append({**row, "used_in": used.get(blob), "film": slug, "as": name})
        else:
            low = path.lower()
            kind = ("screenshot or test image" if "screenshot" in low or "/audits/" in low or "shots/" in low else "portrait of a Representative" if "portrait" in low else "icon or logo" if low.endswith((".svg", ".ico")) or "icon" in low or "logo" in low
                    else "film still" if "/video/" in low else "photograph of a historic place" if "world-media" in low else "site picture")
            more = {}
            if kind == "portrait of a Representative":
                made = re.search(r"/portraits/|Representative-Portraits/", path)
                more = {"evidence": "made by AI", "evidence_from": "the graphics decision log (Build/Ministry/Features/In-App-Icons-Graphics): realistic, AI-generated portraits of invented speakers"} if made else {"kind": "site picture"}
            elif kind == "photograph of a historic place" and path.split("World-Media/")[-1] in media:
                m = media[path.split("World-Media/")[-1]]
                more = {"evidence": "place today", "caption": m["title"], "place": m["location"], "depicts": m.get("period"), "made": m.get("date_taken"), "credit": m.get("attribution"), "licence": m["license"], "source": m["source_url"]}
            other.append({**row, "kind": kind, **more})
    for number, row in enumerate(extra):
        look = seen.get(str(1000 + number), {})
        row.update({k: look.get(k) for k in ("kind", "evidence", "made", "depicts", "place", "holder", "subjects", "seen", "limits")}, query=look.get("mismatch"))
        for path in (row["path"].rsplit("/pictures/", 1)[0] + "/pictures.json",):
            for item in shelf.files:
                if item[1] == path and item[0] == row["branch"]:
                    record = json.loads(shelf.text(item)).get(row["as"], {})
                    row.update({k: record.get(k) for k in ("caption", "credit", "source", "note")})
    return rows, extra, other


def main():
    ask = argparse.ArgumentParser()
    for name in ("repo", "plan", "blobs", "pictures", "seen", "picture-branch", "census", "entries", "out"):
        ask.add_argument("--" + name, required=True)
    args = ask.parse_args()
    out = Path(args.out)
    shelf = Shelf(args)
    subjects = json.loads((HERE / "subjects.json").read_text())
    data = json.load(open(args.census))
    tree = {item["id"]: item for group in ("movements", "stories") for item in data[group]}
    library = {json.loads(line)["file"]: json.loads(line)["id"] for line in open(args.entries)}
    write(out / "tree.jsonl", census(tree))
    write(out / "research.jsonl", research(shelf, library, tree, subjects))
    write(out / "recordings.jsonl", recordings(shelf, tree, subjects))
    rows, used = films(shelf, subjects)
    write(out / "films.jsonl", rows)
    main_rows, extra, other = pictures(shelf, args, used)
    write(out / "pictures.jsonl", main_rows + extra)
    write(out / "site_images.jsonl", other)


if __name__ == "__main__":
    main()
