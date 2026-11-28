"""
Fetch authentic public-domain classic book illustrations (cover + up to 6 distinct interior plates per book)
from Wikimedia Commons for all 60 new v3 B1, B2, Unabridged Fiction, and Unabridged Non-Fiction books.
Saves into public/images/<book-id>/ and writes scripts/v3_illustrations_manifest.json.
"""
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG_ROOT = ROOT / "public" / "images"
MANIFEST_PATH = ROOT / "scripts" / "v3_illustrations_manifest.json"
HEADERS = {
    "User-Agent": "EnglishLitGradedReader/1.0 (educational; https://github.com/wiedstone-ai/english-lit)"
}

BOOK_QUERIES = {
    # B1 (10)
    "b1-jungle-book": ("The Jungle Book 1894 illustration", "John Lockwood Kipling Jungle Book"),
    "b1-treasure-island": ("Treasure Island N. C. Wyeth", "Treasure Island Walter Paget"),
    "b1-secret-garden": ("The Secret Garden 1911", "Maria Louise Kirk Secret Garden"),
    "b1-black-beauty": ("Black Beauty illustration", "Black Beauty Cecil Aldin"),
    "b1-wind-willows": ("The Wind in the Willows illustration", "Paul Bransom Wind in the Willows"),
    "b1-heidi": ("Heidi Jessie Willcox Smith", "Heidi Johanna Spyri illustration"),
    "b1-anne-green-gables": ("Anne of Green Gables 1908", "Anne of Green Gables illustration"),
    "b1-pinocchio": ("Pinocchio Carlo Chiostri", "Pinocchio Attilio Mussino"),
    "b1-peter-pan": ("Peter Pan Arthur Rackham", "Peter and Wendy F. D. Bedford"),
    "b1-tom-sawyer": ("Adventures of Tom Sawyer 1876", "True Williams Tom Sawyer"),
    # B2 (10)
    "b2-sherlock-holmes": ("Sidney Paget Sherlock Holmes", "Adventures of Sherlock Holmes Paget"),
    "b2-hound-baskervilles": ("Hound of the Baskervilles Sidney Paget", "Baskervilles Paget"),
    "b2-time-machine": ("The Time Machine 1895", "H. G. Wells Time Machine illustration"),
    "b2-war-worlds": ("The War of the Worlds Alvim Correa", "War of the Worlds Warwick Goble"),
    "b2-around-world-80": ("Around the World in Eighty Days Neuville", "Tour du monde en quatre-vingts jours"),
    "b2-20k-leagues": ("Twenty Thousand Leagues Under the Seas Neuville", "Vingt mille lieues sous les mers"),
    "b2-dorian-gray": ("The Picture of Dorian Gray", "Dorian Gray Henry Keen"),
    "b2-little-women": ("Little Women Jessie Willcox Smith", "Little Women Frank T. Merrill"),
    "b2-dracula": ("Dracula 1897", "Dracula Bram Stoker illustration"),
    "b2-great-gatsby": ("The Great Gatsby 1925 cover", "F. Scott Fitzgerald 1925"),
    # Unabridged Fiction (20)
    "jane-eyre": ("Jane Eyre F. H. Townsend", "Jane Eyre illustration"),
    "wuthering-heights": ("Wuthering Heights illustration", "Emily Bronte Wuthering Heights"),
    "great-expectations": ("Great Expectations Marcus Stone", "Great Expectations F. A. Fraser"),
    "tale-of-two-cities": ("A Tale of Two Cities Phiz", "Tale of Two Cities Fred Barnard"),
    "moby-dick": ("Moby Dick Rockwell Kent", "Moby-Dick illustration"),
    "crime-and-punishment": ("Crime and Punishment illustration", "Raskolnikov Dostoevsky"),
    "brothers-karamazov": ("Brothers Karamazov illustration", "Fyodor Dostoevsky portrait"),
    "anna-karenina": ("Anna Karenina illustration", "Leo Tolstoy Anna Karenina"),
    "don-quixote": ("Don Quixote Gustave Dore", "Don Quixote Dore"),
    "count-of-monte-cristo": ("Count of Monte Cristo illustration", "Le Comte de Monte-Cristo"),
    "les-miserables": ("Les Miserables Emile Bayard", "Les Miserables Gustave Brion"),
    "scarlet-letter": ("The Scarlet Letter Hugh Thomson", "Scarlet Letter Hawthorne illustration"),
    "emma": ("Emma Hugh Thomson", "Emma Jane Austen C. E. Brock"),
    "robinson-crusoe": ("Robinson Crusoe N. C. Wyeth", "Robinson Crusoe Walter Paget"),
    "heart-of-darkness": ("Heart of Darkness Conrad", "Joseph Conrad portrait"),
    "paradise-lost": ("Paradise Lost Gustave Dore", "John Milton Paradise Lost Blake"),
    "shakespeare-king-lear": ("King Lear painting", "King Lear Boydell"),
    "shakespeare-othello": ("Othello painting", "Othello Boydell"),
    "shakespeare-tempest": ("The Tempest Arthur Rackham", "The Tempest Dulac"),
    "chekhov-stories": ("Anton Chekhov portrait", "Chekhov illustration"),
    # Unabridged Non-Fiction (20)
    "aristotle-politics": ("Aristotle bust", "School of Athens Aristotle"),
    "plato-symposium": ("Plato Symposium Anselm Feuerbach", "Plato bust"),
    "seneca-letters": ("Seneca bust", "Peter Paul Rubens Seneca"),
    "hobbes-leviathan": ("Leviathan 1651 frontispiece", "Thomas Hobbes portrait"),
    "rousseau-social-contract": ("Jean-Jacques Rousseau Allan Ramsay", "Du contrat social 1762"),
    "kant-metaphysics-morals": ("Immanuel Kant portrait", "Kant Konigsberg"),
    "nietzsche-beyond-good-evil": ("Friedrich Nietzsche portrait", "Nietzsche Sils Maria"),
    "laozi-tao-te-ching": ("Laozi painting", "Lao Tzu water buffalo"),
    "confucius-analects": ("Confucius portrait", "Confucius painting"),
    "sun-tzu-art-of-war": ("Sun Tzu", "Art of War bamboo slips"),
    "tocqueville-democracy": ("Alexis de Tocqueville portrait", "Democracy in America title"),
    "wollstonecraft-rights-woman": ("Mary Wollstonecraft John Opie", "Vindication of the Rights of Woman 1792"),
    "herodotus-histories": ("Herodotus bust", "Herodotus History"),
    "thucydides-peloponnesian": ("Thucydides bust", "Pericles Funeral Oration painting"),
    "franklin-autobiography": ("Benjamin Franklin Duplessis", "Benjamin Franklin printing"),
    "douglass-narrative": ("Frederick Douglass portrait", "Frederick Douglass 1856"),
    "washington-up-from-slavery": ("Booker T. Washington portrait", "Tuskegee Institute 1900"),
    "thoreau-walden": ("Henry David Thoreau portrait", "Walden Pond 1854"),
    "faraday-candle": ("Michael Faraday portrait", "Faraday Christmas Lecture"),
    "einstein-relativity": ("Albert Einstein 1921", "Einstein Relativity 1920"),
}


