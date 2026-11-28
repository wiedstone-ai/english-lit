"""
Pre-process public domain texts into compact per-chapter JSON for Litera Vocab.
Run: python scripts/prepare_books.py
"""
import json
import re
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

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


def load_raw_book_chapters(book_id: str) -> list[dict]:
    book_raw = RAW_DIR / book_id
    order_file = book_raw / "_order.json"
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
            "caption": "Frontispiece Edisi 1831 oleh Theodor von Holst (Public Domain)",
        },
        "chapter-5": {
            "src": "images/frankenstein/creature-1831.jpg",
            "caption": "Ilustrasi Edisi 1831: Penciptaan Sang Makhluk (Public Domain)",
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
        ("story-1", "the-telltale-heart.xhtml", "The Tell-Tale Heart", "images/telltale-heart/redon-1883.jpg", "Ilustrasi oleh Odilon Redon, 1883 — 'The Tell-Tale Heart' (Public Domain)"),
        ("story-2", "the-black-cat.xhtml", "The Black Cat", "images/telltale-heart/black-cat.jpg", "Ilustrasi The Black Cat oleh Aubrey Beardsley (Public Domain)"),
        ("story-3", "the-cask-of-amontillado.xhtml", "The Cask of Amontillado", "images/telltale-heart/amontillado.jpg", "Ilustrasi The Cask of Amontillado oleh Harry Clarke (Public Domain)"),
        ("story-4", "the-fall-of-the-house-of-usher.xhtml", "The Fall of the House of Usher", "images/telltale-heart/usher.jpg", "Ilustrasi The Fall of the House of Usher oleh Harry Clarke (Public Domain)"),
        ("story-5", "the-masque-of-the-red-death.xhtml", "The Masque of the Red Death", "images/telltale-heart/masque.jpg", "Ilustrasi The Masque of the Red Death oleh Harry Clarke (Public Domain)"),
        ("story-6", "the-pit-and-the-pendulum.xhtml", "The Pit and the Pendulum", "images/telltale-heart/pit.jpg", "Ilustrasi The Pit and the Pendulum oleh Harry Clarke (Public Domain)"),
        ("story-7", "the-murders-in-the-rue-morgue.xhtml", "The Murders in the Rue Morgue", "images/telltale-heart/morgue.jpg", "Ilustrasi The Murders in the Rue Morgue oleh Harry Clarke (Public Domain)"),
        ("story-8", "the-purloined-letter.xhtml", "The Purloined Letter", None, None),
        ("story-9", "the-gold-bug.xhtml", "The Gold-Bug", "images/telltale-heart/gold-bug.jpg", "Ilustrasi The Gold-Bug oleh Harry Clarke (Public Domain)"),
        ("story-10", "the-oval-portrait.xhtml", "The Oval Portrait", None, None),
        ("story-11", "ligeia.xhtml", "Ligeia", "images/telltale-heart/ligeia.jpg", "Ilustrasi Ligeia oleh Harry Clarke (Public Domain)"),
        ("story-12", "a-descent-into-the-maelstrom.xhtml", "A Descent into the Maelström", "images/telltale-heart/maelstrom.jpg", "Ilustrasi A Descent into the Maelström oleh Harry Clarke (Public Domain)"),
        ("story-13", "ms-found-in-a-bottle.xhtml", "MS. Found in a Bottle", "images/telltale-heart/ms-bottle.jpg", "Ilustrasi MS. Found in a Bottle oleh Harry Clarke (Public Domain)"),
        ("story-14", "the-mystery-of-marie-roget.xhtml", "The Mystery of Marie Rogêt", "images/telltale-heart/marie-roget.jpg", "Ilustrasi The Mystery of Marie Rogêt (Public Domain)"),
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


BOOKS_DATA = [
    # --- Graded Starter Books ---
    {
        "id": "aesop-fables",
        "title": "Aesop's Fables (Pilihan)",
        "author": "Aesop",
        "cefr": "A2",
        "toeflIbt": "32 - 41",
        "toeflItp": "380 - 459",
        "estimatedPages": 45,
        "estimatedTime": "2 - 3 jam",
        "coverColor": "emerald",
        "isUnabridged": False,
        "description": "Fabel klasik pendek dengan struktur kalimat sederhana dan pesan moral yang jelas. Ideal untuk membangun kepercayaan diri membaca.",
        "chapters": [
            {
                "id": "ch-1",
                "title": "The Tortoise and the Hare",
                "paragraphs": [
                    "A Hare was making fun of the Tortoise one day for being so slow.",
                    "\"Do you ever get anywhere?\" he asked with a mocking laugh.",
                    "\"Yes,\" replied the Tortoise, \"and I get there sooner than you think. I'll run you a race and prove it.\"",
                    "The Hare was much amused at the idea of running a race with the Tortoise, but for the fun of the thing he agreed. So the Fox, who had consented to act as judge, marked the distance and started the runners off.",
                    "The Hare was soon far out of sight, and to make the Tortoise feel very deeply how ridiculous it was for him to try a race with a Hare, he lay down beside the course to take a nap until the Tortoise should catch up.",
                    "The Tortoise meanwhile kept going slowly but steadily, and, after a time, passed the place where the Hare was sleeping. But the Hare slept on very peacefully; and when at last he did wake up, the Tortoise was near the goal. The Hare now ran his swiftest, but he could not overtake the Tortoise in time.",
                    "Moral: Slow and steady wins the race.",
                ],
            },
            {
                "id": "ch-2",
                "title": "The Fox and the Grapes",
                "paragraphs": [
                    "A Fox one day spied a beautiful bunch of ripe grapes hanging from a vine trained along the branches of a tree. The grapes seemed ready to burst with juice, and the Fox's mouth watered as he gazed longingly at them.",
                    "The bunch hung from a high branch, and the Fox had to jump for it. The first time he jumped he missed it by a long way. So he walked off a short distance and took a running leap at it, only to fall short once more. Again and again he tried, but in vain.",
                    "Now he sat down and looked at the grapes in disgust.",
                    "\"What a fool I am,\" he said. \"Here I am wearing myself out to get a bunch of sour grapes that are not worth gaping for.\"",
                    "And off he walked very, very scornfully.",
                    "Moral: There are many who pretend to despise and belittle that which is beyond their reach.",
                ],
            },
            {
                "id": "ch-3",
                "title": "The Boy Who Cried Wolf",
                "paragraphs": [
                    "There was once a young Shepherd Boy who tended his sheep at the foot of a mountain near a dark forest. It was rather lonely for him all day, so he thought upon a plan by which he could get a little company and some excitement.",
                    "He rushed down towards the village calling out \"Wolf, Wolf,\" and the villagers came out to meet him, and some of them stopped with him for a considerable time.",
                    "This pleased the boy so much that a few days afterwards he tried the same trick, and again the villagers came to his help. But shortly after this a Wolf actually did come out from the forest, and began to worry the sheep, and the boy of course cried out \"Wolf, Wolf,\" still louder than before.",
                    "But this time the villagers, who had been fooled twice before, thought the boy was again deceiving them, and nobody stirred to come to his help.",
                    "So the Wolf made a good meal off the boy's flock, and when the boy complained, the wise man of the village said: \"A liar will not be believed, even when he speaks the truth.\"",
                ],
            },
            {
                "id": "ch-4",
                "title": "The Lion and the Mouse",
                "paragraphs": [
                    "A Lion lay asleep in the forest, his great head resting on his paws. A timid little Mouse came upon him unexpectedly, and in her fright and haste to get away, ran across the Lion's nose. Roused from his nap, the Lion laid his huge paw angrily on the tiny creature to kill her.",
                    "\"Spare me!\" begged the poor Mouse. \"Please let me go and some day I will surely repay you.\"",
                    "The Lion was much amused to think that a Mouse could ever help him. But he was generous and finally let the Mouse go.",
                    "Some days later, while stalking his prey in the forest, the Lion was caught in the toils of a hunter's net. Unable to free himself, he filled the forest with his angry roaring. The Mouse knew the voice and quickly found the Lion struggling in the net. Running to one of the great ropes that bound him, she gnawed it until it parted, and soon the Lion was free.",
                    "\"You laughed when I said I would repay you,\" said the Mouse. \"Now you see that even a Mouse can help a Lion.\"",
                ],
            },
        ],
    },
    {
        "id": "alice-wonderland",
        "title": "Alice's Adventures in Wonderland",
        "author": "Lewis Carroll",
        "cefr": "B1",
        "toeflIbt": "42 - 71",
        "toeflItp": "460 - 542",
        "estimatedPages": 110,
        "estimatedTime": "5 - 7 jam",
        "coverColor": "sky",
        "isUnabridged": False,
        "description": "Kisah klasik penuh imajinasi dan dialog aktif. Sangat bagus untuk memperkaya kosakata percakapan, ekspresi heran, dan deskripsi.",
        "chapters": [
            {
                "id": "ch-1",
                "title": "Chapter I: Down the Rabbit-Hole (Excerpt)",
                "paragraphs": [
                    "Alice was beginning to get very tired of sitting by her sister on the bank, and of having nothing to do: once or twice she had peeped into the book her sister was reading, but it had no pictures or conversations in it, \"and what is the use of a book,\" thought Alice \"without pictures or conversations?\"",
                    "So she was considering in her own mind (as well as she could, for the hot day made her feel very sleepy and stupid), whether the pleasure of making a daisy-chain would be worth the trouble of getting up and picking the daisies, when suddenly a White Rabbit with pink eyes ran close by her.",
                    "There was nothing so very remarkable in that; nor did Alice think it so very much out of the way to hear the Rabbit say to itself, \"Oh dear! Oh dear! I shall be late!\" (when she thought it over afterwards, it occurred to her that she ought to have wondered at this, but at the time it all seemed quite natural); but when the Rabbit actually took a watch out of its waistcoat-pocket, and looked at it, and then hurried on, Alice started to her feet, for it flashed across her mind that she had never before seen a rabbit with either a waistcoat-pocket, or a watch to take out of it, and burning with curiosity, she ran across the field after it, and fortunately was just in time to see it pop down a large rabbit-hole under the hedge.",
                    "In another moment down went Alice after it, never once considering how in the world she was to get out again.",
                    "The rabbit-hole went straight on like a tunnel for some way, and then dipped suddenly down, so suddenly that Alice had not a moment to think about stopping herself before she found herself falling down a very deep well.",
                ],
            },
            {
                "id": "ch-2",
                "title": "Chapter II: Drink Me",
                "paragraphs": [
                    "Suddenly she came upon a little three-legged table, all made of solid glass; there was nothing on it except a tiny golden key, and Alice's first thought was that it might belong to one of the doors of the hall; but, alas! either the locks were too large, or the key was too small, but at any rate it would not open any of them.",
                    "However, on the second time round, she came upon a low curtain she had not noticed before, and behind it was a little door about fifteen inches high: she tried the little golden key in the lock, and to her great delight it fitted!",
                    "Alice opened the door and found that it led into a small passage, not much larger than a rat-hole: she knelt down and looked along the passage into the loveliest garden you ever saw. How she longed to get out of that dark hall, and wander about among those beds of bright flowers and those cool fountains, but she could not even get her head through the doorway.",
                    "\"Oh, how I wish I could shut up like a telescope! I think I could, if I only know how to begin.\" For, you see, so many out-of-the-way things had happened lately, that Alice had begun to think that very few things indeed were really impossible.",
                    "There seemed to be no use in waiting by the little door, so she went back to the table, half hoping she might find another key on it, or at any rate a book of rules for shutting people up like telescopes: this time she found a little bottle on it, and round the neck of the bottle was a paper label, with the words \"DRINK ME\" beautifully printed on it in large letters.",
                ],
            },
        ],
    },
    {
        "id": "jekyll-hyde",
        "title": "Dr. Jekyll and Mr. Hyde",
        "author": "Robert Louis Stevenson",
        "cefr": "B2",
        "toeflIbt": "72 - 94",
        "toeflItp": "543 - 626",
        "estimatedPages": 90,
        "estimatedTime": "5 - 6 jam",
        "coverColor": "amber",
        "isUnabridged": False,
        "description": "Thriller psikologis klasik dengan gaya bahasa analitis dan formal. Cocok untuk meningkatkan penguasaan kosakata tingkat B2 dan persiapan TOEFL.",
        "chapters": [
            {
                "id": "ch-1",
                "title": "Chapter I: Story of the Door (Excerpt)",
                "paragraphs": [
                    "Mr. Utterson the lawyer was a man of a rugged countenance that was never lighted by a smile; cold, scanty and embarrassed in discourse; backward in sentiment; lean, long, dusty, dreary and yet somehow lovable.",
                    "At friendly meetings, and when the wine was to his taste, something eminently human beaconed from his eye; something indeed which never found its way into his talk, but which spoke not only in these silent symbols of the after-dinner face, but more often and loudly in the acts of his life.",
                    "He was austere with himself; drank gin when he was alone, to mortify a taste for vintages; and though he enjoyed the theatre, had not crossed the doors of one for twenty years. But he had an approved tolerance for others; sometimes wondering, almost with envy, at the high pressure of spirits involved in their misdeeds; and in any extremity inclined to help rather than to reprove.",
                    "\"I incline to Cain's heresy,\" he used to say quaintly: \"I let my brother go to the devil in his own way.\" In this character, it was frequently his fortune to be the last reputable acquaintance and the last good influence in the lives of down-going men.",
                    "It is no wonder that his friendship was sought after; and though his affection was slow to grow, it was remarkably steadfast when once established.",
                ],
            },
            {
                "id": "ch-2",
                "title": "Chapter II: Search for Mr. Hyde (Excerpt)",
                "paragraphs": [
                    "That evening Mr. Utterson came home to his bachelor house in sombre spirits and sat down to dinner without relish. It was his custom of a Sunday, when this meal was over, to sit close by the fire, a volume of some dry divinity on his reading desk, until the clock of the neighbouring church rang out the hour of twelve, when he would go soberly and gratefully to bed.",
                    "On this night, however, as soon as the cloth was taken away, he took up a candle and went into his business room. There he opened his safe, took from the most private part of it a document endorsed on the envelope as Dr. Jekyll's Will, and sat down with a clouded brow to study its contents.",
                    "The will was holograph, for Mr. Utterson, though he took charge of it now that it was made, had refused to lend the least assistance in the making of it; it provided not only that, in case of the decease of Henry Jekyll, M.D., D.C.L., LL.D., F.R.S., all his possessions were to pass into the hands of his \"friend and benefactor Edward Hyde,\" but that in case of Dr. Jekyll's \"disappearance or unexplained absence for any period exceeding three calendar months,\" the said Edward Hyde should step into the said Henry Jekyll's shoes without further delay.",
                    "This document had long been the lawyer's eyesore. It offended him both as a lawyer and as a lover of the sane and customary sides of life, to whom the fanciful was the immodest.",
                ],
            },
        ],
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
        "estimatedTime": "9 - 12 jam",
        "coverColor": "amber",
        "coverImage": "images/telltale-heart/cover.jpg",
        "isUnabridged": True,
        "unabridgedType": "fiction",
        "category": "Sastra & Horor Psikologis",
        "canonSource": "Kanon Sastra Klasik Amerika",
        "description": "Kumpulan 14 cerpen klasik lengkap (unabridged) karya Edgar Allan Poe: The Tell-Tale Heart, The Black Cat, MS. Found in a Bottle, The Mystery of Marie Rogêt, The Fall of the House of Usher, dan lainnya.",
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
        "estimatedTime": "13 - 17 jam",
        "coverColor": "rose",
        "coverImage": "images/frankenstein/cover.jpg",
        "isUnabridged": True,
        "unabridgedType": "fiction",
        "category": "Sastra & Novel Gotik",
        "canonSource": "Kanon Sastra Klasik Inggris",
        "description": "Versi lengkap (unabridged: 4 Surat + 24 Bab). Kaya kosakata emosional mendalam, filsafat moral, dan sains awal.",
        "chapters": load_frankenstein_chapters(),
    },
]

# Append all 25 Liberal Arts Canon works fetched into scripts/raw/
CANON_SPECS = [
    ("plato-apology", "Apology, Crito & Phaedo", "Plato", "B2 - C1", "80 - 105", "550 - 635", 95, "5 - 7 jam", "indigo", "Filsafat & Etika", "Great Books; Harvard Classics; Lubbock's 100", "Dialog Sokrates tentang keadilan, kebenaran, dan metode bertanya kritis."),
    ("plato-republic", "The Republic", "Plato", "C1", "95 - 120", "627 - 677", 320, "18 - 25 jam", "indigo", "Filsafat & Etika", "Great Books; Lubbock's 100", "Karya induk tentang keadilan, negara ideal, alegori gua, dan filsafat politik."),
    ("aristotle-ethics", "Nicomachean Ethics", "Aristotle", "C1 - C2", "105 - 120", "645 - 677", 260, "16 - 22 jam", "indigo", "Filsafat & Etika", "Great Books; Lubbock's 100", "Etika kebajikan (virtue), eudaimonia, dan terminologi analitis klasik."),
    ("marcus-aurelius-meditations", "Meditations", "Marcus Aurelius", "B2 - C1", "80 - 105", "550 - 635", 130, "7 - 10 jam", "slate", "Filsafat & Etika", "Great Books; Harvard Classics; Lubbock's 100", "Refleksi Stoikisme dalam paragraf singkat; kuat untuk kosakata ketenangan & karakter."),
    ("epictetus-discourses", "Discourses", "Epictetus", "B2 - C1", "80 - 105", "550 - 635", 180, "10 - 14 jam", "slate", "Filsafat & Etika", "Great Books; Harvard Classics; Lubbock's 100", "Filsafat Stoik praktis tentang kendali diri dan logika kehidupan sehari-hari."),
    ("augustine-confessions", "Confessions", "Augustine of Hippo", "C1", "95 - 120", "627 - 677", 300, "17 - 23 jam", "slate", "Filsafat & Etika", "Great Books; Harvard Classics", "Otobiografi filosofis klasik pertama di Barat; kaya kosakata introspeksi."),
    ("descartes-method", "Discourse on Method & Meditations", "René Descartes", "C1", "95 - 120", "627 - 677", 130, "8 - 11 jam", "indigo", "Filsafat & Etika", "Great Books; Harvard Classics; Lubbock's 100", "Dasar rasionalisme modern dan argumen deduktif."),
    ("hume-enquiry", "An Enquiry Concerning Human Understanding", "David Hume", "C1 - C2", "105 - 120", "645 - 677", 150, "9 - 13 jam", "indigo", "Filsafat & Etika", "Great Books; Harvard Classics; Lubbock's 100", "Empirisme Inggris dengan prosa abad ke-18 yang presisi dan elegan."),
    ("bacon-essays", "Essays (Civil and Moral)", "Francis Bacon", "C1", "95 - 120", "627 - 677", 140, "8 - 11 jam", "amber", "Esai & Pemikiran", "Great Books; Harvard Classics; Lubbock's 100", "Aforisme padat tentang kebijaksanaan, ilmu pengetahuan, dan kepemimpinan."),
    ("montaigne-essays", "Essays (Book I)", "Michel de Montaigne", "C1", "95 - 120", "627 - 677", 220, "13 - 17 jam", "amber", "Esai & Pemikiran", "Great Books; Harvard Classics; Lubbock's 100", "Pelopor genre esai modern dengan gaya reflektif, skeptis, dan humanis."),
    ("emerson-essays", "Essays & Self-Reliance", "Ralph Waldo Emerson", "C1", "95 - 120", "627 - 677", 160, "9 - 12 jam", "amber", "Esai & Pemikiran", "Harvard Classics", "Pemikiran kemandirian intelektual Amerika dengan retorika yang kuat."),
    ("mill-on-liberty", "On Liberty", "John Stuart Mill", "C1", "95 - 120", "627 - 677", 130, "8 - 11 jam", "amber", "Esai & Pemikiran", "Great Books; Harvard Classics", "Argumen klasik tentang kebebasan berpikir & berpendapat; sangat relevan untuk esai akademik."),
    ("machiavelli-prince", "The Prince", "Niccolò Machiavelli", "B2 - C1", "85 - 105", "580 - 635", 100, "5 - 7 jam", "rose", "Politik & Ekonomi", "Great Books; Harvard Classics", "Analisis realpolitik klasik; ringkas, lugas, dan kaya kosakata kenegaraan."),
    ("locke-government", "Two Treatises of Government", "John Locke", "C1", "95 - 120", "627 - 677", 140, "8 - 11 jam", "slate", "Politik & Ekonomi", "Great Books", "Konsep hak asasi alamiah, kontrak sosial, dan pemerintahan konstitusional."),
    ("smith-wealth-of-nations", "The Wealth of Nations", "Adam Smith", "C1 - C2", "105 - 120", "645 - 677", 450, "25 - 35 jam", "slate", "Politik & Ekonomi", "Great Books; Harvard Classics; Lubbock's 100", "Fondasi ilmu ekonomi modern, pembagian kerja, dan mekanisme pasar."),
    ("federalist-papers", "The Federalist Papers", "Hamilton, Madison & Jay", "C1 - C2", "105 - 120", "645 - 677", 420, "24 - 32 jam", "slate", "Politik & Ekonomi", "Great Books; Harvard Classics", "Esai argumen politik dan hukum tata negara tingkat tinggi."),
    ("darwin-beagle", "The Voyage of the Beagle", "Charles Darwin", "B2 - C1", "85 - 105", "580 - 635", 420, "22 - 28 jam", "emerald", "Sains & Alam", "Harvard Classics; Lubbock's 100", "Catatan perjalanan ilmiah yang naratif dan ramah pembaca sebelum Origin of Species."),
    ("darwin-origin", "On the Origin of Species", "Charles Darwin", "C1", "95 - 120", "627 - 677", 400, "22 - 30 jam", "emerald", "Sains & Alam", "Great Books; Harvard Classics; Lubbock's 100", "Argumen ilmiah paling berpengaruh abad ke-19; melatih kosakata biologi & penalaran bukti."),
    ("galileo-two-new-sciences", "Dialogues Concerning Two New Sciences", "Galileo Galilei", "C1", "95 - 120", "627 - 677", 180, "11 - 15 jam", "emerald", "Sains & Alam", "Great Books", "Dasar metode eksperimen fisika dan mekanika modern dalam bentuk dialog."),
    ("homer-odyssey", "The Odyssey", "Homer", "B2 - C1", "80 - 105", "550 - 635", 300, "16 - 22 jam", "sky", "Sastra & Epik", "Great Books; Harvard Classics; Lubbock's 100", "Epik petualangan klasik kepulangan Odysseus menuju Ithaca."),
    ("homer-iliad", "The Iliad", "Homer", "C1", "95 - 120", "627 - 677", 380, "20 - 28 jam", "sky", "Sastra & Epik", "Great Books; Lubbock's 100", "Epik perang Troya tentang kehormatan, amarah, dan tragedi manusia."),
    ("dante-divine-comedy", "The Divine Comedy", "Dante Alighieri", "C1 - C2", "105 - 120", "645 - 677", 360, "20 - 28 jam", "rose", "Sastra & Epik", "Great Books; Harvard Classics; Lubbock's 100", "Simbolisme moral, teologi, dan imaji sastra Abad Pertengahan (Inferno, Purgatorio, Paradiso)."),
    ("shakespeare-hamlet", "Hamlet", "William Shakespeare", "C1 - C2", "105 - 120", "645 - 677", 120, "7 - 10 jam", "rose", "Sastra & Drama", "Great Books; Harvard Classics; Lubbock's 100", "Tragedi puncak bahasa Inggris klasik; sangat kaya idiom, metafora, & psikologi karakter."),
    ("shakespeare-macbeth", "Macbeth", "William Shakespeare", "C1 - C2", "105 - 120", "645 - 677", 95, "5 - 8 jam", "rose", "Sastra & Drama", "Great Books; Harvard Classics; Lubbock's 100", "Tragedi ambisi dan rasa bersalah; salah satu drama Shakespeare yang paling padat & intens."),
    ("swift-gulliver", "Gulliver's Travels", "Jonathan Swift", "B2 - C1", "85 - 105", "580 - 635", 260, "14 - 19 jam", "amber", "Sastra & Novel", "Great Books; Lubbock's 100", "Satir sosial & politik yang tajam dengan gaya bahasa narasi petualangan."),
    ("austen-pride-prejudice", "Pride and Prejudice", "Jane Austen", "C1", "95 - 120", "627 - 677", 340, "18 - 24 jam", "rose", "Sastra & Novel", "Lubbock's 100", "Ironi halus, struktur kalimat kompleks, dan kosakata tata krama sosial abad ke-19."),
]

ILLUST_MANIFEST_PATH = ROOT / "scripts" / "illustrations_manifest.json"
ILLUST_MANIFEST = (
    json.loads(ILLUST_MANIFEST_PATH.read_text(encoding="utf-8"))
    if ILLUST_MANIFEST_PATH.exists()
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

        FICTION_CATS = ("Sastra & Epik", "Sastra & Drama", "Sastra & Novel")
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
