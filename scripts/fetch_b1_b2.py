import json, re, ssl, urllib.request
from pathlib import Path

RAW = Path(__file__).resolve().parent / "raw"
UA = {"User-Agent": "LiteraVocab/1.0 (https://github.com/wiedstone-ai/english-lit)"}
EXCLUDES = ("colophon", "dedication", "endnotes", "epigraph", "halftitlepage", "imprint", "introduction", "preface", "titlepage", "uncopyright", "frontispiece", "dramatis", "loi")

CTX = ssl._create_unverified_context()

repos = {
    "b1-alice": ("lewis-carroll_alices-adventures-in-wonderland_john-tenniel", None),
    "b1-christmas-carol": ("charles-dickens_a-christmas-carol", None),
    "b1-wizard-of-oz": ("l-frank-baum_the-wonderful-wizard-of-oz", None),
    "b2-jekyll-hyde": ("robert-louis-stevenson_the-strange-case-of-dr-jekyll-and-mr-hyde", None),
    "b2-call-of-the-wild": ("jack-london_the-call-of-the-wild", None),
    "b2-o-henry": ("o-henry_short-fiction", [
        "the-gift-of-the-magi.xhtml", "the-ransom-of-red-chief.xhtml", "the-last-leaf.xhtml",
        "after-twenty-years.xhtml", "the-cop-and-the-anthem.xhtml", "a-retrieved-reformation.xhtml",
        "the-furnished-room.xhtml", "the-duplicity-of-hargraves.xhtml", "mammon-and-the-archer.xhtml",
        "hearts-and-crosses.xhtml"
    ]),
}

def nat_key(s):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", s)]

for bid, (repo, inc) in repos.items():
    out = RAW / bid
    out.mkdir(parents=True, exist_ok=True)
    api = f"https://api.github.com/repos/standardebooks/{repo}/contents/src/epub/text"
    req = urllib.request.Request(api, headers=UA)
    items = json.loads(urllib.request.urlopen(req, timeout=20, context=CTX).read().decode())
    names = [x["name"] for x in items if x["name"].endswith(".xhtml")]
    sel = [n for n in names if n in inc] if inc else [n for n in names if not n.startswith(EXCLUDES)]
    sel.sort(key=nat_key)
    (out / "_order.json").write_text(json.dumps(sel, indent=2), encoding="utf-8")
    base = f"https://raw.githubusercontent.com/standardebooks/{repo}/master/src/epub/text"
    for n in sel:
        dest = out / n
        if not dest.exists():
            req2 = urllib.request.Request(f"{base}/{n}", headers=UA)
            dest.write_bytes(urllib.request.urlopen(req2, timeout=20, context=CTX).read())
    print(bid, "->", len(sel), "chapters")
