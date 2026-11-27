import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { ArrowRight, Clock, FileText, Sparkles } from 'lucide-react';
import { BookMeta } from '../types';
import { useVocab } from '../store/vocabStore';

const CEFR_FILTERS = ['Semua', 'A2', 'B1', 'B2', 'C1'];

const BADGE_STYLES: Record<string, string> = {
  A2: 'bg-emerald-100 text-emerald-800 border-emerald-200',
  B1: 'bg-sky-100 text-sky-800 border-sky-200',
  B2: 'bg-amber-100 text-amber-800 border-amber-200',
  C1: 'bg-rose-100 text-rose-800 border-rose-200',
};

const COVER_ACCENTS: Record<string, string> = {
  emerald: 'from-emerald-600 to-teal-700',
  sky: 'from-sky-600 to-indigo-700',
  amber: 'from-amber-600 to-orange-700',
  rose: 'from-rose-700 to-red-900',
};

export const LibraryPage: React.FC = () => {
  const [books, setBooks] = useState<BookMeta[]>([]);
  const [selectedLevel, setSelectedLevel] = useState('Semua');
  const [loading, setLoading] = useState(true);
  const { words, progress } = useVocab();

  useEffect(() => {
    fetch(`${import.meta.env.BASE_URL}data/books.json`)
      .then((r) => r.json())
      .then((data: BookMeta[]) => {
        setBooks(data);
        setLoading(false);
      })
      .catch(() => setLoading(false));
  }, []);

  const filteredBooks =
    selectedLevel === 'Semua'
      ? books
      : books.filter((b) => b.cefr === selectedLevel);

  const computeCoverage = (book: BookMeta) => {
    if (!book.uniqueLemmas.length) return 0;
    let knownOrLearning = 0;
    for (const lemma of book.uniqueLemmas) {
      const saved = words[lemma];
      if (saved && saved.status === 'known') {
        knownOrLearning += 1;
      }
    }
    const explicitPct = Math.round((knownOrLearning / book.uniqueLemmas.length) * 100);
    return Math.min(100, explicitPct);
  };

  const knownTotal = Object.values(words).filter((w) => w.status === 'known').length;
  const learningTotal = Object.values(words).filter((w) => w.status === 'learning').length;

  return (
    <main className="mx-auto max-w-5xl px-4 py-8">
      {/* Hero */}
      <section className="mb-8 rounded-2xl bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 p-6 sm:p-8 text-white shadow-sm">
        <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
          <div className="max-w-xl">
            <div className="inline-flex items-center gap-1.5 rounded-full bg-white/10 px-3 py-1 text-xs font-medium text-amber-300 mb-3">
              <Sparkles className="h-3.5 w-3.5" />
              Bacaan Klasik Bertingkat (Public Domain)
            </div>
            <h1 className="text-2xl sm:text-3xl font-bold tracking-tight">
              Tingkatkan Vocabulary Lewat Karya Sastra Klasik
            </h1>
            <p className="mt-2 text-sm sm:text-base text-slate-300 leading-relaxed">
              Pilih bacaan sesuai level CEFR &amp; target TOEFL Anda. Klik kata apa saja saat membaca
              untuk melihat arti, mendengar pelafalan, dan menyimpannya ke flashcard SRS.
            </p>
          </div>
          <div className="flex gap-3 sm:flex-col sm:text-right shrink-0">
            <div className="rounded-xl bg-white/10 px-4 py-2.5">
              <div className="text-xs text-slate-300">Kata Dikuasai</div>
              <div className="text-xl font-bold text-emerald-300">{knownTotal}</div>
            </div>
            <div className="rounded-xl bg-white/10 px-4 py-2.5">
              <div className="text-xs text-slate-300">Sedang Dipelajari</div>
              <div className="text-xl font-bold text-amber-300">{learningTotal}</div>
            </div>
          </div>
        </div>
      </section>

      {/* Level Filter */}
      <div className="mb-6 flex flex-wrap items-center justify-between gap-3">
        <div className="flex flex-wrap items-center gap-2">
          <span className="text-sm font-medium text-slate-600">Filter Level:</span>
          {CEFR_FILTERS.map((lvl) => (
            <button
              key={lvl}
              onClick={() => setSelectedLevel(lvl)}
              className={`rounded-full px-3.5 py-1 text-sm font-medium transition-colors cursor-pointer ${
                selectedLevel === lvl
                  ? 'bg-slate-900 text-white'
                  : 'bg-white text-slate-600 border border-slate-200 hover:bg-slate-50'
              }`}
            >
              {lvl}
            </button>
          ))}
        </div>
        <div className="text-xs text-slate-500">
          Menampilkan {filteredBooks.length} buku
        </div>
      </div>

      {/* Book Grid */}
      {loading ? (
        <div className="py-12 text-center text-slate-500">Memuat katalog buku...</div>
      ) : (
        <div className="grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
          {filteredBooks.map((book) => {
            const explicitKnownPct = computeCoverage(book);
            const lastRead = progress[book.id];
            const accent = COVER_ACCENTS[book.coverColor] || COVER_ACCENTS.emerald;
            const badgeStyle = BADGE_STYLES[book.cefr] || BADGE_STYLES.B1;

            return (
              <article
                key={book.id}
                className="flex flex-col overflow-hidden rounded-2xl border border-slate-200 bg-white shadow-xs transition-shadow hover:shadow-md"
              >
                <div className={`relative bg-gradient-to-r ${accent} p-5 text-white`}>
                  <div className="flex items-start justify-between gap-3">
                    <div className="flex-1 min-w-0">
                      <div className="flex flex-wrap items-center gap-1.5 mb-3">
                        <span
                          className={`rounded-full border px-2.5 py-0.5 text-xs font-bold ${badgeStyle}`}
                        >
                          CEFR {book.cefr}
                        </span>
                        {book.isUnabridged && (
                          <span className="rounded-full bg-white/20 px-2 py-0.5 text-[11px] font-semibold text-white">
                            Unabridged
                          </span>
                        )}
                      </div>
                      <h2 className="font-serif-reader text-xl font-bold leading-snug">
                        {book.title}
                      </h2>
                      <p className="mt-1 text-xs text-white/80">oleh {book.author}</p>
                      <p className="mt-2 text-[11px] font-medium text-white/85">
                        TOEFL iBT {book.toeflIbt}
                      </p>
                    </div>

                    {book.coverImage && (
                      <img
                        src={`${import.meta.env.BASE_URL}${book.coverImage}`}
                        alt={`Sampul ${book.title}`}
                        className="h-24 w-17 shrink-0 rounded-lg object-cover shadow-md ring-1 ring-white/30"
                        loading="lazy"
                      />
                    )}
                  </div>
                </div>

                <div className="flex flex-1 flex-col justify-between p-5">
                  <div>
                    <p className="text-sm text-slate-600 leading-relaxed">
                      {book.description}
                    </p>

                    <div className="mt-4 flex flex-wrap gap-3 text-xs text-slate-500">
                      <span className="inline-flex items-center gap-1">
                        <FileText className="h-3.5 w-3.5" />
                        ~{book.estimatedPages} hal ({book.chapterCount} bagian)
                      </span>
                      <span className="inline-flex items-center gap-1">
                        <Clock className="h-3.5 w-3.5" />
                        {book.estimatedTime}
                      </span>
                    </div>

                    <div className="mt-4">
                      <div className="flex justify-between text-xs mb-1">
                        <span className="text-slate-500">Kosakata unik ditandai dikuasai</span>
                        <span className="font-semibold text-slate-700">{explicitKnownPct}%</span>
                      </div>
                      <div className="h-1.5 w-full overflow-hidden rounded-full bg-slate-100">
                        <div
                          className="h-full rounded-full bg-emerald-500 transition-all"
                          style={{ width: `${explicitKnownPct}%` }}
                        />
                      </div>
                    </div>
                  </div>

                  <div className="mt-5 pt-4 border-t border-slate-100 flex items-center justify-between">
                    <span className="text-xs text-slate-400">
                      ITP {book.toeflItp}
                    </span>
                    <Link
                      to={`/read/${book.id}${lastRead ? `?ch=${lastRead.chapterId}` : ''}`}
                      className="inline-flex items-center gap-1.5 rounded-lg bg-slate-900 px-3.5 py-2 text-xs font-semibold text-white hover:bg-slate-800 transition-colors"
                    >
                      {lastRead ? 'Lanjutkan Baca' : 'Mulai Baca'}
                      <ArrowRight className="h-3.5 w-3.5" />
                    </Link>
                  </div>
                </div>
              </article>
            );
          })}
        </div>
      )}
    </main>
  );
};
