"""
Fetch all 60 new v3 B1, B2, Unabridged Fiction, and Unabridged Non-Fiction texts into scripts/raw/.
Uses Standard Ebooks (via gh api + raw.githubusercontent.com) and Project Gutenberg for the remaining 6.
"""
import json
import re
import ssl
import subprocess
import time
import urllib.request
from pathlib import Path

RAW = Path(__file__).resolve().parent / "raw"
RAW.mkdir(parents=True, exist_ok=True)
CTX = ssl._create_unverified_context()
UA = {"User-Agent": "LiteraVocab/1.0 (https://github.com/wiedstone-ai/english-lit)"}
EXCLUDES = (
    "colophon", "dedication", "endnotes", "epigraph", "halftitlepage",
    "imprint", "introduction", "preface", "titlepage", "uncopyright",
    "frontispiece", "dramatis", "loi", "biographical", "appendix"
)

# (book_id, standardebooks_repo, include_list_or_None)
SE_BOOKS = [
    # B1 (10)
    ("b1-jungle-book", "rudyard-kipling_the-jungle-book", None),
    ("b1-treasure-island", "robert-louis-stevenson_treasure-island", None),
    ("b1-secret-garden", "frances-hodgson-burnett_the-secret-garden", None),
    ("b1-black-beauty", "anna-sewell_black-beauty", None),
    ("b1-wind-willows", "kenneth-grahame_the-wind-in-the-willows", None),
    ("b1-heidi", "johanna-spyri_heidi_elisabeth-p-stork", None),
    ("b1-anne-green-gables", "l-m-montgomery_anne-of-green-gables", None),
    ("b1-pinocchio", "carlo-collodi_the-adventures-of-pinocchio", None),
    ("b1-peter-pan", "j-m-barrie_peter-and-wendy", None),
    ("b1-tom-sawyer", "mark-twain_the-adventures-of-tom-sawyer", None),
    # B2 (9 via SE + 1 via Gutenberg)
    ("b2-sherlock-holmes", "arthur-conan-doyle_the-adventures-of-sherlock-holmes", None),
    ("b2-hound-baskervilles", "arthur-conan-doyle_the-hound-of-the-baskervilles", None),
    ("b2-time-machine", "h-g-wells_the-time-machine", None),
    ("b2-war-worlds", "h-g-wells_the-war-of-the-worlds", None),
    ("b2-around-world-80", "jules-verne_around-the-world-in-eighty-days_george-makepeace-towle", None),
    ("b2-dorian-gray", "oscar-wilde_the-picture-of-dorian-gray", None),
    ("b2-little-women", "louisa-may-alcott_little-women", None),
    ("b2-dracula", "bram-stoker_dracula", None),
    ("b2-great-gatsby", "f-scott-fitzgerald_the-great-gatsby", None),
    # Unabridged Fiction (20 via SE)
    ("jane-eyre", "charlotte-bronte_jane-eyre", None),
    ("wuthering-heights", "emily-bronte_wuthering-heights", None),
    ("great-expectations", "charles-dickens_great-expectations", None),
    ("tale-of-two-cities", "charles-dickens_a-tale-of-two-cities", None),
    ("moby-dick", "herman-melville_moby-dick", None),
    ("crime-and-punishment", "fyodor-dostoevsky_crime-and-punishment_constance-garnett", None),
    ("brothers-karamazov", "fyodor-dostoevsky_the-brothers-karamazov_constance-garnett", None),
    ("anna-karenina", "leo-tolstoy_anna-karenina_constance-garnett", None),
    ("don-quixote", "miguel-de-cervantes-saavedra_don-quixote_john-ormsby", None),
    ("count-of-monte-cristo", "alexandre-dumas_the-count-of-monte-cristo_chapman-and-hall", None),
    ("les-miserables", "victor-hugo_les-miserables_isabel-f-hapgood", None),
    ("scarlet-letter", "nathaniel-hawthorne_the-scarlet-letter", None),
    ("emma", "jane-austen_emma", None),
    ("robinson-crusoe", "daniel-defoe_the-life-and-adventures-of-robinson-crusoe", None),
    ("heart-of-darkness", "joseph-conrad_short-fiction", ["heart-of-darkness.xhtml"]),
    ("paradise-lost", "john-milton_paradise-lost", None),
    ("shakespeare-king-lear", "william-shakespeare_king-lear", None),
    ("shakespeare-othello", "william-shakespeare_othello", None),
    ("shakespeare-tempest", "william-shakespeare_the-tempest", None),
    ("chekhov-stories", "anton-chekhov_short-fiction_constance-garnett", None),
    # Unabridged Non-Fiction (15 via SE + 5 via Gutenberg)
    ("plato-symposium", "plato_dialogues_benjamin-jowett", ["symposium.xhtml"]),
    ("seneca-letters", "seneca_moral-letters-to-lucilius_richard-m-gummere", None),
    ("hobbes-leviathan", "thomas-hobbes_leviathan", None),
    ("rousseau-social-contract", "jean-jacques-rousseau_the-social-contract_g-d-h-cole", None),
    ("nietzsche-beyond-good-evil", "friedrich-nietzsche_beyond-good-and-evil_helen-zimmern", None),
    ("laozi-tao-te-ching", "laozi_tao-te-ching_james-legge", None),
    ("confucius-analects", "confucius_analects_james-legge", None),
    ("sun-tzu-art-of-war", "sun-tzu_the-art-of-war_lionel-giles", None),
    ("wollstonecraft-rights-woman", "mary-wollstonecraft_a-vindication-of-the-rights-of-woman", None),
    ("herodotus-histories", "herodotus_histories_g-c-macaulay", None),
    ("thucydides-peloponnesian", "thucydides_history-of-the-peloponnesian-war_richard-crawley", None),
    ("franklin-autobiography", "benjamin-franklin_the-autobiography-of-benjamin-franklin", None),
    ("douglass-narrative", "frederick-douglass_narrative-of-the-life-of-frederick-douglass", None),
    ("washington-up-from-slavery", "booker-t-washington_up-from-slavery", None),
    ("thoreau-walden", "henry-david-thoreau_walden", None),
]

