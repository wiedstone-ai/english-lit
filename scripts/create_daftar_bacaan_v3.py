from pathlib import Path
import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
OUT_XLSX = ROOT / "daftar_bacaan_bertingkat_v3.xlsx"

HEADER_FILL = PatternFill("solid", fgColor="1E293B")
TITLE_FONT = Font(name="Calibri", size=14, bold=True, color="0F172A")
SUBTITLE_FONT = Font(name="Calibri", size=10, italic=True, color="475569")
HEADER_FONT = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
BOLD_FONT = Font(name="Calibri", size=10, bold=True, color="0F172A")
BODY_FONT = Font(name="Calibri", size=10, color="1E293B")

LIVE_FILL = PatternFill("solid", fgColor="DCFCE7")
PLAN_FILL = PatternFill("solid", fgColor="FEF9C3")
ALT_FILL = PatternFill("solid", fgColor="F8FAFC")

THIN_BORDER = Border(
    left=Side(style="thin", color="CBD5E1"),
    right=Side(style="thin", color="CBD5E1"),
    top=Side(style="thin", color="CBD5E1"),
    bottom=Side(style="thin", color="CBD5E1"),
)


def style_sheet(ws, header_row: int, end_row: int, num_cols: int, widths: list[int], status_col: int | None = None, right_cols: tuple[int, ...] = ()):
    for idx, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(idx)].width = w
    for r in range(header_row, end_row + 1):
        for c in range(1, num_cols + 1):
            cell = ws.cell(row=r, column=c)
            cell.border = THIN_BORDER
            if r == header_row:
                cell.fill = HEADER_FILL
                cell.font = HEADER_FONT
                cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            else:
                cell.font = BOLD_FONT if c in (1, status_col) else BODY_FONT
                if c in right_cols:
                    cell.alignment = Alignment(horizontal="right", vertical="top", wrap_text=True)
                elif c == 1 or c == status_col:
                    cell.alignment = Alignment(horizontal="center", vertical="top", wrap_text=True)
                else:
                    cell.alignment = Alignment(vertical="top", wrap_text=True)
                if status_col and c == status_col:
                    val = str(cell.value or "")
                    if "Sudah Live" in val:
                        cell.fill = LIVE_FILL
                    elif "Usulan v3" in val:
                        cell.fill = PLAN_FILL
                elif r % 2 == 1:
                    cell.fill = ALT_FILL
        ws.row_dimensions[r].height = 28 if r == header_row else None


