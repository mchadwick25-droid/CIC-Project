"""Asks the museum, library or Wikimedia Commons what its own record says about each picture, and keeps the answer.

python collections/museum.py COLLECTIONS_FOLDER

Writes picture_records.jsonl: the holder's own title, date, maker, licence and number. Only public catalogue pages are asked, and nothing is sent but the address of the picture.
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def ask(url):
    for wait in (1, 5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "HistoricalPictureCatalogue/1.0 (automated; low volume) python-urllib"}), timeout=12) as reply:
                return json.load(reply)
        except Exception as trouble:
            time.sleep(wait)
            last = trouble
    return {"trouble": str(last)[:100]}


def bare(text):
    return " ".join(re.sub(r"<[^>]+>", " ", str(text or "")).split())[:400]


def commons(sources):
    """Fifty pictures to a question, which is how Wikimedia asks to be used."""
    names = {urllib.parse.unquote(s.split("/wiki/")[1].split("?")[0]).replace("_", " "): s for s in sources if "commons.wikimedia.org/wiki/File:" in s}
    found, titles = {}, list(names)
    for n in range(0, len(titles), 50):
        got = ask("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "format": "json", "prop": "imageinfo", "iiprop": "extmetadata", "titles": "|".join(titles[n:n + 50])}))
        for page in got.get("query", {}).get("pages", {}).values():
            more = {k: bare(v.get("value")) for k, v in (page.get("imageinfo") or [{}])[0].get("extmetadata", {}).items()}
            if more and page["title"] in names:
                found[names[page["title"]]] = {"from": "Wikimedia Commons", "title": more.get("ObjectName"), "date": more.get("DateTimeOriginal"), "maker": more.get("Artist"), "licence": more.get("LicenseShortName"), "licence_page": more.get("LicenseUrl"), "credit": more.get("Credit")}
    return found


def look(source):
    met = re.search(r"metmuseum\.org/art/collection/search/(\d+)", source)
    if met:
        got = ask("https://collectionapi.metmuseum.org/public/collection/v1/objects/" + met[1])
        return {"from": "Metropolitan Museum of Art", "title": got["title"], "date": got["objectDate"], "maker": got["artistDisplayName"] or got["culture"], "number": got["accessionNumber"], "medium": got["medium"], "credit": got["creditLine"], "place": got["country"] or got["region"],
                "licence": "public domain (CC0), by the museum's own record" if got["isPublicDomain"] else "not marked public domain by the museum"} if "title" in got else got
    book = re.search(r"archive\.org/details/([^/?#]+)", source)
    if book:
        got = ask("https://archive.org/metadata/" + book[1] + "/metadata").get("result", {})
        one = lambda k: bare("; ".join(got[k]) if isinstance(got.get(k), list) else got.get(k))
        return {"from": "Internet Archive", "title": one("title"), "date": one("date") or one("year"), "maker": one("creator"), "holder": one("contributor"), "licence": one("possible-copyright-status") or one("licenseurl") or one("rights")} if got else {"trouble": "no record"}


def main():
    place = Path(sys.argv[1])
    pictures = [json.loads(line) for line in open(place / "pictures.jsonl", encoding="utf-8")]
    sources = sorted({p["source"] for p in pictures})
    with ThreadPoolExecutor(3) as pool:
        found = dict(zip(sources, pool.map(look, sources)))
    found |= commons(sources)
    with open(place / "picture_records.jsonl", "w", encoding="utf-8") as out:
        for picture in pictures:
            record = found[picture["source"]]
            if record and "from" in record:
                out.write(json.dumps({"picture": picture["id"], "source": picture["source"], "our_credit": picture["credit"], **{k: v for k, v in record.items() if v}}, ensure_ascii=False) + "\n")
    good = [r for r in found.values() if r and "from" in r]
    print(len(sources), "addresses;", len(good), "records found;", sum(bool(r and "trouble" in r) for r in found.values()), "no answer;", sum(r is None for r in found.values()), "with no open catalogue to ask")


if __name__ == "__main__":
    main()