GUTENBERG_BOOKS = [
    ("b2-20k-leagues", 164),
    ("aristotle-politics", 6762),
    ("kant-metaphysics-morals", 5682),
    ("tocqueville-democracy", 815),
    ("faraday-candle", 14474),
    ("einstein-relativity", 5001),
]


def nat_key(s: str):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", s)]


def fetch_se_book(bid: str, repo: str, inc: list[str] | None):
    out = RAW / bid
    out.mkdir(parents=True, exist_ok=True)
    if (out / "_order.json").exists():
        order = json.loads((out / "_order.json").read_text(encoding="utf-8"))
        if order and all((out / n).exists() for n in order):
            print(f"SKIP SE {bid} ({len(order)} ch)", flush=True)
            return

    raw_json = subprocess.check_output(
        ["gh", "api", f"repos/standardebooks/{repo}/contents/src/epub/text"],
        text=True,
    )
    items = json.loads(raw_json)
    names = [x["name"] for x in items if x["name"].endswith(".xhtml")]
    if inc:
        sel = [n for n in names if n in inc]
    else:
        sel = [n for n in names if not n.startswith(EXCLUDES)]
    sel.sort(key=nat_key)
    # Cap huge anthologies like Chekhov/Seneca to 25 chapters if > 30 so JSON stays fast, or keep all if reasonable
    if len(sel) > 45 and bid in ("chekhov-stories", "seneca-letters"):
        sel = sel[:30]
    (out / "_order.json").write_text(json.dumps(sel, indent=2), encoding="utf-8")

    base = f"https://raw.githubusercontent.com/standardebooks/{repo}/master/src/epub/text"
    for n in sel:
        dest = out / n
        if not dest.exists():
            req = urllib.request.Request(f"{base}/{n}", headers=UA)
            dest.write_bytes(urllib.request.urlopen(req, timeout=20, context=CTX).read())
    print(f"OK SE {bid} -> {len(sel)} files", flush=True)


def fetch_gutenberg_book(bid: str, gid: int):
    out = RAW / bid
    out.mkdir(parents=True, exist_ok=True)
    if (out / "gutenberg.txt").exists() and (out / "gutenberg.txt").stat().st_size > 10000:
        print(f"SKIP PG {bid}", flush=True)
        return
    time.sleep(1.0)
    urls = [
        f"https://www.gutenberg.org/cache/epub/{gid}/pg{gid}.txt",
        f"https://www.gutenberg.org/files/{gid}/{gid}-0.txt",
        f"https://www.gutenberg.org/files/{gid}/{gid}.txt",
    ]
    for u in urls:
        try:
            req = urllib.request.Request(u, headers=UA)
            data = urllib.request.urlopen(req, timeout=25, context=CTX).read()
            if len(data) > 5000:
                (out / "gutenberg.txt").write_bytes(data)
                print(f"OK PG {bid} (#{gid}, {len(data)//1024} KB)", flush=True)
                return
        except Exception:
            continue
    print(f"WARN PG {bid} (#{gid}) failed", flush=True)


def main():
    for bid, repo, inc in SE_BOOKS:
        try:
            fetch_se_book(bid, repo, inc)
        except Exception as e:
            print(f"ERR SE {bid}: {e}", flush=True)
    for bid, gid in GUTENBERG_BOOKS:
        fetch_gutenberg_book(bid, gid)


if __name__ == "__main__":
    main()