def build_graded_sheet(wb: openpyxl.Workbook):
    ws = wb.create_sheet("Graded Readers (A1-B2)")
    ws["A1"] = "Daftar Bacaan Bertingkat (Graded Readers: Level A1, A2, B1, B2) — Versi 3 (Komprehensif)"
    ws["A1"].font = TITLE_FONT
    ws["A2"] = "Mencakup koleksi yang sudah live di website maupun usulan judul baru (100% Public Domain) lengkap dengan progresi grammar dan ilustrasi."
    ws["A2"].font = SUBTITLE_FONT
    ws.merge_cells("A1:L1")
    ws.merge_cells("A2:L2")
    ws.append([""])

    headers = [
        "No", "Status", "Level CEFR", "Perkiraan TOEFL iBT", "Perkiraan TOEFL ITP",
        "Judul Bacaan", "Penulis", "Sumber / Tahun", "Perkiraan Halaman",
        "Perkiraan Waktu Selesai", "Fokus Grammar & Struktur", "Fokus Kosakata & Ilustrasi"
    ]
    ws.append(headers)

    rows = [
        # A1
        ("Sudah Live", "A1", "< 20", "< 337", "Simple Classic Folk Tales (Complete 6 Tales)", "Traditional / Brothers Grimm", "Folklore Collection", 30, "1 - 1.5 jam", "Present Simple, kalimat tunggal 5-9 kata, TANPA kalimat langsung, modal can/can't.", "300-500 kata dasar konkret; terjemahan ID; ilustrasi buku anak klasik."),
        ("Sudah Live", "A1", "< 20", "< 337", "The Ugly Duckling & Simple Tales (Complete 5 Tales)", "Hans Christian Andersen", "Andersen Fairy Tales (1835-1844)", 35, "1.5 jam", "Present Simple, kalimat tunggal 5-9 kata, TANPA kalimat langsung.", "Kosakata emosi & alam dasar; terjemahan ID; ilustrasi dongeng klasik."),
        ("Usulan v3", "A1", "< 20", "< 337", "Simple Everyday Stories for Beginners (8 Stories)", "Original / Graded Adaptation", "Everyday Life Series", 28, "1 - 1.5 jam", "Present Simple, subjek I/you/he/she/they, preposisi tempat (in, on, at).", "Kosakata keluarga, rumah, sekolah, makanan; terjemahan ID; ilustrasi kartun tangan."),
        ("Usulan v3", "A1", "< 20", "< 337", "First Animal Stories (6 Short Tales)", "Beatrix Potter / Traditional", "Early Reader Adaptation", 26, "1 jam", "Present Simple, kata sifat dasar (big, small, fast, kind), tanpa dialog kutip.", "Nama hewan, warna, angka, & kata kerja sehari-hari; terjemahan ID."),
        ("Usulan v3", "A1", "< 20", "< 337", "Grimm's Shortest Tales for Beginners (6 Tales)", "Brothers Grimm", "Grimm's Fairy Tales (1812)", 32, "1.5 jam", "Present Simple konsisten, konektor dasar (and, then, but).", "Kosakata hutan, keluarga, pekerjaan sederhana; terjemahan ID."),
        # A2
        ("Sudah Live", "A2", "32 - 41", "380 - 459", "Aesop's Fables (Complete 20 Fables)", "Aesop", "The Aesop for Children (Milo Winter)", 75, "3 - 4 jam", "Simple Past + Future (will), MULAI ada kalimat langsung (\"...\"), because/so/when, First Conditional.", "600-1.000 kata moral & alam; terjemahan ID; 20 ilustrasi cat air klasik."),
        ("Sudah Live", "A2", "32 - 41", "380 - 459", "The Tale of Peter Rabbit & Friends (Complete 4 Stories)", "Beatrix Potter", "Beatrix Potter (1902-1905)", 50, "2 - 2.5 jam", "Simple Past, dialog langsung antar tokoh, modal (must not, can, could), keterangan waktu.", "Kosakata taman, hewan, pakaian, perasaan; terjemahan ID; lukisan Beatrix Potter."),
        ("Usulan v3", "A2", "32 - 41", "380 - 459", "Tales from the Arabian Nights (A2 Retold - 6 Tales)", "Traditional / Andrew Lang", "Arabian Nights (1898)", 65, "2.5 - 3 jam", "Simple Past + dialog langsung (asked, replied), kata hubung after/before/suddenly.", "Kosakata petualangan, pasar, kapal, keajaiban; terjemahan ID; ilustrasi klasik."),
        ("Usulan v3", "A2", "32 - 41", "380 - 459", "Perrault's Classic Fairy Tales (A2 - 6 Tales)", "Charles Perrault", "Histoires du temps passé (1697)", 60, "2.5 jam", "Simple Past, kalimat langsung dengan saran/peringatan (should/must), perbandingan (bigger, faster).", "Cinderella, Puss in Boots, Sleeping Beauty; terjemahan ID; ilustrasi Gustave Doré/Walter Crane."),
        ("Usulan v3", "A2", "32 - 41", "380 - 459", "Beatrix Potter Collection Vol. 2 (Squirrel Nutkin, Tom Kitten, Jeremy Fisher, Two Bad Mice)", "Beatrix Potter", "Beatrix Potter (1903-1907)", 55, "2 - 2.5 jam", "Simple Past + dialog langsung penuh ekspresi, First Conditional sederhana.", "Kosakata alam pedesaan Inggris & perilaku hewan; lukisan asli Beatrix Potter."),
        ("Usulan v3", "A2", "32 - 41", "380 - 459", "Robin Hood: Simple Adventures (A2 - 6 Episodes)", "Howard Pyle / Traditional", "Merry Adventures of Robin Hood (1883)", 70, "3 jam", "Simple Past, dialog langsung & perintah sopan, because/so/when.", "Kosakata hutan Sherwood, keadilan, memanah, persahabatan; ilustrasi Howard Pyle."),
        # B1
        ("Sudah Live", "B1", "42 - 71", "460 - 542", "Alice's Adventures in Wonderland (Complete 12 Chapters)", "Lewis Carroll", "Macmillan (1865)", 110, "5 - 6 jam", "Dialog penuh, Past Continuous vs Simple Past, modal (could, would, might), wordplay.", "1.500-2.500 kata imajinasi & logika; 12 ilustrasi John Tenniel."),
        ("Sudah Live", "B1", "42 - 71", "460 - 542", "A Christmas Carol (Complete 5 Staves)", "Charles Dickens", "Chapman & Hall (1843)", 115, "5 - 6 jam", "Present/Past Perfect dasar, Passive Voice, deskripsi karakter & dialog kaya.", "Kosakata empati, musim dingin, tradisi Victoria; ilustrasi John Leech & Arthur Rackham."),
        ("Sudah Live", "B1", "42 - 71", "460 - 542", "The Wonderful Wizard of Oz (Complete 24 Chapters)", "L. Frank Baum", "George M. Hill (1900)", 155, "7 - 8 jam", "Relative clauses (who, which, that), sequence connectors, Second Conditional.", "Kosakata perjalanan, persahabatan, keberanian; 24 ilustrasi W. W. Denslow."),
        ("Usulan v3", "B1", "42 - 71", "460 - 542", "The Jungle Book (Mowgli Stories)", "Rudyard Kipling", "Macmillan (1894)", 140, "6 - 7 jam", "Reported speech, Past Continuous, kalimat kompleks dengan although/while/until.", "Kosakata hutan tropis, hukum alam, kepemimpinan; ilustrasi John Lockwood Kipling."),
        ("Usulan v3", "B1", "42 - 71", "460 - 542", "Treasure Island (Complete)", "Robert Louis Stevenson", "Cassell (1883)", 190, "8 - 10 jam", "Dialog pelaut, Past Perfect, phrasal verbs petualangan, modal kewajiban.", "Kosakata pelayaran, peta harta karun, keberanian; ilustrasi N. C. Wyeth / Walter Paget."),
        ("Usulan v3", "B1", "42 - 71", "460 - 542", "The Secret Garden (Complete)", "Frances Hodgson Burnett", "Frederick A. Stokes (1911)", 210, "9 - 11 jam", "Past Continuous & Perfect, deskripsi emosi, reported speech & perubahan sikap.", "Kosakata botani, taman, penyembuhan, persahabatan; ilustrasi Maria Louise Kirk."),
        ("Usulan v3", "B1", "42 - 71", "460 - 542", "Black Beauty (Complete)", "Anna Sewell", "Jarrold & Sons (1877)", 175, "8 - 9 jam", "Narasi orang pertama (I), Passive Voice, ekspresi empati & kebiasaan lampau (used to).", "Kosakata hewan, transportasi abad ke-19, kebaikan hati; ilustrasi Cecil Aldin."),
        ("Usulan v3", "B1", "42 - 71", "460 - 542", "The Wind in the Willows (Complete)", "Kenneth Grahame", "Methuen (1908)", 180, "8 - 9 jam", "Dialog humoris, kalimat deskriptif menengah, phrasal verbs & konektor.", "Kosakata sungai, alam pedesaan, persahabatan; ilustrasi Paul Bransom / E. H. Shepard."),
        ("Usulan v3", "B1", "42 - 71", "460 - 542", "Heidi (Complete)", "Johanna Spyri", "1881 (English Public Domain)", 200, "9 - 10 jam", "Simple Past & Past Continuous, kalimat pengandaian tipe 2, dialog keluarga.", "Kosakata pegunungan Alpen, alam, keramahan; ilustrasi Jessie Willcox Smith."),
        ("Usulan v3", "B1", "42 - 71", "460 - 542", "Anne of Green Gables (Complete)", "L. M. Montgomery", "L. C. Page (1908)", 240, "10 - 12 jam", "Dialog ekspresif panjang, relative clauses, variasi kata sifat & adverbia.", "Kosakata pendidikan, imajinasi, kehidupan desa Kanada; ilustrasi M. A. & W. A. Claus."),
        ("Usulan v3", "B1", "42 - 71", "460 - 542", "The Adventures of Pinocchio (Complete)", "Carlo Collodi", "1883 (English Public Domain)", 150, "6 - 7 jam", "Dialog sebab-akibat, imperative & modal nasihat (ought to, should), reported speech.", "Kosakata kejujuran, kerja keras, petualangan; ilustrasi Charles Folkard."),
        ("Usulan v3", "B1", "42 - 71", "460 - 542", "Peter Pan (Peter and Wendy)", "J. M. Barrie", "Hodder & Stoughton (1911)", 160, "7 - 8 jam", "Narasi imajinatif, Second Conditional, dialog cepat antar anak.", "Kosakata masa kecil, terbang, Neverland; ilustrasi F. D. Bedford."),
        ("Usulan v3", "B1", "42 - 71", "460 - 542", "The Adventures of Tom Sawyer (Complete)", "Mark Twain", "American Publishing (1876)", 210, "9 - 11 jam", "Dialog sehari-hari Amerika abad ke-19, used to, Past Perfect, humor naratif.", "Kosakata masa remaja, sungai Mississippi, kenakalan & keberanian; ilustrasi True Williams."),
        # B2
        ("Sudah Live", "B2", "72 - 94", "543 - 626", "Dr. Jekyll and Mr. Hyde (Complete 10 Chapters)", "Robert Louis Stevenson", "Longmans, Green (1886)", 105, "5 - 6 jam", "Reported speech bertingkat, modal deduksi lampau (must have, could have), kalimat majemuk-kompleks.", "3.000-5.000 kata psikologi, hukum, misteri Victoria; ilustrasi C. R. Macauley."),
        ("Sudah Live", "B2", "72 - 94", "543 - 626", "The Call of the Wild (Complete 7 Chapters)", "Jack London", "Macmillan (1903)", 130, "6 - 7 jam", "Klausa partisipial, aposisi deskriptif, Past Perfect Continuous, inversi dramatis.", "Kosakata alam liar Yukon, insting, ketahanan; ilustrasi Philip R. Goodwin."),
        ("Sudah Live", "B2", "72 - 94", "543 - 626", "The Gift of the Magi & Other Stories (10 Stories)", "O. Henry", "The Four Million (1906)", 120, "5 - 6 jam", "Ironi situasional, dialog cepat dengan idiom/elipsis, Third & Mixed Conditionals.", "Kosakata kehidupan urban New York, ironi, collocations; ilustrasi klasik."),
        ("Sudah Live", "B2", "72 - 94", "543 - 626", "The Tell-Tale Heart and Other Stories (14 Stories)", "Edgar Allan Poe", "Complete Tales (1835-1849)", 350, "15 - 18 jam", "Monolog batin (interior monologue), inversi sastra, kalimat periodik panjang, passive impersonal.", "Kosakata gotik, ketegangan, analisis psikologis; ilustrasi Harry Clarke / Odilon Redon."),
        ("Usulan v3", "B2", "72 - 94", "543 - 626", "The Adventures of Sherlock Holmes (12 Stories)", "Arthur Conan Doyle", "George Newnes (1892)", 260, "12 - 14 jam", "Modal deduksi (must have, can't have), reported speech kesaksian, klausa syarat campuran.", "Kosakata investigasi, logika deduktif, London Victoria; ilustrasi Sidney Paget."),
        ("Usulan v3", "B2", "72 - 94", "543 - 626", "The Hound of the Baskervilles (Complete)", "Arthur Conan Doyle", "George Newnes (1902)", 180, "8 - 9 jam", "Kalimat kompleks atmosferik, passive bertingkat, modal spekulasi.", "Kosakata misteri, rawa Dartmoor, bukti forensik; ilustrasi Sidney Paget."),
        ("Usulan v3", "B2", "72 - 94", "543 - 626", "The Time Machine (Complete)", "H. G. Wells", "William Heinemann (1895)", 100, "4.5 - 5.5 jam", "Bahasa ilmiah-spekulatif, Past Perfect Continuous, klausa partisipial & perbandingan abstrak.", "Kosakata sains fiksi, evolusi, waktu, distopia; ilustrasi klasik."),
        ("Usulan v3", "B2", "72 - 94", "543 - 626", "The War of the Worlds (Complete)", "H. G. Wells", "William Heinemann (1898)", 175, "8 - 9 jam", "Narasi jurnalistik dramatis, inversi, modal ketakutan & deduksi.", "Kosakata astronomi, militer, kepanikan massa; ilustrasi Henrique Alvim Corrêa."),
        ("Usulan v3", "B2", "72 - 94", "543 - 626", "Around the World in 80 Days (Complete)", "Jules Verne", "1872 (English Public Domain)", 195, "9 - 10 jam", "Kalimat kompleks kronologis, Third Conditional, kosakata geografi & jadwal.", "Kosakata transportasi global, budaya dunia, ketepatan waktu; ilustrasi Alphonse de Neuville."),
        ("Usulan v3", "B2", "72 - 94", "543 - 626", "Twenty Thousand Leagues Under the Seas (Complete)", "Jules Verne", "1870 (English Public Domain)", 280, "13 - 15 jam", "Deskripsi teknis & ilmiah, passive voice, klausa relatif panjang.", "Kosakata kelautan, biologi laut, teknologi kapal selam; ilustrasi Neuville & Riou."),
        ("Usulan v3", "B2", "72 - 94", "543 - 626", "The Picture of Dorian Gray (Complete)", "Oscar Wilde", "Ward, Lock (1891)", 200, "9 - 11 jam", "Aforisme, paradoks, dialog filosofis cerdas, free indirect speech.", "Kosakata estetika, seni, moralitas, masyarakat London; ilustrasi Henry Keen."),
        ("Usulan v3", "B2", "72 - 94", "543 - 626", "Little Women (Complete)", "Louisa May Alcott", "Roberts Brothers (1868)", 320, "15 - 17 jam", "Dialog keluarga multi-karakter, variasi tenses naratif, idiom abad ke-19.", "Kosakata keluarga, sastra, kemandirian perempuan; ilustrasi Jessie Willcox Smith."),
        ("Usulan v3", "B2", "72 - 94", "543 - 626", "Dracula (Complete Epistolary Novel)", "Bram Stoker", "Archibald Constable (1897)", 340, "16 - 18 jam", "Format surat & buku harian (epistolary), register formal vs emosional, modal deduksi.", "Kosakata gotik, medis, perjalanan Eropa Timur; ilustrasi klasik."),
        ("Usulan v3", "B2", "72 - 94", "543 - 626", "The Great Gatsby (Complete)", "F. Scott Fitzgerald", "Scribner's (1925 - Public Domain)", 165, "7 - 8.5 jam", "Metafora puitis, retrospeksi (Past Perfect), free indirect discourse, ironi sosial.", "Kosakata era Jazz, kelas sosial, ambisi & ilusi; ilustrasi klasik."),
    ]

    for idx, row in enumerate(rows, start=1):
        ws.append([idx, *row])

    end_row = 4 + len(rows)
    style_sheet(ws, 4, end_row, 12, [6, 13, 11, 17, 17, 40, 26, 28, 15, 18, 42, 42], status_col=2, right_cols=(9,))
    ws.freeze_panes = "C5"
    return end_row


