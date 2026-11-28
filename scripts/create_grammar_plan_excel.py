import json
from pathlib import Path
import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
OUT_XLSX = ROOT / "rencana_progresi_grammar_dan_panjang.xlsx"

HEADER_FILL = PatternFill("solid", fgColor="1E293B")
SUBHEADER_FILL = PatternFill("solid", fgColor="334155")
A1_FILL = PatternFill("solid", fgColor="ECFDF5")
A2_FILL = PatternFill("solid", fgColor="EFF6FF")
B1_FILL = PatternFill("solid", fgColor="FEF3C7")
B2_FILL = PatternFill("solid", fgColor="FCE7F3")
ALT_FILL = PatternFill("solid", fgColor="F8FAFC")

HEADER_FONT = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
TITLE_FONT = Font(name="Calibri", size=14, bold=True, color="0F172A")
BOLD_FONT = Font(name="Calibri", size=10, bold=True, color="0F172A")
BODY_FONT = Font(name="Calibri", size=10, color="1E293B")

THIN_BORDER = Border(
    left=Side(style="thin", color="CBD5E1"),
    right=Side(style="thin", color="CBD5E1"),
    top=Side(style="thin", color="CBD5E1"),
    bottom=Side(style="thin", color="CBD5E1"),
)


def style_table(ws, start_row: int, end_row: int, num_cols: int, col_widths: list[int]):
    for idx, w in enumerate(col_widths, start=1):
        ws.column_dimensions[get_column_letter(idx)].width = w
    for r in range(start_row, end_row + 1):
        for c in range(1, num_cols + 1):
            cell = ws.cell(row=r, column=c)
            cell.border = THIN_BORDER
            if r == start_row:
                cell.fill = HEADER_FILL
                cell.font = HEADER_FONT
                cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            else:
                cell.font = BOLD_FONT if c == 1 else BODY_FONT
                cell.alignment = Alignment(vertical="top", wrap_text=True)
                if r % 2 == 1 and not cell.fill.fill_type:
                    cell.fill = ALT_FILL
        ws.row_dimensions[r].height = 28 if r == start_row else None


