import json
import os
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = ROOT / "public" / "images"
BOOKS_DIR = ROOT / "public" / "data" / "books"

HEADERS = {
    "User-Agent": "EnglishLitGradedReader/1.0 (educational; https://github.com/wiedstone-ai/english-lit)"
}

STORYBOOK_FILES = {
    "a1-folk-tales/ch-1": "File:Three little pigs 1904 straw house.jpg",
    "a1-folk-tales/ch-2": "File:WalterCrane-Little Red Riding Hood-4.png",
    "a1-folk-tales/ch-3": "File:The Three Bears - Project Gutenberg eText 17034.jpg",
    "a1-folk-tales/ch-4": "File:The Gingerbread Man.jpg",
    "a1-folk-tales/ch-5": "File:The Little Red Hen illustration.jpg",
    "a1-folk-tales/ch-6": "File:Walter Crane15.jpg",
    "a1-andersen-tales/ch-1": "File:The Ugly Duckling cropped.jpg",
    "a1-andersen-tales/ch-2": "File:Edmund Dulac - Princess and pea.jpg",
    "a1-andersen-tales/ch-3": "File:Those must be splendid clothes, thought the Emperor.jpg",
    "a1-andersen-tales/ch-4": "File:Calineczka VP ubt.jpeg",
    "a1-andersen-tales/ch-5": "File:Bertall ill Intrepide Soldat de plomb Le Couple.png",
    "aesop-fables/ch-1": "File:The Tortoise and the Hare - Project Gutenberg etext 19994.jpg",
    "aesop-fables/ch-2": "File:The Fox and the Grapes - Project Gutenberg etext 19994.jpg",
    "aesop-fables/ch-3": "File:The Boy Who Cried Wolf - Project Gutenberg etext 19994.jpg",
    "aesop-fables/ch-4": "File:The Lion and the Mouse - Project Gutenberg etext 19994.jpg",
    "aesop-fables/ch-5": "File:The Ant and the Grasshopper - Project Gutenberg etext 19994.jpg",
    "aesop-fables/ch-6": "File:The Crow and the Pitcher - Project Gutenberg etext 19994.jpg",
    "aesop-fables/ch-7": "File:Page 39 illustration to Three hundred Aesop's fables (Townsend).png",
    "aesop-fables/ch-8": "File:The Town Mouse and the Country Mouse - country mice - Project Gutenberg etext 19994.jpg",
    "aesop-fables/ch-9": "File:The Goose That Laid the Golden Eggs - Project Gutenberg etext 19994.jpg",
    "aesop-fables/ch-10": "File:The North Wind and the Sun - Wind - Project Gutenberg etext 19994.jpg",
    "aesop-fables/ch-11": "File:Page 158 illustration from The Fables of Æsop (Jacobs).png",
    "aesop-fables/ch-12": "File:Page 19 illustration from The Fables of Æsop (Jacobs).png",
    "aesop-fables/ch-13": "File:Page 182 illustration from The Fables of Æsop (Jacobs).png",
    "aesop-fables/ch-14": "File:Page 172 illustration from The Fables of Æsop (Jacobs).png",
    "aesop-fables/ch-15": "File:Wolfinfleece.png",
    "aesop-fables/ch-16": "File:Aesops Fables-Rackham-065-1.jpg",
    "aesop-fables/ch-17": "File:The Frogs Who Desired a King - Project Gutenberg etext 19994.jpg",
    "aesop-fables/ch-18": "File:Moitte-Oudry-La Fontaine-L'ours et les deux compagnons.jpg",
    "aesop-fables/ch-19": "File:Page 78 illustration from The Fables of Æsop (Jacobs).png",
    "aesop-fables/ch-20": "File:Page 117 illustration from The Fables of Æsop (Jacobs).png",
    "a2-peter-rabbit/ch-1": "File:An-Original-Illustration-Of-Peter-Rabbit-From-1902-Author-Beatrix-Potter.jpg",
    "a2-peter-rabbit/ch-2": "File:Beatrix-potter-inside-cover-benjamin-bunny.png",
    "a2-peter-rabbit/ch-3": "File:Beatrix-potter-inside-cover-jemima-puddle-duck-transparent.png",
    "a2-peter-rabbit/ch-4": "File:The Tale of Mrs Tiggy-Winkle first edition cover.jpg",
}


def get_image_url(commons_title: str) -> tuple[str, str]:
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query",
        "titles": commons_title,
        "prop": "imageinfo",
        "iiprop": "url|mime",
        "iiurlwidth": 960,
        "format": "json",
    })
    req = urllib.request.Request(url, headers=HEADERS)
    data = json.loads(urllib.request.urlopen(req, timeout=20).read().decode("utf-8"))
    pages = data["query"]["pages"]
    page = next(iter(pages.values()))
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
    for key, commons_title in STORYBOOK_FILES.items():
        book_id, ch_id = key.split("/")
        out_dir = IMAGES_DIR / book_id
        out_dir.mkdir(parents=True, exist_ok=True)

        # Remove old ch-X.svg if present
        old_svg = out_dir / f"{ch_id}.svg"
        if old_svg.exists():
            old_svg.unlink()

        time.sleep(0.5)
        dl_url, ext = get_image_url(commons_title)
        dest = out_dir / f"{ch_id}.{ext}"

        time.sleep(0.4)
        download_file(dl_url, dest)
        size_kb = dest.stat().st_size // 1024

        # Update chapter JSON
        ch_json_path = BOOKS_DIR / book_id / f"{ch_id}.json"
        ch_data = json.loads(ch_json_path.read_text(encoding="utf-8"))
        ch_data["illustration"] = {
            "src": f"images/{book_id}/{ch_id}.{ext}",
            "caption": f"Classic Storybook Illustration — {ch_data['title']}",
        }
        ch_json_path.write_text(json.dumps(ch_data, ensure_ascii=False), encoding="utf-8")
        print(f"OK {key} -> {dest.name} ({size_kb} KB)", flush=True)


if __name__ == "__main__":
    main()