def build_unabridged_fiction_sheet(wb: openpyxl.Workbook):
    ws = wb.create_sheet("Unabridged Fiction")
    ws["A1"] = "Koleksi Unabridged Fiction (Novel, Cerpen, Epik & Drama Klasik Utuh) — Versi 3"
    ws["A1"].font = TITLE_FONT
    ws["A2"] = "Seluruh karya di bawah ini 100% Public Domain (teks asli utuh tanpa penyederhanaan) untuk halaman Unabridged Fiction."
    ws["A2"].font = SUBTITLE_FONT
    ws.merge_cells("A1:K1")
    ws.merge_cells("A2:K2")
    ws.append([""])

    headers = [
        "No", "Status", "Sub-Genre", "Judul Bacaan (Unabridged)", "Penulis", "Tahun / Era",
        "Level CEFR", "Perkiraan TOEFL iBT", "Perkiraan Halaman", "Perkiraan Waktu Selesai",
        "Nilai Sastra & Fokus Kosakata"
    ]
    ws.append(headers)

    rows = [
        # Sudah Live (9 karya)
        ("Sudah Live", "Novel Gotik / Sci-Fi", "Frankenstein; or, The Modern Prometheus", "Mary Shelley", "1818", "C1", "95 - 110", 240, "12 - 14 jam", "Kosakata sains awal, etika penciptaan, emosi romantik & narasi berbingkai."),
        ("Sudah Live", "Epik Klasik", "The Odyssey", "Homer (trans. Samuel Butler)", "Abad ke-8 SM", "B2 - C1", "85 - 105", 350, "18 - 22 jam", "Kosakata epik, mitologi Yunani, pelayaran, ketahanan & kepulangan."),
        ("Sudah Live", "Epik Klasik", "The Iliad", "Homer (trans. Samuel Butler)", "Abad ke-8 SM", "C1", "95 - 112", 420, "22 - 26 jam", "Kosakata kepahlawanan, perang Troya, kehormatan, & takdir."),
        ("Sudah Live", "Puisi Epik", "The Divine Comedy", "Dante Alighieri (trans. Longfellow)", "1320", "C1 - C2", "105 - 120", 480, "28 - 34 jam", "Kosakata teologi, alegori moral, kosmologi abad pertengahan."),
        ("Sudah Live", "Drama Tragedi", "Hamlet", "William Shakespeare", "1600", "C1 - C2", "105 - 120", 140, "8 - 10 jam", "Bahasa Inggris Modern Awal, solilokui, ambiguitas moral & retorika."),
        ("Sudah Live", "Drama Tragedi", "Macbeth", "William Shakespeare", "1606", "C1 - C2", "105 - 120", 110, "6 - 8 jam", "Kosakata ambisi, rasa bersalah, ramalan & metafora gelap."),
        ("Sudah Live", "Satir Petualangan", "Gulliver's Travels", "Jonathan Swift", "1726", "B2 - C1", "85 - 105", 260, "13 - 15 jam", "Satir politik, kosakata pelayaran, ironi terhadap sifat manusia."),
        ("Sudah Live", "Novel Sosial / Romansa", "Pride and Prejudice", "Jane Austen", "1813", "C1", "95 - 110", 320, "15 - 18 jam", "Ironi sosial halus, dialog masyarakat kelas menengah Inggris, nuansa watak."),
        ("Sudah Live", "Novel / Cerpen Gotik", "The Tell-Tale Heart and Other Stories (Complete 14)", "Edgar Allan Poe", "1835 - 1849", "B2", "72 - 94", 350, "15 - 18 jam", "Psikologi gelap, misteri detektif awal, gaya kalimat periodik."),
        # Usulan v3
        ("Usulan v3", "Novel Gotik / Romansa", "Jane Eyre", "Charlotte Brontë", "1847", "C1", "95 - 110", 450, "22 - 25 jam", "Narasi orang pertama yang kuat, keadilan sosial, integritas moral."),
        ("Usulan v3", "Novel Gotik", "Wuthering Heights", "Emily Brontë", "1847", "C1", "95 - 115", 330, "16 - 19 jam", "Narasi berlapis, gairah & dendam, lanskap Yorkshire."),
        ("Usulan v3", "Novel Bildungsroman", "Great Expectations", "Charles Dickens", "1861", "C1", "95 - 110", 440, "21 - 24 jam", "Kritik kelas sosial Victoria, karakterisasi ikonik, ironi humoris."),
        ("Usulan v3", "Novel Sejarah", "A Tale of Two Cities", "Charles Dickens", "1859", "C1", "95 - 110", 360, "17 - 20 jam", "Revolusi Prancis, kontras retoris, pengorbanan & keadilan."),
        ("Usulan v3", "Novel Maritim / Epik", "Moby-Dick; or, The Whale", "Herman Melville", "1851", "C1 - C2", "105 - 120", 540, "28 - 34 jam", "Kosakata perkapalan & alam, alegori filosofis, gaya prosa alkitabiah."),
        ("Usulan v3", "Novel Psikologis", "Crime and Punishment", "Fyodor Dostoevsky (trans. Garnett)", "1866", "C1", "95 - 112", 520, "26 - 30 jam", "Dilema moral, psikologi rasa bersalah, dialog eksistensial."),
        ("Usulan v3", "Novel Filosofis", "The Brothers Karamazov", "Fyodor Dostoevsky (trans. Garnett)", "1880", "C1 - C2", "105 - 120", 720, "36 - 44 jam", "Debat iman, akal, kebebasan kehendak, & drama keluarga."),
        ("Usulan v3", "Novel Realis", "Anna Karenina", "Leo Tolstoy (trans. Garnett)", "1878", "C1", "95 - 112", 750, "38 - 45 jam", "Realisme sosial Rusia, keluarga, pertanian, & konflik batin."),
        ("Usulan v3", "Novel Pikareska", "Don Quixote", "Miguel de Cervantes (trans. Ormsby)", "1605 / 1615", "C1", "95 - 112", 780, "38 - 46 jam", "Satir kesatria, idealisme vs realitas, humor klasik Eropa."),
        ("Usulan v3", "Novel Petualangan", "The Count of Monte Cristo", "Alexandre Dumas", "1844", "B2 - C1", "85 - 105", 850, "40 - 48 jam", "Intrik politik Prancis, kesabaran, pembalasan & pengampunan."),
        ("Usulan v3", "Novel Sejarah / Sosial", "Les Misérables", "Victor Hugo (trans. Hapgood)", "1862", "C1", "95 - 115", 950, "45 - 55 jam", "Keadilan sosial, hukum vs belas kasihan, sejarah Paris."),
        ("Usulan v3", "Novel Simbolis", "The Scarlet Letter", "Nathaniel Hawthorne", "1850", "C1", "95 - 110", 230, "11 - 13 jam", "Dosa, kemunafikan Puritan, simbolisme moral Amerika awal."),
        ("Usulan v3", "Novel Sosial", "Emma", "Jane Austen", "1815", "C1", "95 - 110", 390, "18 - 22 jam", "Free indirect speech paling halus, kesalahpahaman sosial, ironi."),
        ("Usulan v3", "Novel Petualangan", "Robinson Crusoe", "Daniel Defoe", "1719", "B2 - C1", "85 - 100", 280, "13 - 15 jam", "Prosa jurnalistik awal, kemandirian di pulau terpencil, refleksi praktis."),
        ("Usulan v3", "Novella Modernis", "Heart of Darkness", "Joseph Conrad", "1899", "C1 - C2", "105 - 118", 110, "6 - 7.5 jam", "Ambiguitas moral kolonialisme, imaji gelap, kalimat berlapis."),
        ("Usulan v3", "Puisi Epik", "Paradise Lost", "John Milton", "1667", "C2", "110 - 120", 310, "18 - 22 jam", "Blank verse agung, inversi sintaksis Latinate, teologi puitis."),
        ("Usulan v3", "Drama Tragedi", "King Lear", "William Shakespeare", "1606", "C1 - C2", "105 - 120", 130, "7 - 9 jam", "Kekuasaan, kesetiaan keluarga, kegilaan & retorika tragedi."),
        ("Usulan v3", "Drama Tragedi", "Othello", "William Shakespeare", "1604", "C1 - C2", "105 - 120", 120, "7 - 8.5 jam", "Kecemburuan, manipulasi retoris, kehormatan & prasangka."),
        ("Usulan v3", "Drama Romansa", "The Tempest", "William Shakespeare", "1611", "C1 - C2", "105 - 118", 100, "5.5 - 7 jam", "Rekonsiliasi, seni & sihir, kekuasaan & pengampunan."),
        ("Usulan v3", "Cerpen Klasik", "Selected Short Stories of Anton Chekhov", "Anton Chekhov (trans. Garnett)", "1885 - 1903", "B2 - C1", "85 - 105", 260, "12 - 14 jam", "Realisme psikologis, subteks halus, potongan kehidupan sehari-hari."),
    ]

    for idx, row in enumerate(rows, start=1):
        ws.append([idx, *row])

    end_row = 4 + len(rows)
    style_sheet(ws, 4, end_row, 11, [6, 13, 22, 38, 30, 14, 11, 17, 15, 18, 48], status_col=2, right_cols=(9,))
    ws.freeze_panes = "C5"
    return end_row


