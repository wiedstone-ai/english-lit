import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = ROOT / "public" / "images"
BOOKS_DIR = ROOT / "public" / "data" / "books"
BOOKS_JSON = ROOT / "public" / "data" / "books.json"

HEADERS = {
    "User-Agent": "EnglishLitGradedReader/1.0 (educational; https://github.com/wiedstone-ai/english-lit)"
}


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(path: Path, data) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")


def build_mapping() -> tuple[dict[str, str], dict[str, dict[str, str]]]:
    details = load_json(ROOT / "scripts" / "b1_b2_details.json")
    pool = load_json(ROOT / "scripts" / "b1_b2_commons_pool.json")
    oz_plates = load_json(ROOT / "scripts" / "oz_plates.json")

    covers = {
        "alice-wonderland": "File:Alice's Adventures in Wonderland cover (1865).jpg",
        "christmas-carol": "File:A Christmas Carol. Illustrated by Arthur Rackham.jpg",
        "wizard-of-oz": "File:The Wonderful Wizard of Oz Book Cover.jpg",
        "jekyll-hyde": "File:Strange Case of Dr Jekyll and Mr Hyde 001.jpg",
        "call-of-the-wild": "File:1903 06 20 Call-of-the-Wild-Sat-Eve-Post-Cover (cropped).jpg",
        "o-henry-stories": "File:TheFourMillion.png",
    }

    # Alice: pick 12 numbered John Tenniel plates spread evenly across chapters I-XII
    tenniel = [
        f for f in details["alice"]
        if re.match(r"^File:Alice par John Tenniel \d+\.png$", f)
    ]
    tenniel.sort(key=lambda s: int(re.search(r"(\d+)\.png$", s).group(1)))
    alice_picks = [tenniel[min(len(tenniel) - 1, round(i * (len(tenniel) - 1) / 11))] for i in range(12)]

    # Oz: combine Baum plates + other Denslow plates (excluding back/cover) to get 24 distinct illustrations
    oz_all = []
    seen_oz = set()
    for f in oz_plates + details["oz"]:
        fl = f.lower()
        if any(bad in fl for bad in ("cover", "back", "title", "spine", "copyright")):
            continue
        if f not in seen_oz:
            seen_oz.add(f)
            oz_all.append(f)

    def oz_sort_key(s: str):
        m = re.search(r"p\s*(\d+)", s, re.I)
        return (0, int(m.group(1)), s) if m else (1, 9999, s)

    oz_all.sort(key=oz_sort_key)
    oz_picks = oz_all[:24]

    # Christmas Carol (5 Staves - John Leech 1843)
    carol_picks = [
        "File:A Christmas Carol Marley's Ghost by John Leech.jpg",
        "File:A Christmas Carol, Mr Fezziwig's Ball, by John Leech.jpg",
        "File:A Christmas Carol The Second of The Three Spirits by John Leech.jpg",
        "File:A Christmas Carol, The Last of the Spirits, by John Leech.jpg",
        "File:A Christmas Carol, Scrooge and Bob Cratchit after Scrooge's redemption, by John Leech.jpg",
    ]

    # Jekyll & Hyde (10 Chapters - Charles Raymond Macauley 1904)
    jekyll_picks = [
        "File:Jekyll.and.Hyde.Ch1.Drawing1.jpg",
        "File:Jekyll.and.Hyde.Ch2.Drawing1.jpg",
        "File:Jekyll.and.Hyde.Ch3.Drawing1.jpg",
        "File:Jekyll.and.Hyde.Ch4.Drawing1.jpg",
        "File:Jekyll.and.Hyde.Ch5.Drawing1.jpg",
        "File:Jekyll.and.Hyde.Ch6.Drawing1.jpg",
        "File:Jekyll.and.Hyde.Ch1.Drawing2.JPG",
        "File:Jekyll.and.Hyde.Ch8.Drawing1.jpg",
        "File:Jekyll.and.Hyde.Ch9.Drawing1.jpg",
        "File:Jekyll.and.Hyde.Ch10.Drawing1.jpg",
    ]

    # Call of the Wild (7 Chapters - 1903 original illustrations)
    call_picks = pool["call_wild"][:7]

    # O. Henry (10 Stories)
    ohenry_picks = [
        "File:O. Henry. Cabbages and Kings (1904) cover.jpg",
        "File:The Trimmed Lamp (1907), cover.jpg",
        "File:Heart of the West (1907), cover.jpg",
        "File:The ransom of Red Chief and other O. Henry stories for boys 072.jpg",
        "File:The Cop and the Anthem (1917) - 1.jpg",
        "File:The ransom of Red Chief and other O. Henry stories for boys 216.jpg",
        "File:The ransom of Red Chief and other O. Henry stories for boys 264.jpg",
        "File:FourMillion16.png",
        "File:The Trimmed Lamp, illustration on page i.jpg",
        "File:RansomHenry.jpg",
    ]

    chapters = {
        "alice-wonderland": {f"ch-{i+1}": alice_picks[i] for i in range(12)},
        "christmas-carol": {f"ch-{i+1}": carol_picks[i] for i in range(5)},
        "wizard-of-oz": {f"ch-{i+1}": oz_picks[i] for i in range(24)},
        "jekyll-hyde": {f"ch-{i+1}": jekyll_picks[i] for i in range(10)},
        "call-of-the-wild": {f"ch-{i+1}": call_picks[i] for i in range(7)},
        "o-henry-stories": {f"ch-{i+1}": ohenry_picks[i] for i in range(10)},
        "telltale-heart": {
            "story-8": "File:Purloined Letter illustration, 1902.jpg",
            "story-10": "File:Poe the oval portrait.JPG",
        },
    }
    return covers, chapters