def build_sheet1_grammar(wb: openpyxl.Workbook):
    ws = wb.active
    ws.title = "Matriks Grammar A1-B2"
    ws["A1"] = "Rencana Progresi Tata Bahasa (Grammar) & Kompleksitas Bacaan — Level A1, A2, B1, B2"
    ws["A1"].font = TITLE_FONT
    ws.merge_cells("A1:E1")
    ws.row_dimensions[1].height = 28

    headers = [
        "Aspek Tata Bahasa / Fitur",
        "Level A1 (Beginner / Pemula)",
        "Level A2 (Elementary / Dasar)",
        "Level B1 (Intermediate / Menengah)",
        "Level B2 (Upper-Intermediate / Lanjut)",
    ]
    ws.append([""])  # row 2 spacer
    ws.append(headers)  # row 3

    rows = [
        [
            "1. Kalimat Langsung & Tak Langsung\n(Direct / Indirect Speech)",
            "TIDAK ADA kalimat langsung.\n• 100% narasi tidak langsung sederhana tanpa tanda kutip dialog.\n• Contoh: Mother tells the girl to stay on the path.",
            "MULAI DIPERKENALKAN kalimat langsung sederhana.\n• Pola dasar: X says/said, \"...\" atau \"...,\" asks Y.\n• 3–5 dialog pendek per cerita untuk menghidupkan karakter & memperpanjang bacaan.",
            "Dialog penuh & kalimat tak langsung (reported speech) dasar.\n• Variasi reporting verbs: replied, whispered, exclaimed, wondered.\n• Reported speech dengan that / if / asked to.",
            "Dialog kompleks, reported speech bertingkat & monolog batin.\n• Pergeseran kala (backshift) penuh, free indirect speech, pertanyaan tak langsung, ironi & register sastra.",
        ],
        [
            "2. Kala Waktu (Tenses)",
            "Present Simple sebagai kala utama + Present Continuous sangat dasar.\n• Fokus pada bentuk kata kerja dasar yang konsisten.",
            "Simple Past (regular & common irregular verbs) sebagai kala cerita utama + Future dasar (will / going to) di dalam dialog.",
            "Past Continuous (latar kejadian: was/were -ing), Present Perfect (have/has + V3), dan Past Perfect dasar (had + V3).",
            "Past Perfect Continuous, Future in the Past (would), nuansa aspek lengkap, serta transisi antar-kala dalam narasi psikologis.",
        ],
        [
            "3. Struktur & Panjang Kalimat",
            "Kalimat tunggal sederhana (S-V-O / S-V-C).\n• Rata-rata 5–9 kata/kalimat.\n• Tanpa anak kalimat bertingkat.",
            "Kalimat majemuk setara (and, but, so, or) + anak kalimat waktu/sebab dasar (when, because, before, after).\n• Rata-rata 8–14 kata/kalimat.",
            "Kalimat kompleks dengan klausa relatif (who, which, that, where) & konjungsi kontras/syarat (although, while, until, unless).\n• Rata-rata 12–20 kata/kalimat.",
            "Kalimat majemuk-kompleks bertingkat, klausa partisipial (Walking through the fog, ...), aposisi, dan inversi gaya sastra.\n• Rata-rata 15–30+ kata/kalimat.",
        ],
        [
            "4. Modal Verbs",
            "Hanya can / can't untuk kemampuan sederhana.",
            "can, could, must, have to, should, may (izin, kewajiban, saran sederhana terutama dalam dialog).",
            "might, would, used to, ought to, need to (kebiasaan lampau, kemungkinan, kesopanan).",
            "Modal deduksi & penyesalan lampau (must have, might have, could have, should have + V3).",
        ],
        [
            "5. Kalimat Pengandaian (Conditionals)",
            "Tidak ada.",
            "Zero & First Conditional sederhana dalam dialog (If you help me, I will...).",
            "Second Conditional (If I had..., I would...) untuk situasi imajinatif/harapan.",
            "Third & Mixed Conditionals (If he had known..., things would be...).",
        ],
        [
            "6. Kalimat Pasif (Passive Voice)",
            "Tidak ada (100% kalimat aktif).",
            "Pengenalan pasif sangat terbatas dan idiomatis (was called, is made of).",
            "Passive Voice lintas tense (Simple Present, Simple Past, Future, Modal passive).",
            "Passive bertingkat & impersonal passive (It was rumored that..., had been forgotten).",
        ],
        [
            "7. Kata Hubung (Connectors)",
            "and, then, but (dasar).",
            "first, next, soon, suddenly, because, so, when, after, finally.",
            "however, although, meanwhile, therefore, despite, as soon as, instead.",
            "nevertheless, consequently, whereas, moreover, albeit, on the contrary.",
        ],
        [
            "8. Kosakata & Gaya Bahasa",
            "~300–500 kata paling umum & konkret. Tanpa idiom.",
            "~600–1.000 kata umum + kata sifat/keterangan deskriptif + frasa percakapan dasar.",
            "~1.500–2.500 kata + phrasal verbs umum & idiom naratif sederhana.",
            "~3.000–5.000+ kata + kosakata sastra, metafora, ironi, & register formal/psikologis.",
        ],
        [
            "9. Target Panjang per Bab",
            "70–95 kata / bab\n(5–6 paragraf pendek, mudah dituntaskan pemula).",
            "170–240 kata / bab\n(7–10 paragraf, termasuk dialog langsung yang mengalir).",
            "1.500–6.000 kata / bab\n(Teks klasik utuh/berbab dengan dialog & deskripsi kaya).",
            "2.000–7.000+ kata / bab\n(Teks klasik utuh dengan kedalaman sastra & psikologis).",
        ],
        [
            "10. Dukungan Terjemahan & Quiz",
            "Terjemahan Indonesia per paragraf (sederhana) + mini-quiz kosakata dasar (maks 5 soal).",
            "Terjemahan Indonesia per paragraf (termasuk dialog langsung) + mini-quiz pemahaman & grammar dasar.",
            "Tanpa terjemahan penuh; kamus klik-kata Inggris-Indonesia + mini-quiz pemahaman bacaan.",
            "Tanpa terjemahan penuh; kamus klik-kata + mini-quiz inferensi, kosakata lanjut & gaya bahasa.",
        ],
    ]

    for r in rows:
        ws.append(r)

    style_table(ws, 3, 3 + len(rows), 5, [28, 34, 36, 36, 38])
    ws.cell(row=3, column=2).fill = PatternFill("solid", fgColor="065F46")
    ws.cell(row=3, column=3).fill = PatternFill("solid", fgColor="1D4ED8")
    ws.cell(row=3, column=4).fill = PatternFill("solid", fgColor="B45309")
    ws.cell(row=3, column=5).fill = PatternFill("solid", fgColor="9D174D")
    for r in range(4, 4 + len(rows)):
        ws.cell(row=r, column=2).fill = A1_FILL
        ws.cell(row=r, column=3).fill = A2_FILL
        ws.cell(row=r, column=4).fill = B1_FILL
        ws.cell(row=r, column=5).fill = B2_FILL
    ws.freeze_panes = "B4"