def search_commons(q: str, limit: int = 8) -> list[str]:
    time.sleep(0.35)
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query",
        "list": "search",
        "srsearch": q,
        "srnamespace": 6,
        "srlimit": limit,
        "format": "json",
    })
    data = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=20).read())
    return [
        r["title"]
        for r in data["query"]["search"]
        if r["title"].lower().endswith((".jpg", ".jpeg", ".png")) and "geograph" not in r["title"].lower()
    ]


def download_commons(commons_title: str, dest_stem: Path) -> str | None:
    time.sleep(0.3)
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query",
        "titles": commons_title,
        "prop": "imageinfo",
        "iiprop": "url|mime",
        "iiurlwidth": 850,
        "format": "json",
    })
    data = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=20).read())
    page = next(iter(data["query"]["pages"].values()))
    if "imageinfo" not in page:
        return None
    info = page["imageinfo"][0]
    dl_url = info.get("thumburl") or info["url"]
    mime = info.get("mime", "image/jpeg")
    ext = "png" if "png" in mime or dl_url.lower().endswith(".png") else "jpg"
    dest = dest_stem.with_suffix(f".{ext}")
    time.sleep(0.25)
    dest.write_bytes(urllib.request.urlopen(urllib.request.Request(dl_url, headers=HEADERS), timeout=25).read())
    return dest.name


def main():
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8")) if MANIFEST_PATH.exists() else {}

    for bid, (q1, q2) in BOOK_QUERIES.items():
        if bid in manifest and manifest[bid].get("plates"):
            print(f"SKIP {bid} ({len(manifest[bid]['plates'])} plates)", flush=True)
            continue

        out_dir = IMG_ROOT / bid
        out_dir.mkdir(parents=True, exist_ok=True)

        hits = []
        for q in (q1, q2):
            try:
                for h in search_commons(q, 8):
                    if h not in hits:
                        hits.append(h)
            except Exception as e:
                print(f"WARN search {bid} ({q}): {e}", flush=True)
            if len(hits) >= 6:
                break

        plates = []
        for idx, title in enumerate(hits[:6]):
            stem = out_dir / ("cover" if idx == 0 else f"plate-{idx}")
            try:
                fname = download_commons(title, stem)
                if fname:
                    clean_cap = title.replace("File:", "").rsplit(".", 1)[0].replace("_", " ")
                    plates.append({
                        "src": f"images/{bid}/{fname}",
                        "caption": f"Classic Illustration — {clean_cap[:90]}",
                    })
            except Exception as e:
                print(f"WARN dl {bid} {title}: {e}", flush=True)

        manifest[bid] = {
            "cover": plates[0] if plates else None,
            "plates": plates,
        }
        MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"OK {bid}: {len(plates)} plates", flush=True)


if __name__ == "__main__":
    main()
