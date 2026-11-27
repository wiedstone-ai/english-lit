# English Literature

Web bacaan bahasa Inggris bertingkat (*graded reading*) berbasis buku klasik *public domain* untuk meningkatkan penguasaan *vocabulary* secara kontekstual. Dirancang **Static-First** untuk di-host gratis di **GitHub Pages**.

## Fitur Utama
- **Katalog Bertingkat (CEFR & TOEFL)**: Filter bacaan berdasarkan level (`A2`, `B1`, `B2`), perkiraan halaman, dan estimasi waktu baca.
- **Interactive Reader**:
  - Mode baca **Light / Sepia / Dark** dan pengatur ukuran huruf.
  - **Pre-Reading Vocabulary Preview** sebelum membaca bab.
  - **Tap-to-Define**: Klik kata apa saja untuk melihat arti, kelas kata, IPA, dan mendengar pelafalan (**Web Speech API**).
  - **Word Tracking**: Tandai kata sebagai *Baru*, *Pelajari (SRS)*, atau *Dikuasai*.
- **Flashcard SRS (SM-2)**: Ulangi kosakata dengan konteks kalimat asli dari buku.
- **Local-First + Backup**: Progres tersimpan di `localStorage` browser dengan fitur **Export / Import JSON**.

## Menjalankan Secara Lokal
```bash
npm install
npm run dev
```

## Menambah / Memperbarui Data Buku
Edit `scripts/prepare_books.py`, lalu jalankan:
```bash
python scripts/prepare_books.py
```

## Deploy ke GitHub Pages
1. Push repository ini ke GitHub dengan nama repo `english-lit` (branch `main`).
2. Buka **Settings > Pages > Source** dan pilih **GitHub Actions**.
3. Workflow `.github/workflows/deploy.yml` akan otomatis mem-build dan men-deploy ke `https://<username>.github.io/english-lit/`.
