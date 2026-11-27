"""
Fetch unabridged Liberal Arts texts from Standard Ebooks (GitHub) and Wikisource API.
Saves raw chapter files into scripts/raw/<book-id>/.
"""
import json
import re
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

RAW_DIR = Path(__file__).resolve().parent / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

STANDARD_EBOOKS_BOOKS = {
    "plato-apology": {
        "repo": "plato_dialogues_benjamin-jowett",
        "include": ["apology.xhtml", "crito.xhtml", "phaedo.xhtml"],
    },
    "plato-republic": {
        "repo": "plato_dialogues_benjamin-jowett",
        "include": ["republic.xhtml"],
    },
    "aristotle-ethics": {
        "repo": "aristotle_nicomachean-ethics_f-h-peters",
        "exclude_prefixes": ("colophon", "dedication", "endnotes", "epigraph", "halftitlepage", "imprint", "introduction", "preface", "titlepage", "uncopyright", "frontispiece"),
    },
    "marcus-aurelius-meditations": {
        "repo": "marcus-aurelius_meditations_george-long",
        "exclude_prefixes": ("colophon", "dedication", "endnotes", "epigraph", "halftitlepage", "imprint", "introduction", "preface", "titlepage", "uncopyright", "frontispiece"),
    },
    "epictetus-discourses": {
        "repo": "epictetus_discourses_george-long",
        "exclude_prefixes": ("colophon", "dedication", "endnotes", "epigraph", "halftitlepage", "imprint", "introduction", "preface", "titlepage", "uncopyright", "frontispiece"),
    },
    "descartes-method": {
        "repo": "rene-descartes_philosophical-works_john-veitch",
        "exclude_prefixes": ("colophon", "dedication", "endnotes", "epigraph", "halftitlepage", "imprint", "introduction", "preface", "titlepage", "uncopyright", "frontispiece"),
    },
    "hume-enquiry": {
        "repo": "david-hume_an-enquiry-concerning-human-understanding",
        "exclude_prefixes": ("colophon", "dedication", "endnotes", "epigraph", "halftitlepage", "imprint", "introduction", "preface", "titlepage", "uncopyright", "frontispiece"),
    },
    "emerson-essays": {
        "repo": "ralph-waldo-emerson_essays",
        "exclude_prefixes": ("colophon", "dedication", "endnotes", "epigraph", "halftitlepage", "imprint", "introduction", "preface", "titlepage", "uncopyright", "frontispiece"),
    },
    "mill-on-liberty": {
        "repo": "john-stuart-mill_on-liberty",
        "exclude_prefixes": ("colophon", "dedication", "endnotes", "epigraph", "halftitlepage", "imprint", "introduction", "preface", "titlepage", "uncopyright", "frontispiece"),
    },
    "machiavelli-prince": {
        "repo": "niccolo-machiavelli_the-prince_w-k-marriott",
        "exclude_prefixes": ("colophon", "dedication", "endnotes", "epigraph", "halftitlepage", "imprint", "introduction", "preface", "titlepage", "uncopyright", "frontispiece"),
    },
    "locke-government": {
        "repo": "john-locke_two-treatises-of-government",
        "exclude_prefixes": ("colophon", "dedication", "endnotes", "epigraph", "halftitlepage", "imprint", "introduction", "preface", "titlepage", "uncopyright", "frontispiece"),
    },
    "smith-wealth-of-nations": {
        "repo": "adam-smith_the-wealth-of-nations",
        "exclude_prefixes": ("colophon", "dedication", "endnotes", "epigraph", "halftitlepage", "imprint", "introduction", "preface", "titlepage", "uncopyright", "frontispiece"),
    },
    "federalist-papers": {
        "repo": "alexander-hamilton_john-jay_james-madison_the-federalist-papers",
        "exclude_prefixes": ("colophon", "dedication", "endnotes", "epigraph", "halftitlepage", "imprint", "introduction", "preface", "titlepage", "uncopyright", "frontispiece"),
    },
    "darwin-beagle": {
        "repo": "charles-darwin_the-voyage-of-the-beagle",
        "exclude_prefixes": ("colophon", "dedication", "endnotes", "epigraph", "halftitlepage", "imprint", "introduction", "preface", "titlepage", "uncopyright", "frontispiece"),
    },
    "darwin-origin": {
        "repo": "charles-darwin_the-origin-of-species",
        "exclude_prefixes": ("colophon", "dedication", "endnotes", "epigraph", "halftitlepage", "imprint", "introduction", "preface", "titlepage", "uncopyright", "frontispiece"),
    },
    "homer-odyssey": {
        "repo": "homer_the-odyssey_william-cullen-bryant",
        "exclude_prefixes": ("colophon", "dedication", "endnotes", "epigraph", "halftitlepage", "imprint", "introduction", "preface", "titlepage", "uncopyright", "frontispiece"),
    },
    "homer-iliad": {
        "repo": "homer_the-iliad_william-cullen-bryant",
        "exclude_prefixes": ("colophon", "dedication", "endnotes", "epigraph", "halftitlepage", "imprint", "introduction", "preface", "titlepage", "uncopyright", "frontispiece"),
    },
    "dante-divine-comedy": {
        "repo": "dante-alighieri_the-divine-comedy_henry-wadsworth-longfellow",
        "exclude_prefixes": ("colophon", "dedication", "endnotes", "epigraph", "halftitlepage", "imprint", "introduction", "preface", "titlepage", "uncopyright", "frontispiece"),
    },
    "shakespeare-hamlet": {
        "repo": "william-shakespeare_hamlet",
        "exclude_prefixes": ("colophon", "dedication", "endnotes", "epigraph", "halftitlepage", "imprint", "introduction", "preface", "titlepage", "uncopyright", "frontispiece", "dramatis"),
    },
    "shakespeare-macbeth": {
        "repo": "william-shakespeare_macbeth",
        "exclude_prefixes": ("colophon", "dedication", "endnotes", "epigraph", "halftitlepage", "imprint", "introduction", "preface", "titlepage", "uncopyright", "frontispiece", "dramatis"),
    },
    "swift-gulliver": {
        "repo": "jonathan-swift_gullivers-travels",
        "exclude_prefixes": ("colophon", "dedication", "endnotes", "epigraph", "halftitlepage", "imprint", "introduction", "preface", "titlepage", "uncopyright", "frontispiece"),
    },
    "austen-pride-prejudice": {
        "repo": "jane-austen_pride-and-prejudice",
        "exclude_prefixes": ("colophon", "dedication", "endnotes", "epigraph", "halftitlepage", "imprint", "introduction", "preface", "titlepage", "uncopyright", "frontispiece"),
    },
}