def build_sheet2_audit(wb: openpyxl.Workbook):
    ws = wb.create_sheet("Target Panjang & Audit")
    ws["A1"] = "Audit Panjang Bacaan Saat Ini vs Target Progresi (A1, A2, B1, B2)"
    ws["A1"].font = TITLE_FONT
    ws.merge_cells("A1:I1")
    ws.row_dimensions[1].height = 28

    ws.append([""])
    headers = [
        "Level",
        "ID Buku",
        "Judul Buku",
        "Jumlah Bab",
        "Total Kata Saat Ini",
        "Rata-rata Kata/Bab Saat Ini",
        "Target Rata-rata Kata/Bab",
        "Target Total Kata",
        "Rencana Penyesuaian Grammar & Panjang",
    ]
    ws.append(headers)

    books = json.loads((ROOT / "public" / "data" / "books.json").read_text(encoding="utf-8"))
    target_cfg = {
        "a1-folk-tales": (80, "Hapus kalimat langsung (ubah ke narasi tidak langsung Present Simple) agar konsisten level A1."),
        "a1-andersen-tales": (80, "Hapus kalimat langsung (ubah ke narasi tidak langsung Present Simple) agar konsisten level A1."),
        "aesop-fables": (190, "Perluas cerita ~3.3x (dari 57 -> ~190 kata/bab) dengan menambahkan 3–5 dialog langsung + Simple Past + because/so."),
        "a2-peter-rabbit": (220, "Perluas cerita ~2.2x (dari 97 -> ~220 kata/bab) dengan dialog langsung antar tokoh + keterangan latar & perasaan."),
        "alice-wonderland": (2272, "Pertahankan teks utuh B1; gunakan untuk latihan Past Continuous, modal could/would, & dialog penuh."),
        "christmas-carol": (5813, "Pertahankan teks utuh B1; fokus pada Present/Past Perfect, dialog kaya, & kosakata deskriptif."),
        "wizard-of-oz": (1647, "Pertahankan teks utuh B1; fokus pada relative clauses, sequence connectors, & percakapan kelompok."),
        "jekyll-hyde": (2585, "Pertahankan teks utuh B2; fokus pada reported speech bertingkat, modal deduksi lampau, & narasi psikologis."),
        "call-of-the-wild": (4613, "Pertahankan teks utuh B2; fokus pada klausa partisipial, kalimat kompleks, & kosakata alam/insting."),
        "o-henry-stories": (2957, "Pertahankan teks utuh B2; fokus pada ironi, idiom/collocations, & dialog cepat bergaya sastra."),
        "telltale-heart": (6976, "Pertahankan teks utuh B2; fokus pada monolog batin, inversi gaya sastra, & kosakata gotik."),
    }

    row_idx = 4
    for b in books:
        cefr = b.get("cefr")
        if cefr not in ("A1", "A2", "B1", "B2"):
            continue
        bid = b["id"]
        meta = json.loads((ROOT / "public" / "data" / "books" / bid / "meta.json").read_text(encoding="utf-8"))
        n_ch = len(meta["chapters"])
        total_now = sum(c["wordCount"] for c in meta["chapters"])
        tgt_avg, note = target_cfg[bid]
        ws.append([
            cefr,
            bid,
            b["title"],
            n_ch,
            total_now,
            f"=ROUND(E{row_idx}/D{row_idx}, 1)",
            tgt_avg,
            f"=D{row_idx}*G{row_idx}",
            note,
        ])
        row_idx += 1

    style_table(ws, 3, row_idx - 1, 9, [10, 22, 42, 13, 18, 22, 22, 18, 52])
    for r in range(4, row_idx):
        for c in (4, 5, 6, 7, 8):
            ws.cell(row=r, column=c).alignment = Alignment(horizontal="right", vertical="center")
            ws.cell(row=r, column=c).number_format = "#,##0" if c != 6 else "#,##0.0"
    ws.freeze_panes = "D4"


