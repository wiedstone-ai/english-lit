"""
Fetch and optimize public domain cover & interior illustrations from Wikimedia Commons
for all 26 Liberal Arts unabridged works.
"""
import json
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from PIL import Image

IMG_ROOT = Path(__file__).resolve().parent.parent / "public" / "images"
UA = {"User-Agent": "LiteraVocab/1.0 (https://github.com/wiedstone-ai/litera-vocab)"}

BOOK_ART = {
    "plato-apology": {
        "cover": ("Jacques-Louis David The Death of Socrates", "The Death of Socrates (Jacques-Louis David, 1787)"),
        "interior": ("Socrates Louvre bust", "Patung Dada Sokrates (Museum Louvre, Public Domain)"),
    },
    "plato-republic": {
        "cover": ("School of Athens Raphael", "The School of Athens (Raphael, 1511)"),
        "interior": ("Plato bust Vatican", "Patung Dada Plato (Public Domain)"),
    },
    "aristotle-ethics": {
        "cover": ("Rembrandt Aristotle with a Bust of Homer", "Aristotle with a Bust of Homer (Rembrandt, 1653)"),
        "interior": ("Aristotle Altemps", "Patung Dada Aristoteles (Public Domain)"),
    },
    "marcus-aurelius-meditations": {
        "cover": ("Marcus Aurelius Capitoline bust", "Patung Dada Marcus Aurelius (Public Domain)"),
        "interior": ("Equestrian Statue of Marcus Aurelius", "Patung Berkuda Marcus Aurelius di Roma (Public Domain)"),
    },
    "epictetus-discourses": {
        "cover": ("Epictetus engraving", "Ilustrasi Klasik Epictetus (Public Domain)"),
        "interior": ("Epicteti Enchiridion title page", "Halaman Judul Edisi Klasik Epictetus (Public Domain)"),
    },
    "augustine-confessions": {
        "cover": ("Saint Augustine Botticelli", "Saint Augustine in His Study (Sandro Botticelli, c. 1480)"),
        "interior": ("Philippe de Champaigne Saint Augustine", "Saint Augustine (Philippe de Champaigne, c. 1645)"),
    },
    "descartes-method": {
        "cover": ("Frans Hals Portrait of Rene Descartes", "Portrait of René Descartes (Frans Hals, c. 1649)"),
        "interior": ("Discours de la methode 1637", "Halaman Judul Edisi Pertama Discours de la Méthode (1637)"),
    },
    "hume-enquiry": {
        "cover": ("Allan Ramsay David Hume", "Portrait of David Hume (Allan Ramsay, 1766)"),
        "interior": ("David Hume Enquiry Concerning Human Understanding title", "Edisi Klasik Enquiry Concerning Human Understanding (Public Domain)"),
    },
    "bacon-essays": {
        "cover": ("Paul van Somer Francis Bacon", "Portrait of Francis Bacon (Paul van Somer, 1617)"),
        "interior": ("Instauratio Magna 1620 title page", "Frontispiece Instauratio Magna (1620, Public Domain)"),
    },
    "montaigne-essays": {
        "cover": ("Michel de Montaigne portrait", "Potret Klasik Michel de Montaigne (Public Domain)"),
        "interior": ("Essais Montaigne 1588", "Halaman Judul Edisi Klasik Essais de Montaigne (Public Domain)"),
    },
    "emerson-essays": {
        "cover": ("Ralph Waldo Emerson Hawes", "Potret Ralph Waldo Emerson (Public Domain)"),
        "interior": ("Ralph Waldo Emerson study Concord", "Ruang Kerja Ralph Waldo Emerson di Concord (Public Domain)"),
    },
    "mill-on-liberty": {
        "cover": ("John Stuart Mill George Frederic Watts", "Portrait of John Stuart Mill (G. F. Watts, 1873)"),
        "interior": ("On Liberty 1859 title page", "Halaman Judul Edisi Pertama On Liberty (1859)"),
    },
    "machiavelli-prince": {
        "cover": ("Santi di Tito Niccolo Machiavelli", "Portrait of Niccolò Machiavelli (Santi di Tito)"),
        "interior": ("Il Principe 1550", "Edisi Klasik Il Principe (The Prince, Public Domain)"),
    },
    "locke-government": {
        "cover": ("John Locke Godfrey Kneller", "Portrait of John Locke (Godfrey Kneller, 1697)"),
        "interior": ("Two Treatises of Government 1690", "Halaman Judul Two Treatises of Government (1690)"),
    },
    "smith-wealth-of-nations": {
        "cover": ("Adam Smith Muir", "Potret Adam Smith (Public Domain)"),
        "interior": ("Wealth of Nations 1776 title page", "Halaman Judul Edisi Pertama The Wealth of Nations (1776)"),
    },
    "federalist-papers": {
        "cover": ("The Federalist 1788 title page", "Halaman Judul Edisi Pertama The Federalist (1788)"),
        "interior": ("Alexander Hamilton John Trumbull", "Portrait of Alexander Hamilton (John Trumbull, 1806)"),
    },
    "darwin-beagle": {
        "cover": ("HMS Beagle Straits of Magellan Conrad Martens", "HMS Beagle in the Straits of Magellan (Conrad Martens)"),
        "interior": ("Charles Darwin George Richmond", "Portrait of Charles Darwin (George Richmond, c. 1840)"),
    },
    "darwin-origin": {
        "cover": ("Origin of Species 1859 title page", "Halaman Judul Edisi Pertama On the Origin of Species (1859)"),
        "interior": ("Darwin Tree of Life 1837", "Sketsa 'Tree of Life' oleh Charles Darwin (1837)"),
    },
    "galileo-two-new-sciences": {
        "cover": ("Galileo Galilei Justus Sustermans", "Portrait of Galileo Galilei (Justus Sustermans, 1636)"),
        "interior": ("Discorsi e dimostrazioni matematiche 1638", "Halaman Judul Discorsi (Two New Sciences, 1638)"),
    },
    "homer-odyssey": {
        "cover": ("Odysseus and the Sirens Waterhouse", "Ulysses and the Sirens (J. W. Waterhouse, 1891)"),
        "interior": ("Flaxman Odyssey", "Ilustrasi Klasik The Odyssey oleh John Flaxman (Public Domain)"),
    },
    "homer-iliad": {
        "cover": ("Triumph of Achilles Franz Matsch", "The Triumph of Achilles (Franz Matsch, 1892)"),
        "interior": ("Flaxman Iliad", "Ilustrasi Klasik The Iliad oleh John Flaxman (Public Domain)"),
    },
    "dante-divine-comedy": {
        "cover": ("Gustave Dore Dante Inferno", "Ilustrasi Dante's Inferno oleh Gustave Doré (Public Domain)"),
        "interior": ("Gustave Dore Paradiso", "Ilustrasi Dante's Paradiso oleh Gustave Doré (Public Domain)"),
    },
    "shakespeare-hamlet": {
        "cover": ("Hamlet Delacroix", "Hamlet and Horatio in the Graveyard (Eugène Delacroix, 1839)"),
        "interior": ("Ophelia Millais", "Ophelia (John Everett Millais, 1851–1852)"),
    },
    "shakespeare-macbeth": {
        "cover": ("Ellen Terry Lady Macbeth Sargent", "Ellen Terry as Lady Macbeth (John Singer Sargent, 1889)"),
        "interior": ("Three Witches Fuseli", "The Three Witches (Henry Fuseli, 1783)"),
    },
    "swift-gulliver": {
        "cover": ("Jonathan Swift Charles Jervas", "Portrait of Jonathan Swift (Charles Jervas, c. 1718)"),
        "interior": ("Gulliver Travels Grandville", "Ilustrasi Klasik Gulliver's Travels oleh J. J. Grandville (Public Domain)"),
    },
    "austen-pride-prejudice": {
        "cover": ("Pride and Prejudice Hugh Thomson 1894", "Sampul Edisi Klasik 1894 oleh Hugh Thomson (Public Domain)"),
        "interior": ("Hugh Thomson Pride and Prejudice Darcy", "Ilustrasi Pride and Prejudice oleh Hugh Thomson (1894)"),
    },
}


