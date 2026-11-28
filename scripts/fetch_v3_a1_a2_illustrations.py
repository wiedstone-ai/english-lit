import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = ROOT / "public" / "images"
HEADERS = {
    "User-Agent": "EnglishLitGradedReader/1.0 (educational; https://github.com/wiedstone-ai/english-lit)"
}

TARGETS = {
    # A1 Everyday Stories (classic children's book / Kate Greenaway / Jessie Willcox Smith / vintage storybook)
    "a1-everyday-stories/ch-1": ["Kate Greenaway morning", "Jessie Willcox Smith morning", "child waking up illustration"],
    "a1-everyday-stories/ch-2": ["vintage bicycle child illustration", "Kate Greenaway children play"],
    "a1-everyday-stories/ch-3": ["market fruit basket illustration", "Jessie Willcox Smith fruit"],
    "a1-everyday-stories/ch-4": ["Jessie Willcox Smith reading rain", "child reading window illustration"],
    "a1-everyday-stories/ch-5": ["child library books illustration", "Kate Greenaway reading"],
    "a1-everyday-stories/ch-6": ["family kitchen cooking illustration", "Jessie Willcox Smith kitchen"],
    "a1-everyday-stories/ch-7": ["Jessie Willcox Smith beach", "children sandcastle illustration"],
    "a1-everyday-stories/ch-8": ["planting tree child illustration", "Kate Greenaway garden"],
    # A1 Animal Stories
    "a1-animal-stories/ch-1": ["Cecil Aldin puppy", "lost puppy illustration"],
    "a1-animal-stories/ch-2": ["Beatrix Potter Squirrel Nutkin", "squirrel oak tree illustration"],
    "a1-animal-stories/ch-3": ["blue bird nest illustration", "bird eggs nest watercolor"],
    "a1-animal-stories/ch-4": ["barn owl watercolor illustration", "Beatrix Potter Old Brown owl"],
    "a1-animal-stories/ch-5": ["dolphin sea turtle illustration", "dolphin ocean watercolor"],
    "a1-animal-stories/ch-6": ["honeybee flower watercolor illustration", "bee garden illustration"],
    # A1 Grimm Short
    "a1-grimm-short/ch-1": ["Elves and the Shoemaker Arthur Rackham", "Elves and the Shoemaker Walter Crane"],
    "a1-grimm-short/ch-2": ["Frog Prince Walter Crane", "Frog Prince Arthur Rackham"],
    "a1-grimm-short/ch-3": ["Bremen Town Musicians illustration", "Town Musicians of Bremen"],
    "a1-grimm-short/ch-4": ["Golden Goose Leslie Brooke", "Golden Goose Walter Crane"],
    "a1-grimm-short/ch-5": ["Sweet Porridge Grimm illustration", "magic porridge pot illustration"],
    "a1-grimm-short/ch-6": ["Star Money Grimm illustration", "Sterntaler illustration"],
    # A2 Arabian Nights
    "a2-arabian-nights/ch-1": ["Aladdin magic lamp Edmund Dulac", "Aladdin Walter Crane"],
    "a2-arabian-nights/ch-2": ["Ali Baba Forty Thieves Edmund Dulac", "Ali Baba Maxfield Parrish"],
    "a2-arabian-nights/ch-3": ["Sinbad Valley of Diamonds Dulac", "Sinbad Roc illustration"],
    "a2-arabian-nights/ch-4": ["Fisherman and the Jinni Dulac", "Fisherman Genie Arabian Nights"],
    "a2-arabian-nights/ch-5": ["Ebony Horse Arabian Nights illustration", "Enchanted Horse Arabian Nights"],
    "a2-arabian-nights/ch-6": ["Arabian Nights judge merchant illustration", "Baghdad merchant Arabian Nights"],
    # A2 Perrault
    "a2-perrault-tales/ch-1": ["Cinderella Arthur Rackham", "Cinderella Edmund Dulac"],
    "a2-perrault-tales/ch-2": ["Puss in Boots Walter Crane", "Puss in Boots Gustave Dore"],
    "a2-perrault-tales/ch-3": ["Sleeping Beauty Arthur Rackham", "Sleeping Beauty Walter Crane"],
    "a2-perrault-tales/ch-4": ["Riquet with the Tuft illustration", "Ricky of the Tuft Perrault"],
    "a2-perrault-tales/ch-5": ["Hop o My Thumb Gustave Dore", "Le Petit Poucet Dore"],
    "a2-perrault-tales/ch-6": ["Diamonds and Toads Perrault", "Les Fees Perrault Dore"],
    # A2 Beatrix Potter Vol 2
    "a2-peter-rabbit-vol2/ch-1": ["Squirrel Nutkin Beatrix Potter"],
    "a2-peter-rabbit-vol2/ch-2": ["Tom Kitten Beatrix Potter"],
    "a2-peter-rabbit-vol2/ch-3": ["Jeremy Fisher Beatrix Potter"],
    "a2-peter-rabbit-vol2/ch-4": ["Two Bad Mice Beatrix Potter"],
    # A2 Robin Hood
    "a2-robin-hood/ch-1": ["Robin Hood Little John Howard Pyle", "Robin Hood Little John Walter Crane"],
    "a2-robin-hood/ch-2": ["Robin Hood Golden Arrow Howard Pyle", "Robin Hood shooting Howard Pyle"],
    "a2-robin-hood/ch-3": ["Robin Hood Friar Tuck Howard Pyle", "Friar Tuck N. C. Wyeth"],
    "a2-robin-hood/ch-4": ["Robin Hood Sir Richard Howard Pyle", "Robin Hood Sherwood Forest Howard Pyle"],
    "a2-robin-hood/ch-5": ["Maid Marian Robin Hood illustration", "Robin Hood N. C. Wyeth"],
    "a2-robin-hood/ch-6": ["King Richard Robin Hood Howard Pyle", "Robin Hood King Richard illustration"],
}