def build_sheet3_a2_plan(wb: openpyxl.Workbook):
    ws = wb.create_sheet("Rencana Bab A2 (Ekspansi)")
    ws["A1"] = "Rencana Detail Ekspansi 24 Bab Level A2 (Target 170–240 Kata/Bab + Kalimat Langsung)"
    ws["A1"].font = TITLE_FONT
    ws.merge_cells("A1:G1")
    ws.row_dimensions[1].height = 28

    ws.append([""])
    headers = [
        "ID Buku",
        "Bab",
        "Judul Cerita",
        "Kata Saat Ini",
        "Target Kata Baru",
        "Jumlah Dialog Langsung",
        "Fokus Grammar & Rencana Adegan Dialog A2",
    ]
    ws.append(headers)

    a2_scenes = {
        ("aesop-fables", "ch-1"): (190, 4, "Simple Past + Direct Speech + First Conditional: Kelinci menyombongkan diri (\"You are so slow!\"), Kura-kura menantang dengan tenang, dialog di garis start & finish."),
        ("aesop-fables", "ch-2"): (180, 3, "Simple Past + because/so + Direct Speech: Rubah berbicara pada dirinya sendiri saat melihat anggur tinggi (\"Those grapes look sweet!\"), lalu menghibur diri saat gagal."),
        ("aesop-fables", "ch-3"): (200, 5, "Simple Past + Direct Speech + must/should: Anak gembala berteriak (\"Help! A wolf!\"), warga desa menegur, lalu serigala benar-benar datang."),
        ("aesop-fables", "ch-4"): (195, 4, "Simple Past + First Conditional + Direct Speech: Tikus memohon (\"Please let me go!\"), Singa tertawa, lalu tikus menepati janji saat singa terperangkap."),
        ("aesop-fables", "ch-5"): (195, 4, "Simple Past + Future (going to/will) + Direct Speech: Belalang mengajak semut bermain, semut mengingatkan soal musim dingin, dialog di depan pintu rumah semut."),
        ("aesop-fables", "ch-6"): (180, 3, "Simple Past + so/then + Monolog langsung: Gagak kehausan berkata pada diri sendiri (\"I cannot reach the water!\"), mencoba ide batu kerikil, lalu bersorak."),
        ("aesop-fables", "ch-7"): (175, 3, "Simple Past + when/because + Monolog langsung: Anjing bangga mendapat tulang, melihat bayangan di air (\"That dog has a bigger bone!\"), lalu kehilangan tulangnya."),
        ("aesop-fables", "ch-8"): (205, 5, "Simple Past + Comparative + Direct Speech: Tikus desa mengundang tikus kota, tikus kota mengajak ke kota (\"Come with me!\"), lalu mereka lari dari kucing."),
        ("aesop-fables", "ch-9"): (185, 4, "Simple Past + Direct Speech + should/must: Petani & istrinya berdiskusi penuh serakah (\"There must be gold inside!\"), lalu menyesal."),
        ("aesop-fables", "ch-10"): (195, 4, "Simple Past + Direct Speech + Comparative: Angin Utara & Matahari berdebat siapa yang lebih kuat, dialog pengembara yang kedinginan lalu kepanasan."),
        ("aesop-fables", "ch-11"): (195, 4, "Simple Past + Modal (can/should) + Direct Speech: Rapat tikus, tikus muda mengusulkan lonceng, tikus tua bertanya tajam (\"Who will put the bell on the cat?\")."),
        ("aesop-fables", "ch-12"): (185, 4, "Simple Past + Direct Speech + Flattery: Rubah memuji suara gagak (\"Your feathers are beautiful! Can you sing?\"), gagak tertipu dan keju jatuh."),
        ("aesop-fables", "ch-13"): (185, 3, "Simple Past + Future (will) + Monolog langsung: Gadis pemerah susu melamun sambil berjalan (\"I will buy eggs, then a new dress!\"), ember jatuh."),
        ("aesop-fables", "ch-14"): (190, 4, "Simple Past + Direct Speech + Imperative: Ayah meminta anak-anaknya mematahkan seikat ranting (\"Try to break this bundle!\"), lalu memberi pelajaran persatuan."),
        ("aesop-fables", "ch-15"): (185, 3, "Simple Past + when/because + Direct Speech: Serigala menyamar (\"Now the sheep will trust me!\"), lalu penggembala tertipu dan menangkapnya."),
        ("aesop-fables", "ch-16"): (195, 4, "Simple Past + Direct Speech + Politeness: Rubah mengundang bangau makan dari piring datar, bangau membalas mengundang rubah makan dari kendi tinggi."),
        ("aesop-fables", "ch-17"): (190, 4, "Simple Past + Direct Speech: Katak berdoa kepada Jupiter (\"Give us a king!\"), mengeluh soal kayu gelondongan, lalu takut pada bangau."),
        ("aesop-fables", "ch-18"): (195, 4, "Simple Past + Direct Speech: Dua musafir bertemu beruang, satu memanjat pohon, satu pura-pura mati; dialog bertanya apa yang dibisikkan beruang."),
        ("aesop-fables", "ch-19"): (185, 4, "Simple Past + Direct Speech: Merak mengeluh kepada Juno soal suaranya (\"Why can't I sing like the nightingale?\"), Juno menasihati."),
        ("aesop-fables", "ch-20"): (185, 3, "Simple Past + Direct Speech: Keledai memakai kulit singa (\"Everyone is afraid of me!\"), lalu ketahuan saat meringkik dan petani memukulnya."),
        ("a2-peter-rabbit", "ch-1"): (230, 5, "Simple Past + Direct Speech + Warning (must not): Ibu Kelinci berpesan jangan ke kebun Tuan McGregor, Peter bertemu Tuan McGregor (\"Stop, thief!\"), dan kembali ke rumah."),
        ("a2-peter-rabbit", "ch-2"): (220, 5, "Simple Past + Direct Speech: Benjamin mengajak Peter mengambil pakaian yang hilang, ketahuan kucing, dan diselamatkan Ayah Benjamin."),
        ("a2-peter-rabbit", "ch-3"): (225, 5, "Simple Past + Direct Speech + Politeness: Jemima ingin mengerami telur sendiri, bertemu rubah sopan palsu, lalu diselamatkan anjing Kep."),
        ("a2-peter-rabbit", "ch-4"): (215, 5, "Simple Past + Direct Speech + Questions: Lucie mencari saputangan yang hilang, bertemu Ny. Tiggy-Winkle si landak tukang cuci yang ramah."),
    }

    r_idx = 4
    for bid in ("aesop-fables", "a2-peter-rabbit"):
        meta = json.loads((ROOT / "public" / "data" / "books" / bid / "meta.json").read_text(encoding="utf-8"))
        for ch in meta["chapters"]:
            cid = ch["id"]
            tgt, dialogs, plan = a2_scenes[(bid, cid)]
            ws.append([bid, cid, ch["title"], ch["wordCount"], tgt, dialogs, plan])
            r_idx += 1

    style_table(ws, 3, r_idx - 1, 7, [18, 10, 34, 15, 16, 20, 62])
    for r in range(4, r_idx):
        for c in (4, 5, 6):
            ws.cell(row=r, column=c).alignment = Alignment(horizontal="right", vertical="center")
    ws.freeze_panes = "D4"