def fetch_json(url: str):
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "LiteraVocab/1.0 (https://github.com/wiedstone-ai/litera-vocab)"},
    )
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def download_file(url: str, dest: Path):
    if dest.exists() and dest.stat().st_size > 0:
        return
    req = urllib.request.Request(url, headers={"User-Agent": "LiteraVocab/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        dest.write_bytes(r.read())


def natural_sort_key(name: str):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", name)]


def fetch_standard_ebooks_book(book_id: str, cfg: dict):
    out_dir = RAW_DIR / book_id
    out_dir.mkdir(parents=True, exist_ok=True)
    repo = cfg["repo"]
    api_url = f"https://api.github.com/repos/standardebooks/{repo}/contents/src/epub/text"
    items = fetch_json(api_url)
    names = [item["name"] for item in items if item["name"].endswith(".xhtml")]

    if "include" in cfg:
        selected = [n for n in names if n in cfg["include"]]
    else:
        excludes = cfg.get("exclude_prefixes", ())
        selected = [n for n in names if not n.startswith(excludes)]

    selected.sort(key=natural_sort_key)
    # Save manifest order
    (out_dir / "_order.json").write_text(json.dumps(selected, indent=2), encoding="utf-8")

    base_raw = f"https://raw.githubusercontent.com/standardebooks/{repo}/master/src/epub/text"
    for name in selected:
        download_file(f"{base_raw}/{name}", out_dir / name)

    return book_id, len(selected)


def list_ws_subpages(prefix: str, limit: int = 100) -> list[str]:
    url = (
        "https://en.wikisource.org/w/api.php?action=query&list=allpages&aplimit="
        + str(limit)
        + "&format=json&apprefix="
        + urllib.parse.quote(prefix)
    )
    data = fetch_json(url)
    return [x["title"] for x in data.get("query", {}).get("allpages", [])]


def fetch_wikisource_pages(book_id: str, pages: list[tuple[str, str]]):
    """Fetch clean plain-text paragraphs from English Wikisource API."""
    import time
    out_dir = RAW_DIR / book_id
    out_dir.mkdir(parents=True, exist_ok=True)
    order = []
    for ch_id, ws_title in pages:
        fname = f"{ch_id}.json"
        order.append(fname)
        dest = out_dir / fname
        if dest.exists() and dest.stat().st_size > 100:
            continue
        time.sleep(0.25)
        url = (
            "https://en.wikisource.org/w/api.php?action=parse&prop=text&format=json&redirects=1&page="
            + urllib.parse.quote(ws_title)
        )
        data = fetch_json(url)
        html = data.get("parse", {}).get("text", {}).get("*", "")
        paras = re.findall(r"<p[^>]*>(.*?)</p>", html, flags=re.S)
        clean_paras = []
        for p in paras:
            text = re.sub(r"<[^>]+>", "", p)
            text = re.sub(r"\[\d+\]", "", text)
            text = re.sub(r"\s+", " ", text).strip()
            if text and len(text) > 2:
                clean_paras.append(text)
        if clean_paras:
            dest.write_text(
                json.dumps(
                    {"title": ws_title.split("/")[-1].replace("_", " "), "paragraphs": clean_paras},
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
    valid_order = [f for f in order if (out_dir / f).exists() and (out_dir / f).stat().st_size > 100]
    (out_dir / "_order.json").write_text(json.dumps(valid_order, indent=2), encoding="utf-8")
    return book_id, len(valid_order)


def main():
    with ThreadPoolExecutor(max_workers=6) as pool:
        futures = [
            pool.submit(fetch_standard_ebooks_book, bid, cfg)
            for bid, cfg in STANDARD_EBOOKS_BOOKS.items()
        ]
        for fut in as_completed(futures):
            try:
                bid, count = fut.result()
                print(f"[SE] {bid}: {count} files")
            except Exception as e:
                print(f"[SE ERR] {e}")

    # Wikisource works not on Standard Ebooks
    bacon_pages = [
        (f"essay-{i}", t)
        for i, t in enumerate(list_ws_subpages("The Works of Francis Bacon/Volume 1/Essays/", 80), start=1)
    ]
    montaigne_pages = [
        (f"essay-{i}", t)
        for i, t in enumerate(list_ws_subpages("The Essays of Montaigne/Book I/", 60), start=1)
    ]
    ws_books = {
        "augustine-confessions": [
            (f"book-{i}", f"The Confessions of Saint Augustine (Outler)/Book {roman}")
            for i, roman in enumerate(["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII"], start=1)
        ],
        "bacon-essays": bacon_pages,
        "montaigne-essays": montaigne_pages,
        "galileo-two-new-sciences": [
            (f"day-{i}", f"Dialogues Concerning Two New Sciences/{day}")
            for i, day in enumerate(["First Day", "Second Day", "Third Day", "Fourth Day"], start=1)
        ],
    }

    for bid, pages in ws_books.items():
        try:
            _, count = fetch_wikisource_pages(bid, pages)
            print(f"[WS] {bid}: {count} sections")
        except Exception as e:
            print(f"[WS ERR] {bid}: {e}")


if __name__ == "__main__":
    main()