def build_unabridged_nonfiction_sheet(wb: openpyxl.Workbook):
    ws = wb.create_sheet("Unabridged Non-Fiction")
    ws["A1"] = "Koleksi Unabridged Non-Fiction (Filsafat, Politik, Ekonomi, Sains, Sejarah & Esai) — Versi 3"
    ws["A1"].font = TITLE_FONT
    ws["A2"] = "Berbasis Great Books of the Western World, Harvard Classics, dan Lubbock's 100 (100% Public Domain)."
    ws["A2"].font = SUBTITLE_FONT
    ws.merge_cells("A1:K1")
    ws.merge_cells("A2:K2")
    ws.append([""])

    headers = [
        "No", "Status", "Disiplin Ilmu", "Judul Bacaan (Unabridged)", "Penulis", "Sumber Kanon",
        "Level CEFR", "Perkiraan TOEFL iBT", "Perkiraan Halaman", "Perkiraan Waktu Selesai",
        "Fokus Kosakata & Nilai Liberal Arts"
    ]
    ws.append(headers)

    rows = [
        # Sudah Live (19 karya)
        ("Sudah Live", "Filsafat", "Apology, Crito & Phaedo", "Plato (trans. Benjamin Jowett)", "Great Books / Harvard", "B2 - C1", "85 - 105", 130, "7 - 9 jam", "Kosakata dialog Sokrates, argumen hukum, moralitas, & keabadian jiwa."),
        ("Sudah Live", "Filsafat & Politik", "The Republic", "Plato (trans. Benjamin Jowett)", "Great Books / Lubbock", "C1", "95 - 110", 340, "18 - 22 jam", "Keadilan, negara ideal, alegori gua, filsafat pendidikan."),
        ("Sudah Live", "Etika", "Nicomachean Ethics", "Aristotle (trans. F. H. Peters)", "Great Books / Lubbock", "C1 - C2", "100 - 115", 280, "15 - 18 jam", "Kebajikan (virtue), kebahagiaan (eudaimonia), & moderasi."),
        ("Sudah Live", "Filsafat Stoik", "Meditations", "Marcus Aurelius (trans. George Long)", "Harvard Classics / Lubbock", "B2 - C1", "85 - 102", 140, "7 - 9 jam", "Disiplin diri, ketenangan batin, kewajiban & kefanaan."),
        ("Sudah Live", "Filsafat Stoik", "Discourses", "Epictetus (trans. George Long)", "Great Books / Harvard", "B2 - C1", "85 - 105", 240, "12 - 15 jam", "Dikotomi kendali, kebebasan batin, & etika praktis."),
        ("Sudah Live", "Teologi & Otobiografi", "Confessions", "Augustine of Hippo (trans. Pusey)", "Great Books / Harvard", "C1", "95 - 110", 300, "15 - 19 jam", "Introspeksi batin, filsafat waktu, & prosa retoris."),
        ("Sudah Live", "Epistemologi", "Discourse on Method & Meditations", "René Descartes", "Great Books / Harvard", "C1", "95 - 110", 140, "8 - 10 jam", "Keraguan metodis, rasionalisme, & penalaran deduktif."),
        ("Sudah Live", "Empirisme", "An Enquiry Concerning Human Understanding", "David Hume", "Harvard Classics / Lubbock", "C1 - C2", "100 - 115", 160, "9 - 11 jam", "Kausalitas, skeptisisme, empirisme & argumen analitis."),
        ("Sudah Live", "Esai", "Essays (Civil and Moral)", "Francis Bacon", "Harvard Classics / Lubbock", "C1", "95 - 112", 160, "9 - 11 jam", "Aforisme padat, kebijaksanaan praktis, kosakata klasik."),
        ("Sudah Live", "Esai", "Essays (Book I)", "Michel de Montaigne (trans. Cotton)", "Great Books / Harvard", "C1", "95 - 112", 260, "14 - 17 jam", "Humanisme Renaisans, refleksi diri, skeptisisme toleran."),
        ("Sudah Live", "Esai", "Essays & Self-Reliance", "Ralph Waldo Emerson", "Harvard Classics", "C1", "95 - 110", 200, "10 - 13 jam", "Transendentalisme, kemandirian pikiran, retorika puitis."),
        ("Sudah Live", "Filsafat Politik", "On Liberty", "John Stuart Mill", "Great Books / Harvard", "C1", "95 - 112", 140, "7 - 9 jam", "Kebebasan berpendapat, utilitarianisme, & batas kekuasaan negara."),
        ("Sudah Live", "Ilmu Politik", "The Prince", "Niccolò Machiavelli (trans. Marriott)", "Great Books / Harvard", "B2 - C1", "85 - 105", 110, "6 - 7.5 jam", "Realpolitik, kekuasaan negara, strategi kepemimpinan."),
        ("Sudah Live", "Filsafat Politik", "Two Treatises of Government", "John Locke", "Great Books / Lubbock", "C1", "95 - 112", 240, "12 - 15 jam", "Kontrak sosial, hak milik, kedaulatan rakyat."),
        ("Sudah Live", "Ekonomi", "The Wealth of Nations", "Adam Smith", "Great Books / Harvard", "C1 - C2", "100 - 115", 650, "34 - 42 jam", "Pembagian kerja, pasar bebas, ekonomi politik klasik."),
        ("Sudah Live", "Ilmu Politik", "The Federalist Papers", "Hamilton, Madison & Jay", "Great Books", "C1 - C2", "100 - 115", 450, "24 - 30 jam", "Konstitusionalisme, pemisahan kekuasaan, & argumen hukum."),
        ("Sudah Live", "Sains & Perjalanan", "The Voyage of the Beagle", "Charles Darwin", "Harvard Classics / Lubbock", "B2 - C1", "85 - 105", 420, "20 - 25 jam", "Observasi alam, geologi, keanekaragaman hayati Amerika Selatan."),
        ("Sudah Live", "Biologi Evolusi", "On the Origin of Species", "Charles Darwin", "Great Books / Harvard", "C1", "95 - 112", 420, "22 - 27 jam", "Seleksi alam, argumentasi ilmiah empiris, taksonomi."),
        ("Sudah Live", "Fisika & Matematika", "Dialogues Concerning Two New Sciences", "Galileo Galilei", "Great Books", "C1", "95 - 112", 260, "14 - 18 jam", "Mekanika klasik, kekuatan material, & metode eksperimental."),
        # Usulan v3
        ("Usulan v3", "Ilmu Politik", "Politics", "Aristotle (trans. Benjamin Jowett)", "Great Books", "C1", "95 - 112", 310, "16 - 20 jam", "Kewarganegaraan, bentuk pemerintahan, demokrasi vs oligarki."),
        ("Usulan v3", "Filsafat", "Symposium", "Plato (trans. Benjamin Jowett)", "Great Books", "B2 - C1", "85 - 105", 90, "5 - 6 jam", "Dialog tentang cinta, keindahan, & dialektika filosofis."),
        ("Usulan v3", "Filsafat Stoik", "Letters from a Stoic (Epistulae Morales)", "Seneca (trans. Gummere)", "Harvard Classics / Loeb", "B2 - C1", "85 - 105", 280, "14 - 17 jam", "Nasihat hidup praktis, manajemen waktu, persahabatan & ketenangan."),
        ("Usulan v3", "Filsafat Politik", "Leviathan", "Thomas Hobbes", "Great Books", "C1 - C2", "105 - 118", 480, "25 - 32 jam", "Keadaan alami manusia, kedaulatan negara, & kontrak sosial."),
        ("Usulan v3", "Filsafat Politik", "The Social Contract", "Jean-Jacques Rousseau (trans. Cole)", "Great Books", "C1", "95 - 112", 160, "8 - 10 jam", "Kehendak umum (general will), kebebasan sipil, & legitimasi hukum."),
        ("Usulan v3", "Etika Modern", "Fundamental Principles of the Metaphysic of Morals", "Immanuel Kant (trans. Abbott)", "Great Books / Harvard", "C1 - C2", "105 - 120", 110, "6.5 - 8.5 jam", "Imperatif kategoris, otonomi moral, & filsafat kewajiban."),
        ("Usulan v3", "Filsafat Kontinental", "Beyond Good and Evil", "Friedrich Nietzsche (trans. Zimmern)", "Modern Canon", "C1 - C2", "105 - 120", 210, "11 - 14 jam", "Kritik moralitas tradisional, perspektivisme, & gaya aforistik."),
        ("Usulan v3", "Filsafat Timur", "Tao Te Ching", "Laozi (trans. James Legge)", "Sacred Books of the East", "B2 - C1", "85 - 105", 70, "4 - 5 jam", "Paradoks puitis, keselarasan alam (wu wei), & kepemimpinan lembut."),
        ("Usulan v3", "Filsafat Timur", "The Analects", "Confucius (trans. James Legge)", "Harvard Classics / Lubbock", "B2 - C1", "85 - 105", 130, "7 - 9 jam", "Etika sosial, kesalehan, pendidikan moral, & tata kelola bijak."),
        ("Usulan v3", "Strategi", "The Art of War", "Sun Tzu (trans. Lionel Giles)", "World Classic", "B2", "75 - 95", 75, "3.5 - 4.5 jam", "Strategi, perencanaan, kepemimpinan, & psikologi konflik."),
        ("Usulan v3", "Sosiologi Politik", "Democracy in America", "Alexis de Tocqueville", "Great Books", "C1", "95 - 112", 580, "30 - 36 jam", "Kesetaraan sosial, masyarakat sipil, & dinamika demokrasi."),
        ("Usulan v3", "Hak Asasi & Esai", "A Vindication of the Rights of Woman", "Mary Wollstonecraft", "Feminist & Liberal Canon", "C1", "95 - 112", 220, "11 - 14 jam", "Pendidikan rasional, kesetaraan hak, & kritik sosial abad ke-18."),
        ("Usulan v3", "Sejarah Klasik", "The Histories", "Herodotus (trans. George Rawlinson)", "Great Books / Lubbock", "C1", "95 - 110", 620, "32 - 38 jam", "Historiografi awal, budaya kuno, Perang Yunani-Persia."),
        ("Usulan v3", "Sejarah Klasik", "History of the Peloponnesian War", "Thucydides (trans. Richard Crawley)", "Great Books / Lubbock", "C1 - C2", "100 - 115", 520, "28 - 34 jam", "Analisis kekuasaan, pidato politik (Pericles), & realisme sejarah."),
        ("Usulan v3", "Otobiografi", "The Autobiography of Benjamin Franklin", "Benjamin Franklin", "Harvard Classics", "B2 - C1", "82 - 100", 170, "8 - 10 jam", "Etos kerja, pembentukan karakter, inovasi, & sejarah Amerika."),
        ("Usulan v3", "Otobiografi & HAM", "Narrative of the Life of Frederick Douglass", "Frederick Douglass", "American Canon", "B2 - C1", "82 - 100", 120, "5.5 - 7 jam", "Kekuatan literasi, kebebasan, retorika abolisionis yang menggugah."),
        ("Usulan v3", "Otobiografi", "Up from Slavery", "Booker T. Washington", "American Canon", "B2", "75 - 92", 210, "9 - 11 jam", "Pendidikan vokasi, ketekunan, & kepemimpinan komunitas."),
        ("Usulan v3", "Esai & Alam", "Walden; or, Life in the Woods", "Henry David Thoreau", "Harvard Classics", "C1", "95 - 112", 280, "14 - 17 jam", "Kesederhanaan hidup, ekologi, & kritik konsumerisme."),
        ("Usulan v3", "Sains Populer Klasik", "The Chemical History of a Candle", "Michael Faraday", "Harvard Classics", "B2", "75 - 92", 110, "5 - 6.5 jam", "Penjelasan kimia & pembakaran yang jernih dan memikat."),
        ("Usulan v3", "Fisika Klasik", "Relativity: The Special and General Theory", "Albert Einstein (trans. Lawson)", "1920 (Public Domain)", "C1", "95 - 110", 130, "7 - 9 jam", "Konsep ruang-waktu, relativitas, & analogi ilmiah populer."),
    ]

    for idx, row in enumerate(rows, start=1):
        ws.append([idx, *row])

    end_row = 4 + len(rows)
    style_sheet(ws, 4, end_row, 11, [6, 13, 22, 42, 32, 26, 11, 17, 15, 18, 48], status_col=2, right_cols=(9,))
    ws.freeze_panes = "C5"
    return end_row


