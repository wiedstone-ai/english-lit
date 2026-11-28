"""
Pre-process public domain texts into compact per-chapter JSON for Litera Vocab.
Run: python scripts/prepare_books.py
"""
import json
import re
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from a1_a2_books import A1_A2_BOOKS
from a1_a2_v3_books import A1_A2_V3_BOOKS

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "public" / "data"
BOOKS_DIR = OUT_DIR / "books"
RAW_DIR = ROOT / "scripts" / "raw"

IRREGULAR_LEMMAS = {
    "ran": "run", "running": "run", "runs": "run",
    "was": "be", "were": "be", "been": "be", "being": "be", "is": "be", "are": "be", "am": "be",
    "had": "have", "has": "have", "having": "have",
    "did": "do", "does": "do", "doing": "do", "done": "do",
    "said": "say", "says": "say", "saying": "say",
    "went": "go", "gone": "go", "going": "go", "goes": "go",
    "came": "come", "comes": "come", "coming": "come",
    "saw": "see", "seen": "see", "sees": "see", "seeing": "see",
    "took": "take", "taken": "take", "takes": "take", "taking": "take",
    "got": "get", "gotten": "get", "gets": "get", "getting": "get",
    "made": "make", "makes": "make", "making": "make",
    "knew": "know", "known": "know", "knows": "know", "knowing": "know",
    "thought": "think", "thinks": "think", "thinking": "think",
    "found": "find", "finds": "find", "finding": "find",
    "gave": "give", "given": "give", "gives": "give", "giving": "give",
    "told": "tell", "tells": "tell", "telling": "tell",
    "felt": "feel", "feels": "feel", "feeling": "feel",
    "left": "leave", "leaves": "leave", "leaving": "leave",
    "kept": "keep", "keeps": "keep", "keeping": "keep",
    "began": "begin", "begun": "begin", "begins": "begin", "beginning": "begin",
    "fell": "fall", "fallen": "fall", "falls": "fall", "falling": "fall",
    "sat": "sit", "sits": "sit", "sitting": "sit",
    "stood": "stand", "stands": "stand", "standing": "stand",
    "heard": "hear", "hears": "hear", "hearing": "hear",
    "spoke": "speak", "spoken": "speak", "speaks": "speak", "speaking": "speak",
    "wrote": "write", "written": "write", "writes": "write", "writing": "write",
    "cried": "cry", "cries": "cry", "crying": "cry",
    "tried": "try", "tries": "try", "trying": "try",
    "hurried": "hurry", "hurries": "hurry", "hurrying": "hurry",
    "replied": "reply", "replies": "reply", "replying": "reply",
    "stopped": "stop", "stops": "stop", "stopping": "stop",
    "children": "child", "men": "man", "women": "woman", "mice": "mouse", "feet": "foot",
    "wolves": "wolf", "leaves": "leaf", "better": "good", "best": "good",
}

WORD_RE = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")


def lemmatize(word: str) -> str:
    w = word.lower()
    if w in IRREGULAR_LEMMAS:
        return IRREGULAR_LEMMAS[w]
    if len(w) > 4 and w.endswith(("ies", "ied")):
        return w[:-3] + "y"
    if len(w) > 5 and w.endswith("ing"):
        base = w[:-3]
        if len(base) >= 3 and base[-1] == base[-2]:
            return base[:-1]
        return base
    if len(w) > 4 and w.endswith("ed"):
        base = w[:-2]
        if len(base) >= 3 and base[-1] == base[-2]:
            return base[:-1]
        return base
    if len(w) > 3 and w.endswith("s") and not w.endswith(("ss", "us", "is")):
        return w[:-1]
    return w


def analyze_paragraphs(paragraphs: list[str]):
    ch_lemmas = set()
    ch_words = 0
    for p in paragraphs:
        for match in WORD_RE.findall(p):
            clean = match.split("'")[0].lower()
            ch_words += 1
            ch_lemmas.add(lemmatize(clean))
    return ch_words, ch_lemmas


def parse_standard_ebooks_xhtml(path: Path, book_id: str = "") -> tuple[str, list[str], dict | None]:
    tree = ET.parse(path)
    root = tree.getroot()
    title = ""
    paragraphs = []
    illustration = None
    for elem in root.iter():
        tag = elem.tag.split("}")[-1]
        if not title and tag in ("h1", "h2", "h3"):
            t = re.sub(r"\s+", " ", "".join(elem.itertext())).strip()
            if t:
                title = t
        if tag == "img" and illustration is None and book_id:
            src = elem.attrib.get("src", "")
            if src:
                fname = Path(src).name
                img_path = ROOT / "public" / "images" / book_id / fname
                if img_path.exists():
                    alt = re.sub(r"\s+", " ", elem.attrib.get("alt", "")).strip()
                    illustration = {
                        "src": f"images/{book_id}/{fname}",
                        "caption": alt or f"Ilustrasi dari {title or path.stem}",
                    }
        if tag in ("p", "blockquote"):
            if tag == "blockquote" and any(c.tag.split("}")[-1] == "p" for c in elem):
                continue
            text = re.sub(r"\s+", " ", "".join(elem.itertext())).strip()
            if text:
                paragraphs.append(text)
    if not title:
        title = path.stem.replace("-", " ").title()
    return title, paragraphs, illustration


def parse_split_sections(path: Path, split_tag: str, prefix: str = "") -> list[dict]:
    """Split a large XHTML file (e.g. Plato's Republic or Dante's Divine Comedy) by heading tag."""
    tree = ET.parse(path)
    root = tree.getroot()
    sections = []
    current_title = None
    current_paras: list[str] = []

    for elem in root.iter():
        tag = elem.tag.split("}")[-1]
        if tag == split_tag:
            heading = re.sub(r"\s+", " ", "".join(elem.itertext())).strip()
            if heading:
                if current_title and current_paras:
                    sections.append({"title": current_title, "paragraphs": current_paras})
                current_title = f"{prefix}{heading}" if prefix else heading
                current_paras = []
        elif current_title and tag in ("p", "blockquote"):
            if tag == "blockquote" and any(c.tag.split("}")[-1] == "p" for c in elem):
                continue
            text = re.sub(r"\s+", " ", "".join(elem.itertext())).strip()
            if text:
                current_paras.append(text)

    if current_title and current_paras:
        sections.append({"title": current_title, "paragraphs": current_paras})
    return sections