def search_commons(q: str) -> str | None:
    time.sleep(0.4)
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query",
        "list": "search",
        "srsearch": q,
        "srnamespace": 6,
        "srlimit": 6,
        "format": "json",
    })
    data = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=20).read())
    for r in data["query"]["search"]:
        t = r["title"]
        tl = t.lower()
        if tl.endswith((".jpg", ".jpeg", ".png")) and "geograph" not in tl:
            return t
    return None


def get_image_url(commons_title: str) -> tuple[str, str]:
    time.sleep(0.35)
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query",
        "titles": commons_title,
        "prop": "imageinfo",
        "iiprop": "url|mime",
        "iiurlwidth": 900,
        "format": "json",
    })
    data = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=20).read())
    page = next(iter(data["query"]["pages"].values()))
    info = page["imageinfo"][0]
    dl_url = info.get("thumburl") or info["url"]
    mime = info.get("mime", "image/jpeg")
    ext = "png" if "png" in mime or dl_url.lower().endswith(".png") else "jpg"
    return dl_url, ext


def main():
    for key, queries in TARGETS.items():
        book_id, ch_id = key.split("/")
        out_dir = IMAGES_DIR / book_id
        out_dir.mkdir(parents=True, exist_ok=True)
        if any((out_dir / f"{ch_id}.{e}").exists() for e in ("jpg", "png")):
            print(f"SKIP {key}", flush=True)
            continue
        title = None
        for q in queries:
            title = search_commons(q)
            if title:
                break
        if not title:
            print(f"MISS {key}", flush=True)
            continue
        dl_url, ext = get_image_url(title)
        dest = out_dir / f"{ch_id}.{ext}"
        time.sleep(0.3)
        dest.write_bytes(urllib.request.urlopen(urllib.request.Request(dl_url, headers=HEADERS), timeout=30).read())
        print(f"OK {key} -> {dest.name} ({title})", flush=True)


if __name__ == "__main__":
    main()