def build_grammar_progression_sheet(wb: openpyxl.Workbook):
    ws = wb.create_sheet("Progresi Grammar v3 (A1-B2)")
    ws["A1"] = "Rencana Progresi Grammar Berjenjang Versi 3 (Level A1 hingga Level B2)"
    ws["A1"].font = TITLE_FONT
    ws["A2"] = "Acuan bertahap penyusunan, adaptasi, dan evaluasi bacaan serta mini-quiz dari pemula (A1) hingga menengah-lanjut (B2)."
    ws["A2"].font = SUBTITLE_FONT
    ws.merge_cells("A1:E1")
    ws.merge_cells("A2:E2")
    ws.append([""])

    ws.append([
        "Dimensi Tata Bahasa (Grammar)",
        "Level A1 (Beginner)",
        "Level A2 (Elementary)",
        "Level B1 (Intermediate)",
        "Level B2 (Upper-Intermediate)",
    ])

    rows = [
        (
            "1. Kalimat Langsung & Tak Langsung\n(Direct / Reported Speech)",
            "TIDAK ADA kalimat langsung.\n• 100% narasi tidak langsung tanpa tanda kutip dialog.\n• Contoh: Mother tells her to stay on the path.",
            "MULAI diperkenalkan kalimat langsung sederhana.\n• Pola: X said, \"...\" / \"...,\" asked Y.\n• 3–5 dialog pendek per bab.\n• Contoh: \"If you help me, I will help you!\" said the Mouse.",
            "Dialog penuh & reported speech dasar.\n• Variasi reporting verbs: replied, whispered, exclaimed, wondered.\n• Contoh: She asked him whether he had seen the white rabbit.",
            "Dialog kompleks, reported speech bertingkat & monolog batin.\n• Backshift penuh, free indirect speech, pertanyaan tak langsung.\n• Contoh: He wondered if Jekyll could truly have vanished without a trace.",
        ),
        (
            "2. Kala Waktu (Tenses & Aspect)",
            "Present Simple sebagai kala utama + Present Continuous dasar.\n• Contoh: Three little pigs leave home.",
            "Simple Past (regular & irregular) sebagai kala cerita + Future (will / going to) dalam dialog.\n• Contoh: The Hare dashed forward. \"I will win!\"",
            "Past Continuous (latar kejadian), Present Perfect (have/has + V3), Past Perfect dasar (had + V3).\n• Contoh: While Alice was falling, she noticed the shelves.",
            "Past Perfect Continuous, Future in the Past (would), nuansa aspek lengkap.\n• Contoh: Buck had been pulling the sled for days before the storm broke.",
        ),
        (
            "3. Struktur & Panjang Kalimat",
            "Kalimat tunggal sederhana (S-V-O / S-V-C).\n• 5–9 kata/kalimat, tanpa anak kalimat bertingkat.",
            "Kalimat majemuk setara (and, but, so, or) + klausa waktu/sebab dasar (when, because, before, after).\n• 8–14 kata/kalimat.",
            "Kalimat kompleks dengan relative clauses (who, which, that, where) & konjungsi (although, while, until, unless).\n• 12–20 kata/kalimat.",
            "Kalimat majemuk-kompleks bertingkat, klausa partisipial, aposisi, & inversi sastra.\n• 15–30+ kata/kalimat.\n• Contoh: Stepping out of the fog, Utterson knocked.",
        ),
        (
            "4. Modal Verbs",
            "Hanya can / can't untuk kemampuan dasar.\n• Contoh: Nobody can catch him.",
            "can, could, must, have to, should, may (izin, larangan, saran sederhana).\n• Contoh: You must not go into the garden!",
            "might, would, used to, ought to, need to (kebiasaan lampau, kemungkinan, kesopanan).\n• Contoh: Scrooge used to count every penny.",
            "Modal deduksi & penyesalan lampau (must have, might have, could have, should have + V3).\n• Contoh: He must have entered through the laboratory door.",
        ),
        (
            "5. Kalimat Pengandaian (Conditionals)",
            "Tidak ada.",
            "Zero & First Conditional sederhana dalam dialog.\n• Contoh: If you drop stones, the water will rise.",
            "Second Conditional (khayalan/saran).\n• Contoh: If I had a heart, I would be kinder.",
            "Third & Mixed Conditionals.\n• Contoh: If Della had kept her hair, Jim would have seen a different gift.",
        ),
        (
            "6. Kalimat Pasif (Passive Voice)",
            "Tidak ada (100% kalimat aktif).",
            "Pengenalan pasif sangat terbatas & idiomatis (was called, was made of).\n• Contoh: The soup was served in tall jars.",
            "Passive Voice lintas tense (Present, Past, Future, Modal passive).\n• Contoh: The Emerald City was built of green marble.",
            "Passive bertingkat & impersonal passive.\n• Contoh: It was rumored that the old house had been abandoned.",
        ),
        (
            "7. Kata Hubung (Connectors)",
            "and, then, but (dasar).",
            "first, next, soon, suddenly, because, so, when, after, finally.",
            "however, although, meanwhile, therefore, despite, as soon as, instead.",
            "nevertheless, consequently, whereas, moreover, albeit, on the contrary.",
        ),
        (
            "8. Gerund, Infinitive & Participles",
            "want to + V1 sangat dasar.\n• Contoh: They want to build houses.",
            "try to, decide to, start to, stop + V-ing.\n• Contoh: He tried to push the pitcher.",
            "verb + object + to-infinitive, gerund sebagai subjek.\n• Contoh: Walking through Oz taught Dorothy courage.",
            "Klausa partisipial aktif/pasif di awal/tengah kalimat.\n• Contoh: Haunted by the beating heart, the narrator confessed.",
        ),
        (
            "9. Perbandingan (Comparatives)",
            "Kata sifat dasar tanpa komparatif (big, small, fast).",
            "Komparatif & superlatif dasar (-er / more ... than, the -est).\n• Contoh: His bone looks bigger than mine!",
            "as ... as, too / enough, much / a lot + comparative.\n• Contoh: The lion was not as brave as he claimed.",
            "The more..., the more..., inversi komparatif & nuansa gaya.\n• Contoh: The louder the sound grew, the paler he became.",
        ),
        (
            "10. Target Panjang, Terjemahan & Quiz",
            "• 70–95 kata/bab\n• Terjemahan Indonesia penuh per paragraf\n• Mini-quiz kosakata & kalimat pendek (5–9 kata).",
            "• 170–240 kata/bab\n• Terjemahan Indonesia penuh per paragraf\n• Mini-quiz pemahaman dialog, tenses dasar & kosakata.",
            "• 1.500–6.000 kata/bab\n• Kamus klik-kata (tanpa terjemahan penuh)\n• Mini-quiz alur, reported speech & kosakata menengah.",
            "• 2.000–7.000+ kata/bab\n• Kamus klik-kata (tanpa terjemahan penuh)\n• Mini-quiz inferensi, gaya bahasa & kosakata lanjut.",
        ),
    ]

    for r in rows:
        ws.append(list(r))

    end_row = 4 + len(rows)
    style_sheet(ws, 4, end_row, 5, [30, 34, 38, 38, 40])
    a1_fill = PatternFill("solid", fgColor="ECFDF5")
    a2_fill = PatternFill("solid", fgColor="EFF6FF")
    b1_fill = PatternFill("solid", fgColor="FEF3C7")
    b2_fill = PatternFill("solid", fgColor="FCE7F3")
    ws.cell(row=4, column=2).fill = PatternFill("solid", fgColor="065F46")
    ws.cell(row=4, column=3).fill = PatternFill("solid", fgColor="1D4ED8")
    ws.cell(row=4, column=4).fill = PatternFill("solid", fgColor="B45309")
    ws.cell(row=4, column=5).fill = PatternFill("solid", fgColor="9D174D")
    for r in range(5, end_row + 1):
        ws.cell(row=r, column=2).fill = a1_fill
        ws.cell(row=r, column=3).fill = a2_fill
        ws.cell(row=r, column=4).fill = b1_fill
        ws.cell(row=r, column=5).fill = b2_fill
    ws.freeze_panes = "B5"