def build_sheet4_b1_b2_plan(wb: openpyxl.Workbook):
    ws = wb.create_sheet("Rencana B1 & B2")
    ws["A1"] = "Rencana Kurikulum Grammar, Kosakata & Evaluasi — Level B1 dan B2"
    ws["A1"].font = TITLE_FONT
    ws.merge_cells("A1:F1")
    ws.row_dimensions[1].height = 28

    ws.append([""])
    headers = [
        "Level",
        "ID Buku",
        "Judul Buku",
        "Jumlah Bab",
        "Target Fokus Grammar Utama",
        "Fokus Kosakata & Evaluasi Mini-Quiz",
    ]
    ws.append(headers)

    rows = [
        [
            "B1",
            "alice-wonderland",
            "Alice's Adventures in Wonderland (Complete 12 Chapters)",
            12,
            "• Dialog penuh & interjeksi ekspresif\n• Past Continuous vs Simple Past\n• Modal (could, would, might) & kalimat tanya bertingkat",
            "Wordplay, phrasal verbs, kata sifat suasana; Mini-Quiz menguji pemahaman alur & makna kontekstual.",
        ],
        [
            "B1",
            "christmas-carol",
            "A Christmas Carol (Complete 5 Staves)",
            5,
            "• Present Perfect & Past Perfect dasar\n• Passive Voice sederhana–menengah\n• Perbandingan & deskripsi karakter",
            "Kosakata empati, tradisi, emosi; Mini-Quiz menguji sebab-akibat moral & perubahan karakter Scrooge.",
        ],
        [
            "B1",
            "wizard-of-oz",
            "The Wonderful Wizard of Oz (Complete 24 Chapters)",
            24,
            "• Relative clauses (who, which, that, where)\n• Sequence connectors (meanwhile, as soon as, until)\n• First & Second Conditional dalam dialog",
            "Kosakata petualangan, alam, kerja sama; Mini-Quiz menguji detail peristiwa tiap bab.",
        ],
        [
            "B2",
            "jekyll-hyde",
            "Dr. Jekyll and Mr. Hyde (Complete 10 Chapters)",
            10,
            "• Reported Speech bertingkat & kesaksian surat\n• Modal deduksi lampau (must have, could have)\n• Kalimat majemuk-kompleks & klausa partisipial",
            "Kosakata psikologis, hukum, misteri Victoria; Mini-Quiz menguji inferensi & bukti naratif.",
        ],
        [
            "B2",
            "call-of-the-wild",
            "The Call of the Wild (Complete 7 Chapters)",
            7,
            "• Klausa partisipial & aposisi deskriptif\n• Transisi waktu & aspek Past Perfect Continuous\n• Kalimat inversi untuk penekanan dramatis",
            "Kosakata alam liar, bertahan hidup, insting; Mini-Quiz menguji hubungan tema & transformasi tokoh.",
        ],
        [
            "B2",
            "o-henry-stories",
            "The Gift of the Magi & Other Stories (10 Complete Stories)",
            10,
            "• Ironi situasional & dialog cepat (elipsis/idiom)\n• Mixed & Third Conditionals\n• Nuansa register percakapan urban vs narator",
            "Idiom, collocations, humor & twist ending; Mini-Quiz menguji pemahaman ironi & makna tersirat.",
        ],
        [
            "B2",
            "telltale-heart",
            "The Tell-Tale Heart and Other Stories (14 Complete Stories)",
            14,
            "• Monolog batin & free indirect speech\n• Inversi sastra & kalimat periodik panjang\n• Passive impersonal & gaya retoris",
            "Kosakata gotik, ketegangan, persepsi; Mini-Quiz menguji sudut pandang narator & analisis teks.",
        ],
    ]

    for r in rows:
        ws.append(r)

    style_table(ws, 3, 3 + len(rows), 6, [10, 20, 40, 13, 44, 46])
    for r in range(4, 4 + len(rows)):
        ws.cell(row=r, column=4).alignment = Alignment(horizontal="right", vertical="center")
    ws.freeze_panes = "D4"


def main():
    wb = openpyxl.Workbook()
    build_sheet1_grammar(wb)
    build_sheet2_audit(wb)
    build_sheet3_a2_plan(wb)
    build_sheet4_b1_b2_plan(wb)
    wb.save(OUT_XLSX)
    print(f"Saved {OUT_XLSX}")


if __name__ == "__main__":
    main()