def commons_get_image_url(query: str) -> str | None:
    search_url = (
        "https://commons.wikimedia.org/w/api.php?action=query&list=search&srnamespace=6&srlimit=5&format=json&srsearch="
        + urllib.parse.quote(query)
    )
    req = urllib.request.Request(search_url, headers=UA)
    with urllib.request.urlopen(req, timeout=15) as r:
        data = json.loads(r.read().decode("utf-8"))
    results = data.get("query", {}).get("search", [])
    for item in results:
        title = item["title"]
        if not title.lower().endswith((".jpg", ".jpeg", ".png")):
            continue
        info_url = (
            "https://commons.wikimedia.org/w/api.php?action=query&prop=imageinfo&iiprop=url&iiurlwidth=900&format=json&titles="
            + urllib.parse.quote(title)
        )
        req2 = urllib.request.Request(info_url, headers=UA)
        with urllib.request.urlopen(req2, timeout=15) as r2:
            d2 = json.loads(r2.read().decode("utf-8"))
        pages = d2.get("query", {}).get("pages", {})
        page = next(iter(pages.values()), {})
        ii = page.get("imageinfo", [])
        if ii:
            return ii[0].get("thumburl") or ii[0].get("url")
    return None


def download_and_optimize(url: str, dest: Path):
    req = urllib.request.Request(url, headers=UA)
    tmp = dest.with_suffix(".tmp")
    with urllib.request.urlopen(req, timeout=25) as r:
        tmp.write_bytes(r.read())
    with Image.open(tmp) as im:
        im = im.convert("RGB")
        im.thumbnail((800, 1000))
        im.save(dest, "JPEG", quality=78, optimize=True)
    tmp.unlink(missing_ok=True)


def process_book(book_id: str, spec: dict):
    out_dir = IMG_ROOT / book_id
    out_dir.mkdir(parents=True, exist_ok=True)
    result = {}
    for kind in ("cover", "interior"):
        query, caption = spec[kind]
        dest = out_dir / f"{kind}.jpg"
        if not dest.exists():
            url = commons_get_image_url(query)
            if url:
                download_and_optimize(url, dest)
        if dest.exists() and dest.stat().st_size > 1000:
            result[kind] = {"src": f"images/{book_id}/{kind}.jpg", "caption": caption}
    return book_id, result


def main():
    manifest = {}
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = [pool.submit(process_book, bid, spec) for bid, spec in BOOK_ART.items()]
        for fut in as_completed(futures):
            try:
                bid, res = fut.result()
                manifest[bid] = res
                print(f"[IMG] {bid}: cover={'cover' in res}, interior={'interior' in res}")
            except Exception as e:
                print(f"[IMG ERR] {e}")

    (Path(__file__).resolve().parent / "illustrations_manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print("Done! Total books with art:", len(manifest))


if __name__ == "__main__":
    main()