def build_panduan_sheet(wb: openpyxl.Workbook):
    ws = wb.create_sheet("Panduan Level & Grammar")
    ws["A1"] = "Panduan Konversi CEFR, TOEFL & Progresi Grammar (A1–C2)"
    ws["A1"].font = TITLE_FONT
    ws.merge_cells("A1:F1")
    ws.append([""])
    ws.append(["Level CEFR", "TOEFL iBT", "TOEFL ITP", "Aturan Kalimat Langsung", "Fokus Tata Bahasa Utama", "Karakteristik Kosakata & Terjemahan"])

    rows = [
        ("A1 (Beginner)", "< 20", "< 337", "TIDAK ADA kalimat langsung", "Present Simple, kalimat tunggal 5-9 kata, modal can/can't dasar.", "300-500 kata konkret; ada terjemahan Indonesia per paragraf; 70-95 kata/bab."),
        ("A2 (Elementary)", "32 - 41", "380 - 459", "MULAI diperkenalkan kalimat langsung sederhana (\"...\")", "Simple Past + Future (will), because/so/when, First Conditional, modal dasar.", "600-1.000 kata sehari-hari; terjemahan Indonesia per paragraf; 170-240 kata/bab."),
        ("B1 (Intermediate)", "42 - 71", "460 - 542", "Dialog penuh & reported speech dasar", "Past Continuous, Present/Past Perfect, relative clauses, Second Conditional, Passive.", "1.500-2.500 kata + phrasal verbs; kamus klik-kata (tanpa terjemahan penuh)."),
        ("B2 (Upper-Intermediate)", "72 - 94", "543 - 626", "Dialog kompleks, reported speech bertingkat & monolog batin", "Past Perfect Continuous, klausa partisipial, modal deduksi lampau, Third/Mixed Conditionals.", "3.000-5.000+ kata sastra, idiom & ironi; kamus klik-kata & mini-quiz analitis."),
        ("C1 (Advanced)", "95 - 114", "627 - 660", "Variasi retoris & sintaksis klasik penuh", "Kalimat periodik kompleks, inversi sastra, argumen filosofis/ilmiah utuh.", "Kosakata akademik, filosofis & sastra tinggi (teks asli unabridged)."),
        ("C2 (Mastery)", "115 - 120", "661 - 677", "Bahasa klasik abad ke-16 s.d. ke-19 tanpa adaptasi", "Blank verse, sintaksis Latinate, argumen metafisik & teknis mendalam.", "Penguasaan penuh teks kanonik Shakespeare, Milton, Kant, Hume, & Melville."),
    ]
    for r in rows:
        ws.append(list(r))

    style_sheet(ws, 3, 3 + len(rows), 6, [22, 14, 14, 34, 44, 48])
    ws.freeze_panes = "B4"