def parse_gutenberg_txt(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8", errors="ignore").replace("\r\n", "\n")
    start_m = re.search(r"\*\*\*\s*START OF (?:THE )?PROJECT GUTENBERG.*?\*\*\*", text, re.I)
    end_m = re.search(r"\*\*\*\s*END OF (?:THE )?PROJECT GUTENBERG", text, re.I)
    if start_m:
        text = text[start_m.end():]
    if end_m:
        text = text[:end_m.start()]

    heading_re = re.compile(r"^(?:CHAPTER|BOOK|PART|LECTURE|SECTION|PREFACE|INTRODUCTION)\s+[IVXLCDM\d]+[^\n]*$", re.M)
    matches = list(heading_re.finditer(text))
    chapters = []
    if len(matches) >= 3:
        for idx, m in enumerate(matches):
            start = m.end()
            end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
            body = text[start:end].strip()
            paras = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", body) if len(p.strip()) > 25]
            if len(paras) >= 2:
                chapters.append({
                    "id": f"ch-{len(chapters) + 1}",
                    "title": re.sub(r"\s+", " ", m.group(0)).strip(),
                    "paragraphs": paras,
                })
    if not chapters:
        paras = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", text) if len(p.strip()) > 30]
        chunk_size = 35
        for i in range(0, len(paras), chunk_size):
            chapters.append({
                "id": f"ch-{len(chapters) + 1}",
                "title": f"Section {len(chapters) + 1}",
                "paragraphs": paras[i:i + chunk_size],
            })
    return chapters[:60]


def load_raw_book_chapters(book_id: str) -> list[dict]:
    book_raw = RAW_DIR / book_id
    gt_file = book_raw / "gutenberg.txt"
    order_file = book_raw / "_order.json"
    if gt_file.exists() and not order_file.exists():
        return parse_gutenberg_txt(gt_file)
    if not order_file.exists():
        return []
    files = json.loads(order_file.read_text(encoding="utf-8"))
    chapters = []

    if book_id == "plato-republic":
        fpath = book_raw / "republic.xhtml"
        if fpath.exists():
            secs = parse_split_sections(fpath, "h4")
            for idx, sec in enumerate(secs, start=1):
                chapters.append({
                    "id": f"ch-{idx}",
                    "title": sec["title"],
                    "paragraphs": sec["paragraphs"],
                })
        return chapters

    if book_id == "dante-divine-comedy":
        idx_counter = 1
        for part_file, part_label in [("inferno.xhtml", "Inferno — "), ("purgatorio.xhtml", "Purgatorio — "), ("paradiso.xhtml", "Paradiso — ")]:
            fpath = book_raw / part_file
            if fpath.exists():
                secs = parse_split_sections(fpath, "h3", prefix=part_label)
                for sec in secs:
                    chapters.append({
                        "id": f"ch-{idx_counter}",
                        "title": sec["title"],
                        "paragraphs": sec["paragraphs"],
                    })
                    idx_counter += 1
        return chapters

    for idx, fname in enumerate(files, start=1):
        fpath = book_raw / fname
        if not fpath.exists():
            continue
        if fname.endswith(".xhtml"):
            title, paras, illust = parse_standard_ebooks_xhtml(fpath, book_id=book_id)
            if not paras:
                continue
            ch_obj = {
                "id": f"ch-{idx}",
                "title": title,
                "paragraphs": paras,
            }
            if illust:
                ch_obj["illustration"] = illust
            chapters.append(ch_obj)
        elif fname.endswith(".json"):
            data = json.loads(fpath.read_text(encoding="utf-8"))
            paras = data.get("paragraphs", [])
            if not paras:
                continue
            chapters.append({
                "id": f"ch-{idx}",
                "title": data.get("title", f"Section {idx}"),
                "paragraphs": paras,
            })
    return chapters


def load_frankenstein_chapters():
    illustrations = {
        "letter-1": {
            "src": "images/frankenstein/cover.jpg",
            "caption": "1831 Edition Frontispiece by Theodor von Holst (Public Domain)",
        },
        "chapter-5": {
            "src": "images/frankenstein/creature-1831.jpg",
            "caption": "1831 Edition Illustration: Creation of the Creature (Public Domain)",
        },
    }
    chapters = []
    for i in range(1, 5):
        p = RAW_DIR / "frankenstein" / f"letter-{i}.xhtml"
        if p.exists():
            ch_id = f"letter-{i}"
            _, paras, _ = parse_standard_ebooks_xhtml(p)
            chapters.append({
                "id": ch_id,
                "title": f"Letter {i}",
                "illustration": illustrations.get(ch_id),
                "paragraphs": paras,
            })
    for i in range(1, 25):
        p = RAW_DIR / "frankenstein" / f"chapter-{i}.xhtml"
        if p.exists():
            ch_id = f"chapter-{i}"
            _, paras, _ = parse_standard_ebooks_xhtml(p)
            chapters.append({
                "id": ch_id,
                "title": f"Chapter {i}",
                "illustration": illustrations.get(ch_id),
                "paragraphs": paras,
            })
    return chapters


def load_telltale_heart():
    specs = [
        ("story-1", "the-telltale-heart.xhtml", "The Tell-Tale Heart", "images/telltale-heart/redon-1883.jpg", "Illustration by Odilon Redon, 1883 — 'The Tell-Tale Heart' (Public Domain)"),
        ("story-2", "the-black-cat.xhtml", "The Black Cat", "images/telltale-heart/black-cat.jpg", "Illustration for The Black Cat by Aubrey Beardsley (Public Domain)"),
        ("story-3", "the-cask-of-amontillado.xhtml", "The Cask of Amontillado", "images/telltale-heart/amontillado.jpg", "Illustration for The Cask of Amontillado by Harry Clarke (Public Domain)"),
        ("story-4", "the-fall-of-the-house-of-usher.xhtml", "The Fall of the House of Usher", "images/telltale-heart/usher.jpg", "Illustration for The Fall of the House of Usher by Harry Clarke (Public Domain)"),
        ("story-5", "the-masque-of-the-red-death.xhtml", "The Masque of the Red Death", "images/telltale-heart/masque.jpg", "Illustration for The Masque of the Red Death by Harry Clarke (Public Domain)"),
        ("story-6", "the-pit-and-the-pendulum.xhtml", "The Pit and the Pendulum", "images/telltale-heart/pit.jpg", "Illustration for The Pit and the Pendulum by Harry Clarke (Public Domain)"),
        ("story-7", "the-murders-in-the-rue-morgue.xhtml", "The Murders in the Rue Morgue", "images/telltale-heart/morgue.jpg", "Illustration for The Murders in the Rue Morgue by Harry Clarke (Public Domain)"),
        ("story-8", "the-purloined-letter.xhtml", "The Purloined Letter", None, None),
        ("story-9", "the-gold-bug.xhtml", "The Gold-Bug", "images/telltale-heart/gold-bug.jpg", "Illustration for The Gold-Bug by Harry Clarke (Public Domain)"),
        ("story-10", "the-oval-portrait.xhtml", "The Oval Portrait", None, None),
        ("story-11", "ligeia.xhtml", "Ligeia", "images/telltale-heart/ligeia.jpg", "Illustration for Ligeia by Harry Clarke (Public Domain)"),
        ("story-12", "a-descent-into-the-maelstrom.xhtml", "A Descent into the Maelström", "images/telltale-heart/maelstrom.jpg", "Illustration for A Descent into the Maelström by Harry Clarke (Public Domain)"),
        ("story-13", "ms-found-in-a-bottle.xhtml", "MS. Found in a Bottle", "images/telltale-heart/ms-bottle.jpg", "Illustration for MS. Found in a Bottle by Harry Clarke (Public Domain)"),
        ("story-14", "the-mystery-of-marie-roget.xhtml", "The Mystery of Marie Rogêt", "images/telltale-heart/marie-roget.jpg", "Classic Illustration for The Mystery of Marie Rogêt (Public Domain)"),
    ]
    chapters = []
    for ch_id, fname, title, img_src, img_cap in specs:
        p = RAW_DIR / "poe" / fname
        if not p.exists():
            continue
        _, paras, _ = parse_standard_ebooks_xhtml(p)
        ch = {
            "id": ch_id,
            "title": title,
            "paragraphs": paras,
        }
        if img_src and (ROOT / "public" / img_src).exists():
            ch["illustration"] = {"src": img_src, "caption": img_cap}
        chapters.append(ch)
    return chapters


def simplify_graded_text(text: str, level: str) -> str:
    """Modernize archaic phrasing and break overly long Victorian semicolon chains."""
    replacements = [
        (r"\bwhilst\b", "while"),
        (r"\bWhilst\b", "While"),
        (r"\bthou\b", "you"),
        (r"\bThou\b", "You"),
        (r"\bthee\b", "you"),
        (r"\bthy\b", "your"),
        (r"\bthine\b", "yours"),
        (r"\bhath\b", "has"),
        (r"\bdoth\b", "does"),
        (r"\bwilt\b", "will"),
        (r"\bcanst\b", "can"),
        (r"\bshalt\b", "shall"),
        (r"\bere\b", "before"),
        (r"\bperchance\b", "perhaps"),
        (r"\bwherefore\b", "why"),
        (r"\bheretofore\b", "until now"),
        (r"\bcountenance\b", "face"),
        (r"\bdiscourse\b", "conversation"),
        (r"\bscanty\b", "small"),
        (r"\baustere\b", "strict"),
        (r"\breprove\b", "scold"),
        (r"\bsombre\b", "gloomy"),
        (r"\broused\b", "woke"),
        (r"\bhaste\b", "hurry"),
        (r"\bto-day\b", "today"),
        (r"\bto-morrow\b", "tomorrow"),
        (r"\bto-night\b", "tonight"),
    ]
    out = text
    for pat, rep in replacements:
        out = re.sub(pat, rep, out)

    if level == "B1":
        b1_extra = [
            (r"\bendeavour\b", "try"),
            (r"\bendeavoured\b", "tried"),
            (r"\bperceive\b", "notice"),
            (r"\bperceived\b", "noticed"),
            (r"\binquire\b", "ask"),
            (r"\binquired\b", "asked"),
            (r"\breplied\b", "answered"),
            (r"\bexceedingly\b", "very"),
            (r"\bpresently\b", "soon"),
            (r"\bcommenced\b", "began"),
            (r"\bcommence\b", "begin"),
        ]
        for pat, rep in b1_extra:
            out = re.sub(pat, rep, out)

    # Split semicolon-joined clauses into clearer sentences
    def _cap_after_semi(m):
        return ". " + m.group(1).upper()

    out = re.sub(r";\s+([a-z])", _cap_after_semi, out)
    out = re.sub(r";\s+", ". ", out)
    return out


def load_graded_full_book(book_id: str, level: str) -> list[dict]:
    chapters = load_raw_book_chapters(book_id)
    for ch in chapters:
        ch["paragraphs"] = [simplify_graded_text(p, level) for p in ch["paragraphs"]]
    return chapters


BOOKS_DATA = [
    *A1_A2_BOOKS,
    *A1_A2_V3_BOOKS,
    # --- Complete Graded B1 Books (No Excerpts) ---
    {
        "id": "alice-wonderland",
        "title": "Alice's Adventures in Wonderland (Complete 12 Chapters)",
        "author": "Lewis Carroll",
        "cefr": "B1",
        "toeflIbt": "42 - 71",
        "toeflItp": "460 - 542",
        "estimatedPages": 110,
        "estimatedTime": "5 - 7 hours",
        "coverColor": "sky",
        "isUnabridged": False,
        "description": "All 12 chapters complete, adapted into clear B1 sentences with modernized phrasing and lively dialogue.",
        "chapters": load_graded_full_book("b1-alice", "B1"),
    },
    {
        "id": "christmas-carol",
        "title": "A Christmas Carol (Complete 5 Staves)",
        "author": "Charles Dickens",
        "cefr": "B1",
        "toeflIbt": "42 - 71",
        "toeflItp": "460 - 542",
        "estimatedPages": 100,
        "estimatedTime": "5 - 7 hours",
        "coverColor": "sky",
        "isUnabridged": False,
        "description": "All 5 staves complete, simplified from Victorian prose into smooth, accessible B1 English.",
        "chapters": load_graded_full_book("b1-christmas-carol", "B1"),
    },
    {
        "id": "wizard-of-oz",
        "title": "The Wonderful Wizard of Oz (Complete 24 Chapters)",
        "author": "L. Frank Baum",
        "cefr": "B1",
        "toeflIbt": "42 - 71",
        "toeflItp": "460 - 542",
        "estimatedPages": 150,
        "estimatedTime": "7 - 9 hours",
        "coverColor": "sky",
        "isUnabridged": False,
        "description": "All 24 chapters complete, featuring clear B1 adventure vocabulary and readable sentence structure.",
        "chapters": load_graded_full_book("b1-wizard-of-oz", "B1"),
    },
    # --- Complete Graded B2 Books (No Excerpts) ---
    {
        "id": "jekyll-hyde",
        "title": "Dr. Jekyll and Mr. Hyde (Complete 10 Chapters)",
        "author": "Robert Louis Stevenson",
        "cefr": "B2",
        "toeflIbt": "72 - 94",
        "toeflItp": "543 - 626",
        "estimatedPages": 90,
        "estimatedTime": "5 - 6 hours",
        "coverColor": "amber",
        "isUnabridged": False,
        "description": "All 10 chapters complete, preserving the psychological mystery in clear B2 analytical prose.",
        "chapters": load_graded_full_book("b2-jekyll-hyde", "B2"),
    },
    {
        "id": "call-of-the-wild",
        "title": "The Call of the Wild (Complete 7 Chapters)",
        "author": "Jack London",
        "cefr": "B2",
        "toeflIbt": "72 - 94",
        "toeflItp": "543 - 626",
        "estimatedPages": 115,
        "estimatedTime": "6 - 8 hours",
        "coverColor": "amber",
        "isUnabridged": False,
        "description": "All 7 chapters complete, adapted for B2 learners with vivid action and nature vocabulary.",
        "chapters": load_graded_full_book("b2-call-of-the-wild", "B2"),
    },
    {
        "id": "o-henry-stories",
        "title": "The Gift of the Magi & Other Stories (10 Complete Stories)",
        "author": "O. Henry",
        "cefr": "B2",
        "toeflIbt": "72 - 94",
        "toeflItp": "543 - 626",
        "estimatedPages": 85,
        "estimatedTime": "4 - 5 hours",
        "coverColor": "amber",
        "isUnabridged": False,
        "description": "Ten complete O. Henry short stories with classic twist endings, adapted into clean B2 English.",
        "chapters": load_graded_full_book("b2-o-henry", "B2"),
    },

    # --- Unabridged Classics & Liberal Arts Canon ---
    {
        "id": "telltale-heart",
        "title": "The Tell-Tale Heart and Other Stories",
        "author": "Edgar Allan Poe",
        "cefr": "B2",
        "toeflIbt": "72 - 94",
        "toeflItp": "543 - 626",
        "estimatedPages": 180,
        "estimatedTime": "9 - 12 hours",
        "coverColor": "amber",
        "coverImage": "images/telltale-heart/cover.jpg",
        "isUnabridged": True,
        "unabridgedType": "fiction",
        "category": "Fiction & Psychological Horror",
        "canonSource": "American Literary Canon",
        "description": "Unabridged collection of 14 classic tales by Edgar Allan Poe, including The Tell-Tale Heart, The Black Cat, MS. Found in a Bottle, The Mystery of Marie Rogêt, and The Fall of the House of Usher.",
        "chapters": load_telltale_heart(),
    },
    {
        "id": "frankenstein",
        "title": "Frankenstein; or, The Modern Prometheus",
        "author": "Mary Shelley",
        "cefr": "C1",
        "toeflIbt": "95 - 120",
        "toeflItp": "627 - 677",
        "estimatedPages": 240,
        "estimatedTime": "13 - 17 hours",
        "coverColor": "rose",
        "coverImage": "images/frankenstein/cover.jpg",
        "isUnabridged": True,
        "unabridgedType": "fiction",
        "category": "Fiction & Gothic Novel",
        "canonSource": "English Literary Canon",
        "description": "Complete unabridged edition (4 Letters + 24 Chapters), rich in deep emotional vocabulary, moral philosophy, and early scientific prose.",
        "chapters": load_frankenstein_chapters(),
    },
]

# Append all 26 Liberal Arts Canon works fetched into scripts/raw/
CANON_SPECS = [
    ("plato-apology", "Apology, Crito & Phaedo", "Plato", "B2 - C1", "80 - 105", "550 - 635", 95, "5 - 7 hours", "indigo", "Philosophy & Ethics", "Great Books; Harvard Classics; Lubbock's 100", "Socratic dialogues on justice, truth, and the method of critical inquiry."),
    ("plato-republic", "The Republic", "Plato", "C1", "95 - 120", "627 - 677", 320, "18 - 25 hours", "indigo", "Philosophy & Ethics", "Great Books; Lubbock's 100", "Foundational work on justice, the ideal state, the Allegory of the Cave, and political philosophy."),
    ("aristotle-ethics", "Nicomachean Ethics", "Aristotle", "C1 - C2", "105 - 120", "645 - 677", 260, "16 - 22 hours", "indigo", "Philosophy & Ethics", "Great Books; Lubbock's 100", "Classical treatise on virtue ethics, eudaimonia, and analytical moral terminology."),
    ("marcus-aurelius-meditations", "Meditations", "Marcus Aurelius", "B2 - C1", "80 - 105", "550 - 635", 130, "7 - 10 hours", "slate", "Philosophy & Ethics", "Great Books; Harvard Classics; Lubbock's 100", "Concise Stoic reflections on composure, duty, and moral character."),
    ("epictetus-discourses", "Discourses", "Epictetus", "B2 - C1", "80 - 105", "550 - 635", 180, "10 - 14 hours", "slate", "Philosophy & Ethics", "Great Books; Harvard Classics; Lubbock's 100", "Practical Stoic philosophy on self-mastery and everyday reasoning."),
    ("augustine-confessions", "Confessions", "Augustine of Hippo", "C1", "95 - 120", "627 - 677", 300, "17 - 23 hours", "slate", "Philosophy & Ethics", "Great Books; Harvard Classics", "The first Western philosophical autobiography, rich in introspective and theological vocabulary."),
    ("descartes-method", "Discourse on Method & Meditations", "René Descartes", "C1", "95 - 120", "627 - 677", 130, "8 - 11 hours", "indigo", "Philosophy & Ethics", "Great Books; Harvard Classics; Lubbock's 100", "Foundations of modern rationalism and deductive philosophical argument."),
    ("hume-enquiry", "An Enquiry Concerning Human Understanding", "David Hume", "C1 - C2", "105 - 120", "645 - 677", 150, "9 - 13 hours", "indigo", "Philosophy & Ethics", "Great Books; Harvard Classics; Lubbock's 100", "British empiricism written in precise, elegant 18th-century prose."),
    ("bacon-essays", "Essays (Civil and Moral)", "Francis Bacon", "C1", "95 - 120", "627 - 677", 140, "8 - 11 hours", "amber", "Essays & Thought", "Great Books; Harvard Classics; Lubbock's 100", "Dense aphorisms on wisdom, knowledge, governance, and human nature."),
    ("montaigne-essays", "Essays (Book I)", "Michel de Montaigne", "C1", "95 - 120", "627 - 677", 220, "13 - 17 hours", "amber", "Essays & Thought", "Great Books; Harvard Classics; Lubbock's 100", "Pioneer of the modern essay in a reflective, skeptical, and humanist style."),
    ("emerson-essays", "Essays & Self-Reliance", "Ralph Waldo Emerson", "C1", "95 - 120", "627 - 677", 160, "9 - 12 hours", "amber", "Essays & Thought", "Harvard Classics", "American intellectual self-reliance expressed with vivid rhetorical force."),
    ("mill-on-liberty", "On Liberty", "John Stuart Mill", "C1", "95 - 120", "627 - 677", 130, "8 - 11 hours", "amber", "Essays & Thought", "Great Books; Harvard Classics", "Classic defense of freedom of thought and expression; highly relevant for academic essays."),
    ("machiavelli-prince", "The Prince", "Niccolò Machiavelli", "B2 - C1", "85 - 105", "580 - 635", 100, "5 - 7 hours", "rose", "Politics & Economics", "Great Books; Harvard Classics", "Crisp, direct treatise on political realism and statecraft vocabulary."),
    ("locke-government", "Two Treatises of Government", "John Locke", "C1", "95 - 120", "627 - 677", 140, "8 - 11 hours", "slate", "Politics & Economics", "Great Books", "Foundational ideas on natural rights, social contract, and constitutional government."),
    ("smith-wealth-of-nations", "The Wealth of Nations", "Adam Smith", "C1 - C2", "105 - 120", "645 - 677", 450, "25 - 35 hours", "slate", "Politics & Economics", "Great Books; Harvard Classics; Lubbock's 100", "Founding text of modern economics, division of labor, and market mechanisms."),
    ("federalist-papers", "The Federalist Papers", "Hamilton, Madison & Jay", "C1 - C2", "105 - 120", "645 - 677", 420, "24 - 32 hours", "slate", "Politics & Economics", "Great Books; Harvard Classics", "High-level essays on constitutional law, federalism, and political argumentation."),
    ("darwin-beagle", "The Voyage of the Beagle", "Charles Darwin", "B2 - C1", "85 - 105", "580 - 635", 420, "22 - 28 hours", "emerald", "Science & Nature", "Harvard Classics; Lubbock's 100", "Narrative scientific travelogue—an accessible prelude to Origin of Species."),
    ("darwin-origin", "On the Origin of Species", "Charles Darwin", "C1", "95 - 120", "627 - 677", 400, "22 - 30 hours", "emerald", "Science & Nature", "Great Books; Harvard Classics; Lubbock's 100", "Landmark 19th-century scientific argument rich in biological and evidential vocabulary."),
    ("galileo-two-new-sciences", "Dialogues Concerning Two New Sciences", "Galileo Galilei", "C1", "95 - 120", "627 - 677", 180, "11 - 15 hours", "emerald", "Science & Nature", "Great Books", "Foundations of modern experimental physics and mechanics in dialogue form."),
    ("homer-odyssey", "The Odyssey", "Homer", "B2 - C1", "80 - 105", "550 - 635", 300, "16 - 22 hours", "sky", "Fiction & Epic", "Great Books; Harvard Classics; Lubbock's 100", "Classical epic of Odysseus's perilous journey home to Ithaca."),
    ("homer-iliad", "The Iliad", "Homer", "C1", "95 - 120", "627 - 677", 380, "20 - 28 hours", "sky", "Fiction & Epic", "Great Books; Lubbock's 100", "Epic of the Trojan War exploring honor, wrath, and human tragedy."),
    ("dante-divine-comedy", "The Divine Comedy", "Dante Alighieri", "C1 - C2", "105 - 120", "645 - 677", 360, "20 - 28 hours", "rose", "Fiction & Epic", "Great Books; Harvard Classics; Lubbock's 100", "Medieval poetic masterpiece across Inferno, Purgatorio, and Paradiso."),
    ("shakespeare-hamlet", "Hamlet", "William Shakespeare", "C1 - C2", "105 - 120", "645 - 677", 120, "7 - 10 hours", "rose", "Fiction & Drama", "Great Books; Harvard Classics; Lubbock's 100", "Pinnacle of English tragedy, rich in metaphor, idiom, and psychological depth."),
    ("shakespeare-macbeth", "Macbeth", "William Shakespeare", "C1 - C2", "105 - 120", "645 - 677", 95, "5 - 8 hours", "rose", "Fiction & Drama", "Great Books; Harvard Classics; Lubbock's 100", "Intense tragedy of ambition and guilt in Shakespeare's most compact play."),
    ("swift-gulliver", "Gulliver's Travels", "Jonathan Swift", "B2 - C1", "85 - 105", "580 - 635", 260, "14 - 19 hours", "amber", "Fiction & Novel", "Great Books; Lubbock's 100", "Sharp social and political satire told through imaginative travel narrative."),
    ("austen-pride-prejudice", "Pride and Prejudice", "Jane Austen", "C1", "95 - 120", "627 - 677", 340, "18 - 24 hours", "rose", "Fiction & Novel", "Lubbock's 100", "Subtle irony, complex syntax, and 19th-century social manners vocabulary."),
]

ILLUST_MANIFEST_PATH = ROOT / "scripts" / "illustrations_manifest.json"
ILLUST_MANIFEST = (
    json.loads(ILLUST_MANIFEST_PATH.read_text(encoding="utf-8"))
    if ILLUST_MANIFEST_PATH.exists()
    else {}
)
V3_ILLUST_PATH = ROOT / "scripts" / "v3_illustrations_manifest.json"
V3_ILLUST = (
    json.loads(V3_ILLUST_PATH.read_text(encoding="utf-8"))
    if V3_ILLUST_PATH.exists()
    else {}
)

for bid, title, author, cefr, ibt, itp, pages, est_time, color, cat, canon, desc in CANON_SPECS:
    chapters = load_raw_book_chapters(bid)
    if chapters:
        art = ILLUST_MANIFEST.get(bid, {})
        if art.get("cover") and len(chapters) >= 1 and not chapters[0].get("illustration"):
            chapters[0]["illustration"] = art["cover"]
        if art.get("interior"):
            target_idx = 1 if len(chapters) > 1 else 0
            if not chapters[target_idx].get("illustration"):
                chapters[target_idx]["illustration"] = art["interior"]

        FICTION_CATS = ("Fiction & Epic", "Fiction & Drama", "Fiction & Novel")
        BOOKS_DATA.append({
            "id": bid,
            "title": title,
            "author": author,
            "cefr": cefr,
            "toeflIbt": ibt,
            "toeflItp": itp,
            "estimatedPages": pages,
            "estimatedTime": est_time,
            "coverColor": color,
            "coverImage": art["cover"]["src"] if art.get("cover") else None,
            "isUnabridged": True,
            "unabridgedType": "fiction" if cat in FICTION_CATS else "nonfiction",
            "category": cat,
            "canonSource": canon,
            "description": desc,
            "chapters": chapters,
        })

# --- V3 Expansion: 20 B1/B2 Graded Books + 40 Unabridged Fiction & Non-Fiction ---
V3_GRADED_SPECS = [
    ("b1-jungle-book", "The Jungle Book (Mowgli Stories)", "Rudyard Kipling", "B1", "42 - 71", "460 - 542", 140, "6 - 7 hours", "sky", "Classic Mowgli stories in clear B1 English with reported speech and adventure vocabulary."),
    ("b1-treasure-island", "Treasure Island (Complete)", "Robert Louis Stevenson", "B1", "42 - 71", "460 - 542", 190, "8 - 10 hours", "sky", "Complete seafaring adventure novel with lively dialogue and phrasal verbs."),
    ("b1-secret-garden", "The Secret Garden (Complete)", "Frances Hodgson Burnett", "B1", "42 - 71", "460 - 542", 210, "9 - 11 hours", "sky", "Beloved B1 classic about friendship, nature, and personal renewal."),
    ("b1-black-beauty", "Black Beauty (Complete)", "Anna Sewell", "B1", "42 - 71", "460 - 542", 175, "8 - 9 hours", "sky", "First-person narrative classic teaching empathy, Passive Voice, and past habits."),
    ("b1-wind-willows", "The Wind in the Willows (Complete)", "Kenneth Grahame", "B1", "42 - 71", "460 - 542", 180, "8 - 9 hours", "sky", "Charming riverside animal adventures with humorous dialogue and descriptive B1 prose."),
    ("b1-heidi", "Heidi (Complete)", "Johanna Spyri", "B1", "42 - 71", "460 - 542", 200, "9 - 10 hours", "sky", "Heartwarming Swiss Alps story in clear B1 English."),
    ("b1-anne-green-gables", "Anne of Green Gables (Complete)", "L. M. Montgomery", "B1", "42 - 71", "460 - 542", 240, "10 - 12 hours", "sky", "Expressive B1 classic with rich dialogue, relative clauses, and vivid imagination."),
    ("b1-pinocchio", "The Adventures of Pinocchio (Complete)", "Carlo Collodi", "B1", "42 - 71", "460 - 542", 150, "6 - 7 hours", "sky", "Classic moral adventure with cause-and-effect dialogue and modals."),
    ("b1-peter-pan", "Peter Pan (Peter and Wendy)", "J. M. Barrie", "B1", "42 - 71", "460 - 542", 160, "7 - 8 hours", "sky", "Imaginative Neverland classic featuring Second Conditionals and lively banter."),
    ("b1-tom-sawyer", "The Adventures of Tom Sawyer (Complete)", "Mark Twain", "B1", "42 - 71", "460 - 542", 210, "9 - 11 hours", "sky", "American youth classic with colloquial dialogue and narrative humor."),
    ("b2-sherlock-holmes", "The Adventures of Sherlock Holmes (12 Stories)", "Arthur Conan Doyle", "B2", "72 - 94", "543 - 626", 260, "12 - 14 hours", "amber", "Twelve classic detective stories rich in modals of deduction and layered dialogue."),
    ("b2-hound-baskervilles", "The Hound of the Baskervilles (Complete)", "Arthur Conan Doyle", "B2", "72 - 94", "543 - 626", 180, "8 - 9 hours", "amber", "Atmospheric Sherlock Holmes mystery with complex sentences and forensic vocabulary."),
    ("b2-time-machine", "The Time Machine (Complete)", "H. G. Wells", "B2", "72 - 94", "543 - 626", 100, "4.5 - 5.5 hours", "amber", "Foundational sci-fi novella with speculative prose and participial clauses."),
    ("b2-war-worlds", "The War of the Worlds (Complete)", "H. G. Wells", "B2", "72 - 94", "543 - 626", 175, "8 - 9 hours", "amber", "Dramatic journalistic narrative of Martian invasion in rich B2 English."),
    ("b2-around-world-80", "Around the World in 80 Days (Complete)", "Jules Verne", "B2", "72 - 94", "543 - 626", 195, "9 - 10 hours", "amber", "Fast-paced global race featuring chronological complexity and Third Conditionals."),
    ("b2-20k-leagues", "Twenty Thousand Leagues Under the Seas (Complete)", "Jules Verne", "B2", "72 - 94", "543 - 626", 280, "13 - 15 hours", "amber", "Classic undersea expedition rich in marine science and descriptive prose."),
    ("b2-dorian-gray", "The Picture of Dorian Gray (Complete)", "Oscar Wilde", "B2", "72 - 94", "543 - 626", 200, "9 - 11 jam", "amber", "Philosophical London novel famous for witty aphorisms and free indirect speech."),
    ("b2-little-women", "Little Women (Complete)", "Louisa May Alcott", "B2", "72 - 94", "543 - 626", 320, "15 - 17 hours", "amber", "Multi-character family classic with varied narrative tenses and 19th-century idioms."),
    ("b2-dracula", "Dracula (Complete Epistolary Novel)", "Bram Stoker", "B2", "72 - 94", "543 - 626", 340, "16 - 18 hours", "amber", "Epistolary Gothic masterpiece combining diaries, letters, and suspense."),
    ("b2-great-gatsby", "The Great Gatsby (Complete)", "F. Scott Fitzgerald", "B2", "72 - 94", "543 - 626", 165, "7 - 8.5 hours", "amber", "Jazz Age classic rich in metaphor, irony, and retrospective Past Perfect."),
]

for bid, title, author, cefr, ibt, itp, pages, est_time, color, desc in V3_GRADED_SPECS:
    chapters = load_raw_book_chapters(bid)
    if chapters:
        art = V3_ILLUST.get(bid, {})
        plates = art.get("plates") or []
        for idx, ch in enumerate(chapters):
            if not ch.get("illustration") and plates:
                p = plates[idx % len(plates)]
                ch["illustration"] = {"src": p["src"], "caption": f"{p['caption']} ({ch['title']})"}
        BOOKS_DATA.append({
            "id": bid,
            "title": title,
            "author": author,
            "cefr": cefr,
            "toeflIbt": ibt,
            "toeflItp": itp,
            "estimatedPages": pages,
            "estimatedTime": est_time,
            "coverColor": color,
            "coverImage": art["cover"]["src"] if art.get("cover") else None,
            "isUnabridged": False,
            "description": desc,
            "chapters": chapters,
        })

V3_CANON_SPECS = [
    # Unabridged Fiction (20)
    ("jane-eyre", "Jane Eyre", "Charlotte Brontë", "C1", "95 - 110", "627 - 660", 450, "22 - 25 hours", "rose", "Fiction & Novel", "English Literary Canon", "Passionate first-person Bildungsroman on moral integrity and independence."),
    ("wuthering-heights", "Wuthering Heights", "Emily Brontë", "C1", "95 - 115", "627 - 665", 330, "16 - 19 hours", "rose", "Fiction & Novel", "English Literary Canon", "Layered Gothic masterpiece set on the Yorkshire moors."),
    ("great-expectations", "Great Expectations", "Charles Dickens", "C1", "95 - 110", "627 - 660", 440, "21 - 24 hours", "amber", "Fiction & Novel", "English Literary Canon", "Iconic Victorian tale of ambition, social class, and redemption."),
    ("tale-of-two-cities", "A Tale of Two Cities", "Charles Dickens", "C1", "95 - 110", "627 - 660", 360, "17 - 20 hours", "rose", "Fiction & Novel", "English Literary Canon", "Historical drama of London and Paris during the French Revolution."),
    ("moby-dick", "Moby-Dick; or, The Whale", "Herman Melville", "C1 - C2", "105 - 120", "645 - 677", 540, "28 - 34 hours", "sky", "Fiction & Epic", "Great Books; American Canon", "Monumental maritime epic of obsession, nature, and philosophical allegory."),
    ("crime-and-punishment", "Crime and Punishment", "Fyodor Dostoevsky", "C1", "95 - 112", "627 - 660", 520, "26 - 30 hours", "rose", "Fiction & Novel", "World Literary Canon", "Deep psychological exploration of guilt, morality, and redemption."),
    ("brothers-karamazov", "The Brothers Karamazov", "Fyodor Dostoevsky", "C1 - C2", "105 - 120", "645 - 677", 720, "36 - 44 hours", "rose", "Fiction & Novel", "Great Books; World Canon", "Philosophical novel on faith, doubt, free will, and family drama."),
    ("anna-karenina", "Anna Karenina", "Leo Tolstoy", "C1", "95 - 112", "627 - 660", 750, "38 - 45 hours", "rose", "Fiction & Novel", "World Literary Canon", "Masterpiece of Russian realism exploring love, society, and conscience."),
    ("don-quixote", "Don Quixote", "Miguel de Cervantes", "C1", "95 - 112", "627 - 660", 780, "38 - 46 hours", "amber", "Fiction & Novel", "Great Books; Lubbock's 100", "Foundational European novel contrasting chivalric idealism with reality."),
    ("count-of-monte-cristo", "The Count of Monte Cristo", "Alexandre Dumas", "B2 - C1", "85 - 105", "580 - 635", 850, "40 - 48 hours", "amber", "Fiction & Novel", "French Literary Canon", "Sweeping tale of betrayal, patience, justice, and forgiveness."),
    ("les-miserables", "Les Misérables", "Victor Hugo", "C1", "95 - 115", "627 - 665", 950, "45 - 55 hours", "rose", "Fiction & Novel", "World Literary Canon", "Epic of social justice, law, and mercy in 19th-century France."),
    ("scarlet-letter", "The Scarlet Letter", "Nathaniel Hawthorne", "C1", "95 - 110", "627 - 660", 230, "11 - 13 hours", "rose", "Fiction & Novel", "American Literary Canon", "Symbolic drama of sin, conscience, and Puritan society."),
    ("emma", "Emma", "Jane Austen", "C1", "95 - 110", "627 - 660", 390, "18 - 22 hours", "rose", "Fiction & Novel", "English Literary Canon", "Masterwork of free indirect discourse, social comedy, and self-knowledge."),
    ("robinson-crusoe", "Robinson Crusoe", "Daniel Defoe", "B2 - C1", "85 - 100", "580 - 627", 280, "13 - 15 hours", "emerald", "Fiction & Novel", "Lubbock's 100", "Classic survival narrative of resourcefulness and reflection."),
    ("heart-of-darkness", "Heart of Darkness", "Joseph Conrad", "C1 - C2", "105 - 118", "645 - 672", 110, "6 - 7.5 hours", "slate", "Fiction & Novel", "Modernist Canon", "Layered modernist novella probing colonialism and human darkness."),
    ("paradise-lost", "Paradise Lost", "John Milton", "C2", "110 - 120", "655 - 677", 310, "18 - 22 hours", "indigo", "Fiction & Epic", "Great Books; Harvard Classics", "Grand English blank-verse epic of the Fall of Man."),
    ("shakespeare-king-lear", "King Lear", "William Shakespeare", "C1 - C2", "105 - 120", "645 - 677", 130, "7 - 9 hours", "rose", "Fiction & Drama", "Great Books; Harvard Classics", "Monumental tragedy of power, filial loyalty, and suffering."),
    ("shakespeare-othello", "Othello", "William Shakespeare", "C1 - C2", "105 - 120", "645 - 677", 120, "7 - 8.5 hours", "rose", "Fiction & Drama", "Great Books; Harvard Classics", "Intense tragedy of jealousy, rhetoric, and honor."),
    ("shakespeare-tempest", "The Tempest", "William Shakespeare", "C1 - C2", "105 - 118", "645 - 672", 100, "5.5 - 7 hours", "sky", "Fiction & Drama", "Great Books; Harvard Classics", "Shakespeare's late romance on forgiveness, art, and reconciliation."),
    ("chekhov-stories", "Selected Short Stories of Anton Chekhov", "Anton Chekhov", "B2 - C1", "85 - 105", "580 - 635", 260, "12 - 14 hours", "slate", "Fiction & Novel", "World Literary Canon", "Masterpieces of psychological realism and subtle subtext."),
    # Unabridged Non-Fiction (20)
    ("aristotle-politics", "Politics", "Aristotle", "C1", "95 - 112", "627 - 660", 310, "16 - 20 hours", "indigo", "Politics & Economics", "Great Books", "Classical treatise on citizenship, constitutional forms, and the polis."),
    ("plato-symposium", "Symposium", "Plato", "B2 - C1", "85 - 105", "580 - 635", 90, "5 - 6 hours", "indigo", "Philosophy & Ethics", "Great Books", "Celebrated dialogue on love, beauty, and philosophical ascent."),
    ("seneca-letters", "Letters from a Stoic", "Seneca", "B2 - C1", "85 - 105", "580 - 635", 280, "14 - 17 hours", "slate", "Philosophy & Ethics", "Harvard Classics; Loeb", "Practical Stoic letters on time, friendship, and tranquility."),
    ("hobbes-leviathan", "Leviathan", "Thomas Hobbes", "C1 - C2", "105 - 118", "645 - 672", 480, "25 - 32 hours", "slate", "Politics & Economics", "Great Books", "Foundational work on the state of nature, sovereignty, and social contract."),
    ("rousseau-social-contract", "The Social Contract", "Jean-Jacques Rousseau", "C1", "95 - 112", "627 - 660", 160, "8 - 10 hours", "indigo", "Politics & Economics", "Great Books", "Classic treatise on the general will, civic freedom, and political legitimacy."),
    ("kant-metaphysics-morals", "Fundamental Principles of the Metaphysic of Morals", "Immanuel Kant", "C1 - C2", "105 - 120", "645 - 677", 110, "6.5 - 8.5 hours", "indigo", "Philosophy & Ethics", "Great Books; Harvard Classics", "Kant's landmark foundation of duty-based ethics and the categorical imperative."),
    ("nietzsche-beyond-good-evil", "Beyond Good and Evil", "Friedrich Nietzsche", "C1 - C2", "105 - 120", "645 - 677", 210, "11 - 14 hours", "rose", "Philosophy & Ethics", "Modern Philosophical Canon", "Aphoristic critique of traditional morality and dogmatism."),
    ("laozi-tao-te-ching", "Tao Te Ching", "Laozi", "B2 - C1", "85 - 105", "580 - 635", 70, "4 - 5 hours", "emerald", "Philosophy & Ethics", "Sacred Books of the East", "Poetic Eastern classic on harmony with the Tao, wu wei, and humility."),
    ("confucius-analects", "The Analects", "Confucius", "B2 - C1", "85 - 105", "580 - 635", 130, "7 - 9 hours", "amber", "Philosophy & Ethics", "Harvard Classics; Lubbock's 100", "Foundational sayings on moral cultivation, filial piety, and wise governance."),
    ("sun-tzu-art-of-war", "The Art of War", "Sun Tzu", "B2", "75 - 95", "550 - 626", 75, "3.5 - 4.5 hours", "rose", "Politics & Economics", "World Classic", "Timeless treatise on strategy, foresight, and leadership."),
    ("tocqueville-democracy", "Democracy in America", "Alexis de Tocqueville", "C1", "95 - 112", "627 - 660", 580, "30 - 36 hours", "slate", "Politics & Economics", "Great Books", "Classic sociological study of equality, civil society, and democracy."),
    ("wollstonecraft-rights-woman", "A Vindication of the Rights of Woman", "Mary Wollstonecraft", "C1", "95 - 112", "627 - 660", 220, "11 - 14 hours", "rose", "Essays & Thought", "Liberal & Feminist Canon", "Pioneering argument for rational education and equal rights."),
    ("herodotus-histories", "The Histories", "Herodotus", "C1", "95 - 110", "627 - 660", 620, "32 - 38 hours", "amber", "Essays & Thought", "Great Books; Lubbock's 100", "The founding work of Western history chronicling the Greco-Persian Wars."),
    ("thucydides-peloponnesian", "History of the Peloponnesian War", "Thucydides", "C1 - C2", "100 - 115", "635 - 665", 520, "28 - 34 hours", "slate", "Politics & Economics", "Great Books; Lubbock's 100", "Rigorous political history and realist analysis of war and power."),
    ("franklin-autobiography", "The Autobiography of Benjamin Franklin", "Benjamin Franklin", "B2 - C1", "82 - 100", "560 - 627", 170, "8 - 10 hours", "amber", "Essays & Thought", "Harvard Classics", "Classic account of self-improvement, industry, and civic life."),
    ("douglass-narrative", "Narrative of the Life of Frederick Douglass", "Frederick Douglass", "B2 - C1", "82 - 100", "560 - 627", 120, "5.5 - 7 hours", "slate", "Essays & Thought", "American Literary Canon", "Powerful memoir on literacy, human dignity, and the struggle for freedom."),
    ("washington-up-from-slavery", "Up from Slavery", "Booker T. Washington", "B2", "75 - 92", "550 - 620", 210, "9 - 11 hours", "amber", "Essays & Thought", "American Canon", "Inspiring autobiography of education, perseverance, and community building."),
    ("thoreau-walden", "Walden; or, Life in the Woods", "Henry David Thoreau", "C1", "95 - 112", "627 - 660", 280, "14 - 17 hours", "emerald", "Essays & Thought", "Harvard Classics", "Reflective classic on simple living, nature, and self-reliance."),
    ("faraday-candle", "The Chemical History of a Candle", "Michael Faraday", "B2", "75 - 92", "550 - 620", 110, "5 - 6.5 hours", "emerald", "Science & Nature", "Harvard Classics", "Lucid scientific lectures explaining chemistry through a burning candle."),
    ("einstein-relativity", "Relativity: The Special and General Theory", "Albert Einstein", "C1", "95 - 110", "627 - 660", 130, "7 - 9 hours", "sky", "Science & Nature", "Modern Science Canon", "Einstein's accessible explanation of space, time, and gravitation."),
]

for bid, title, author, cefr, ibt, itp, pages, est_time, color, cat, canon, desc in V3_CANON_SPECS:
    chapters = load_raw_book_chapters(bid)
    if chapters:
        art = V3_ILLUST.get(bid, {})
        plates = art.get("plates") or []
        for idx, ch in enumerate(chapters):
            if not ch.get("illustration") and plates:
                p = plates[idx % len(plates)]
                ch["illustration"] = {"src": p["src"], "caption": f"{p['caption']} ({ch['title']})"}
        FICTION_CATS = ("Fiction & Epic", "Fiction & Drama", "Fiction & Novel")
        BOOKS_DATA.append({
            "id": bid,
            "title": title,
            "author": author,
            "cefr": cefr,
            "toeflIbt": ibt,
            "toeflItp": itp,
            "estimatedPages": pages,
            "estimatedTime": est_time,
            "coverColor": color,
            "coverImage": art["cover"]["src"] if art.get("cover") else None,
            "isUnabridged": True,
            "unabridgedType": "fiction" if cat in FICTION_CATS else "nonfiction",
            "category": cat,
            "canonSource": canon,
            "description": desc,
            "chapters": chapters,
        })


def main():
    if BOOKS_DIR.exists():
        shutil.rmtree(BOOKS_DIR)
    BOOKS_DIR.mkdir(parents=True, exist_ok=True)

    catalog = []
    for book in BOOKS_DATA:
        book_out_dir = BOOKS_DIR / book["id"]
        book_out_dir.mkdir(parents=True, exist_ok=True)

        # Attach A1/A2/B1/B2 covers and per-chapter classic illustrations automatically
        if book["id"] in (
            "a1-folk-tales", "a1-andersen-tales", "aesop-fables", "a2-peter-rabbit",
            "a1-everyday-stories", "a1-animal-stories", "a1-grimm-short",
            "a2-arabian-nights", "a2-perrault-tales", "a2-peter-rabbit-vol2", "a2-robin-hood",
            "alice-wonderland", "christmas-carol", "wizard-of-oz",
            "jekyll-hyde", "call-of-the-wild", "o-henry-stories", "telltale-heart",
        ):
            for ext in ("jpg", "png", "svg"):
                cov_img = ROOT / "public" / "images" / book["id"] / f"cover.{ext}"
                if cov_img.exists():
                    book["coverImage"] = f"images/{book['id']}/cover.{ext}"
                    break
            else:
                for ext in ("jpg", "png", "svg"):
                    ch1_img = ROOT / "public" / "images" / book["id"] / f"ch-1.{ext}"
                    if ch1_img.exists():
                        book["coverImage"] = f"images/{book['id']}/ch-1.{ext}"
                        break
            is_a1_a2 = book["id"].startswith(("a1-", "a2-", "aesop-"))
            cap_prefix = "Classic Storybook Illustration" if is_a1_a2 else "Classic Book Illustration"
            for ch in book["chapters"]:
                if not ch.get("illustration"):
                    for ext in ("jpg", "png", "svg"):
                        ch_img = ROOT / "public" / "images" / book["id"] / f"{ch['id']}.{ext}"
                        if ch_img.exists():
                            ch["illustration"] = {
                                "src": f"images/{book['id']}/{ch['id']}.{ext}",
                                "caption": f"{cap_prefix} — {ch['title']}",
                            }
                            break

        chapter_summaries = []
        unique_lemmas = set()
        total_words = 0

        for ch in book["chapters"]:
            paras = ch["paragraphs"]
            ch_words, ch_lemmas = analyze_paragraphs(paras)
            total_words += ch_words
            unique_lemmas.update(ch_lemmas)

            chapter_payload = {
                "id": ch["id"],
                "title": ch["title"],
                "wordCount": ch_words,
                "uniqueLemmas": sorted(ch_lemmas),
                "paragraphs": paras,
            }
            if ch.get("illustration"):
                chapter_payload["illustration"] = ch["illustration"]
            if ch.get("translationsId"):
                chapter_payload["translationsId"] = ch["translationsId"]

            with open(book_out_dir / f"{ch['id']}.json", "w", encoding="utf-8") as f:
                json.dump(chapter_payload, f, ensure_ascii=False)

            chapter_summaries.append({
                "id": ch["id"],
                "title": ch["title"],
                "wordCount": ch_words,
            })

        meta_payload = {
            "id": book["id"],
            "title": book["title"],
            "author": book["author"],
            "cefr": book["cefr"],
            "toeflIbt": book["toeflIbt"],
            "toeflItp": book["toeflItp"],
            "estimatedPages": book["estimatedPages"],
            "estimatedTime": book["estimatedTime"],
            "coverColor": book["coverColor"],
            "coverImage": book.get("coverImage"),
            "isUnabridged": book.get("isUnabridged", False),
            "unabridgedType": book.get("unabridgedType"),
            "category": book.get("category"),
            "canonSource": book.get("canonSource"),
            "description": book["description"],
            "chapters": chapter_summaries,
        }
        with open(book_out_dir / "meta.json", "w", encoding="utf-8") as f:
            json.dump(meta_payload, f, ensure_ascii=False, indent=2)

        catalog.append({
            "id": book["id"],
            "title": book["title"],
            "author": book["author"],
            "cefr": book["cefr"],
            "toeflIbt": book["toeflIbt"],
            "toeflItp": book["toeflItp"],
            "estimatedPages": book["estimatedPages"],
            "estimatedTime": book["estimatedTime"],
            "coverColor": book["coverColor"],
            "coverImage": book.get("coverImage"),
            "isUnabridged": book.get("isUnabridged", False),
            "unabridgedType": book.get("unabridgedType"),
            "category": book.get("category"),
            "canonSource": book.get("canonSource"),
            "description": book["description"],
            "chapterCount": len(chapter_summaries),
            "totalWords": total_words,
            "uniqueLemmas": sorted(unique_lemmas),
        })

    with open(OUT_DIR / "books.json", "w", encoding="utf-8") as f:
        json.dump(catalog, f, ensure_ascii=False)

    print(f"Generated {len(catalog)} books in {OUT_DIR}")


if __name__ == "__main__":
    main()