def get_image_url(commons_title: str) -> tuple[str, str]:
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query",
        "titles": commons_title,
        "prop": "imageinfo",
        "iiprop": "url|mime",
        "iiurlwidth": 900,
        "format": "json",
    })
    req = urllib.request.Request(url, headers=HEADERS)
    data = json.loads(urllib.request.urlopen(req, timeout=20).read().decode("utf-8"))
    pages = data["query"]["pages"]
    page = next(iter(pages.values()))
    if "imageinfo" not in page:
        raise RuntimeError(f"No imageinfo for {commons_title}")
    info = page["imageinfo"][0]
    dl_url = info.get("thumburl") or info["url"]
    mime = info.get("mime", "image/jpeg")
    ext = "png" if "png" in mime or dl_url.lower().endswith(".png") else "jpg"
    return dl_url, ext


def download_file(url: str, dest: Path) -> None:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        dest.write_bytes(resp.read())


def main() -> None:
    covers, chapters = build_mapping()
    books_index = load_json(BOOKS_JSON)
    books_by_id = {b["id"]: b for b in books_index}

    # 1. Covers
    for book_id, commons_title in covers.items():
        out_dir = IMAGES_DIR / book_id
        out_dir.mkdir(parents=True, exist_ok=True)
        time.sleep(0.45)
        dl_url, ext = get_image_url(commons_title)
        dest = out_dir / f"cover.{ext}"
        time.sleep(0.35)
        download_file(dl_url, dest)
        rel = f"images/{book_id}/cover.{ext}"

        meta_path = BOOKS_DIR / book_id / "meta.json"
        meta = load_json(meta_path)
        meta["coverImage"] = rel
        save_json(meta_path, meta)

        if book_id in books_by_id:
            books_by_id[book_id]["coverImage"] = rel
        print(f"COVER {book_id} -> {dest.name} ({dest.stat().st_size // 1024} KB)", flush=True)

    save_json(BOOKS_JSON, books_index)

    # 2. Chapters
    for book_id, ch_map in chapters.items():
        out_dir = IMAGES_DIR / book_id
        out_dir.mkdir(parents=True, exist_ok=True)
        for ch_id, commons_title in ch_map.items():
            time.sleep(0.45)
            dl_url, ext = get_image_url(commons_title)
            dest = out_dir / f"{ch_id}.{ext}"
            time.sleep(0.35)
            download_file(dl_url, dest)
            rel = f"images/{book_id}/{ch_id}.{ext}"

            ch_path = BOOKS_DIR / book_id / f"{ch_id}.json"
            ch_data = load_json(ch_path)
            ch_data["illustration"] = {
                "src": rel,
                "caption": f"Classic Book Illustration — {ch_data['title']}",
            }
            save_json(ch_path, ch_data)
            print(f"CH {book_id}/{ch_id} -> {dest.name} ({dest.stat().st_size // 1024} KB)", flush=True)


if __name__ == "__main__":
    main()