def build_dashboard_sheet(wb: openpyxl.Workbook, graded_end: int, fic_end: int, nonfic_end: int):
    ws = wb.active
    ws.title = "Ringkasan Koleksi (Dashboard)"
    ws["A1"] = "Dashboard Rencana Koleksi Bacaan Bertingkat & Unabridged — Versi 3"
    ws["A1"].font = TITLE_FONT
    ws["A2"] = "Rekap otomatis jumlah judul yang sudah live vs usulan penambahan baru (v3) di seluruh level dan kategori."
    ws["A2"].font = SUBTITLE_FONT
    ws.merge_cells("A1:F1")
    ws.merge_cells("A2:F2")
    ws.append([""])

    ws.append(["Kategori / Level", "Sudah Live", "Usulan Baru (v3)", "Total Judul", "Perkiraan Total Halaman", "Catatan Kurikulum"])

    cats = [
        ("Level A1 (Beginner)", f'=COUNTIFS(\'Graded Readers (A1-B2)\'!$B$5:$B${graded_end},"Sudah Live",\'Graded Readers (A1-B2)\'!$C$5:$C${graded_end},"A1")', f'=COUNTIFS(\'Graded Readers (A1-B2)\'!$B$5:$B${graded_end},"Usulan v3",\'Graded Readers (A1-B2)\'!$C$5:$C${graded_end},"A1")', "=B5+C5", f'=SUMIF(\'Graded Readers (A1-B2)\'!$C$5:$C${graded_end},"A1",\'Graded Readers (A1-B2)\'!$I$5:$I${graded_end})', "Present Simple, tanpa kalimat langsung, terjemahan ID."),
        ("Level A2 (Elementary)", f'=COUNTIFS(\'Graded Readers (A1-B2)\'!$B$5:$B${graded_end},"Sudah Live",\'Graded Readers (A1-B2)\'!$C$5:$C${graded_end},"A2")', f'=COUNTIFS(\'Graded Readers (A1-B2)\'!$B$5:$B${graded_end},"Usulan v3",\'Graded Readers (A1-B2)\'!$C$5:$C${graded_end},"A2")', "=B6+C6", f'=SUMIF(\'Graded Readers (A1-B2)\'!$C$5:$C${graded_end},"A2",\'Graded Readers (A1-B2)\'!$I$5:$I${graded_end})', "Simple Past, mulai kalimat langsung, cerita lebih panjang + terjemahan ID."),
        ("Level B1 (Intermediate)", f'=COUNTIFS(\'Graded Readers (A1-B2)\'!$B$5:$B${graded_end},"Sudah Live",\'Graded Readers (A1-B2)\'!$C$5:$C${graded_end},"B1")', f'=COUNTIFS(\'Graded Readers (A1-B2)\'!$B$5:$B${graded_end},"Usulan v3",\'Graded Readers (A1-B2)\'!$C$5:$C${graded_end},"B1")', "=B7+C7", f'=SUMIF(\'Graded Readers (A1-B2)\'!$C$5:$C${graded_end},"B1",\'Graded Readers (A1-B2)\'!$I$5:$I${graded_end})', "Dialog penuh, Past Continuous/Perfect, klausa relatif, ilustrasi klasik."),
        ("Level B2 (Upper-Intermediate)", f'=COUNTIFS(\'Graded Readers (A1-B2)\'!$B$5:$B${graded_end},"Sudah Live",\'Graded Readers (A1-B2)\'!$C$5:$C${graded_end},"B2")', f'=COUNTIFS(\'Graded Readers (A1-B2)\'!$B$5:$B${graded_end},"Usulan v3",\'Graded Readers (A1-B2)\'!$C$5:$C${graded_end},"B2")', "=B8+C8", f'=SUMIF(\'Graded Readers (A1-B2)\'!$C$5:$C${graded_end},"B2",\'Graded Readers (A1-B2)\'!$I$5:$I${graded_end})', "Reported speech bertingkat, monolog batin, misteri & petualangan."),
        ("Unabridged Fiction", f'=COUNTIF(\'Unabridged Fiction\'!$B$5:$B${fic_end},"Sudah Live")', f'=COUNTIF(\'Unabridged Fiction\'!$B$5:$B${fic_end},"Usulan v3")', "=B9+C9", f'=SUM(\'Unabridged Fiction\'!$I$5:$I${fic_end})', "Novel, epik, drama, dan cerpen klasik utuh dunia."),
        ("Unabridged Non-Fiction", f'=COUNTIF(\'Unabridged Non-Fiction\'!$B$5:$B${nonfic_end},"Sudah Live")', f'=COUNTIF(\'Unabridged Non-Fiction\'!$B$5:$B${nonfic_end},"Usulan v3")', "=B10+C10", f'=SUM(\'Unabridged Non-Fiction\'!$I$5:$I${nonfic_end})', "Filsafat, politik, ekonomi, sains, sejarah & otobiografi klasik."),
        ("TOTAL KESELURUHAN", "=SUM(B5:B10)", "=SUM(C5:C10)", "=SUM(D5:D10)", "=SUM(E5:E10)", "Total gabungan seluruh koleksi v3 (Live + Usulan)."),
    ]
    for c in cats:
        ws.append(list(c))

    style_sheet(ws, 4, 11, 6, [30, 14, 18, 14, 22, 52], right_cols=(2, 3, 4, 5))
    for col in range(1, 7):
        ws.cell(row=11, column=col).font = BOLD_FONT
        ws.cell(row=11, column=col).fill = PatternFill("solid", fgColor="E2E8F0")
    ws.freeze_panes = "B5"


def main():
    wb = openpyxl.Workbook()
    # Create content sheets first, then populate Dashboard on active sheet
    graded_end = build_graded_sheet(wb)
    fic_end = build_unabridged_fiction_sheet(wb)
    nonfic_end = build_unabridged_nonfiction_sheet(wb)
    build_grammar_progression_sheet(wb)
    build_panduan_sheet(wb)
    build_dashboard_sheet(wb, graded_end, fic_end, nonfic_end)
    wb.save(OUT_XLSX)
    print(f"Saved {OUT_XLSX}")


if __name__ == "__main__":
    main()
