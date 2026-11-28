import React, { useEffect, useState } from 'react';
import { ArrowRight, BookMarked, Clock, FileText, Sparkles } from 'lucide-react';
import { BookMeta } from '../types';
import { useVocab } from '../store/vocabStore';

const BADGE_STYLES: Record<string, string> = {
  A1: 'bg-teal-100 text-teal-800 border-teal-200',
  A2: 'bg-emerald-100 text-emerald-800 border-emerald-200',
  B1: 'bg-sky-100 text-sky-800 border-sky-200',
  B2: 'bg-amber-100 text-amber-800 border-amber-200',
  'B2 - C1': 'bg-orange-100 text-orange-800 border-orange-200',
  C1: 'bg-rose-100 text-rose-800 border-rose-200',
  'C1 - C2': 'bg-purple-100 text-purple-800 border-purple-200',
};

const COVER_ACCENTS: Record<string, string> = {
  emerald: 'from-emerald-600 to-teal-700',
  sky: 'from-sky-600 to-indigo-700',
  amber: 'from-amber-600 to-orange-700',
  rose: 'from-rose-700 to-red-900',
  slate: 'from-slate-700 to-slate-900',
  indigo: 'from-indigo-700 to-violet-900',
};

const LEVEL_DESCRIPTIONS: Record<string, { title: string; subtitle: string; toefl: string }> = {
  A1: {
    title: 'Level A1 — Beginner',
    subtitle: 'Present Simple, simple sentences (5–9 words), no direct speech, basic can/can’t, with Indonesian translation.',
    toefl: 'Pre-TOEFL (< 20 iBT • < 337 ITP)',
  },
  A2: {
    title: 'Level A2 — Elementary',
    subtitle: 'Simple Past & Future (will), direct speech ("..."), because/so/when, First Conditional, with Indonesian translation.',
    toefl: 'TOEFL iBT 32–41 • TOEFL ITP 380–459',
  },
  B1: {
    title: 'Level B1 — Intermediate',
    subtitle: 'Full dialogue & reported speech, Past Continuous & Perfect, relative clauses, Second Conditional & Passive Voice.',
    toefl: 'TOEFL iBT 42–71 • TOEFL ITP 460–542',
  },
  B2: {
    title: 'Level B2 — Upper-Intermediate',
    subtitle: 'Layered reported speech & interior monologue, participial clauses, past deduction (must have), Third/Mixed Conditionals & literary style.',
    toefl: 'TOEFL iBT 72–94 • TOEFL ITP 543–626',
  },
};

interface LibraryPageProps {
  mode: 'home' | 'level' | 'unabridged' | 'unabridged-fiction' | 'unabridged-nonfiction';
  level?: 'A1' | 'A2' | 'B1' | 'B2';
}

export const LibraryPage: React.FC<LibraryPageProps> = ({ mode, level }) => {
  const [books, setBooks] = useState<BookMeta[]>([]);
  const [loading, setLoading] = useState(true);
  const { words, progress } = useVocab();
  const base = import.meta.env.BASE_URL;

  useEffect(() => {
    fetch(`${base}data/books.json`, { cache: 'no-cache' })
      .then((r) => r.json())
      .then((data: BookMeta[]) => {
        setBooks(data);
        setLoading(false);
      })
      .catch(() => setLoading(false));
  }, [base]);

  const computeCoverage = (book: BookMeta) => {
    if (!book.uniqueLemmas.length) return 0;
    let known = 0;
    for (const lemma of book.uniqueLemmas) {
      const saved = words[lemma];
      if (saved && saved.status === 'known') known += 1;
    }
    return Math.min(100, Math.round((known / book.uniqueLemmas.length) * 100));
  };

  const knownTotal = Object.values(words).filter((w) => w.status === 'known').length;
  const learningTotal = Object.values(words).filter((w) => w.status === 'learning').length;

  const displayedBooks =
    mode === 'unabridged-fiction'
      ? books.filter((b) => Boolean(b.isUnabridged) && b.unabridgedType === 'fiction')
      : mode === 'unabridged-nonfiction'
        ? books.filter((b) => Boolean(b.isUnabridged) && b.unabridgedType === 'nonfiction')
        : mode === 'unabridged'
          ? books.filter((b) => Boolean(b.isUnabridged))
          : mode === 'level' && level
            ? books.filter((b) => !b.isUnabridged && b.cefr === level)
            : [];

  const renderBookGrid = (list: BookMeta[]) => (
    <div className="grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
      {list.map((book) => {
        const explicitKnownPct = computeCoverage(book);
        const lastRead = progress[book.id];
        const accent = COVER_ACCENTS[book.coverColor] || COVER_ACCENTS.emerald;
        const badgeStyle = BADGE_STYLES[book.cefr] || BADGE_STYLES.B1;
        const bookDetailUrl = `${base}book.html?book=${book.id}`;
        const readerUrl = `${base}reader.html?book=${book.id}${lastRead ? `&ch=${lastRead.chapterId}` : ''
          }`;

        const isA2 = book.cefr === 'A2' && !book.isUnabridged;
        return (
          <article
            key={book.id}
            className="flex flex-col overflow-hidden rounded-2xl border border-slate-200 bg-white shadow-xs transition-shadow hover:shadow-md"
          >
            <div className={`relative bg-gradient-to-r ${accent} p-5 text-white`}>
              <div className="flex items-start justify-between gap-3">
                <div className="flex-1 min-w-0">
                  <div className="flex flex-wrap items-center gap-1.5 mb-3">
                    <span className={`rounded-full border px-2.5 py-0.5 text-xs font-bold ${badgeStyle}`}>
                      CEFR {book.cefr}
                    </span>
                    {book.isUnabridged && (
                      <span className="rounded-full bg-white/20 px-2 py-0.5 text-[11px] font-semibold text-white">
                        Unabridged
                      </span>
                    )}
                  </div>
                  <a href={bookDetailUrl} className="hover:underline">
                    <h2 className="font-serif-reader text-xl font-bold leading-snug">{book.title}</h2>
                  </a>
                  <p className="mt-1 text-xs text-white/80">
                    {isA2 ? `oleh ${book.author}` : `by ${book.author}`}
                  </p>
                  <p className="mt-2 text-[11px] font-medium text-white/90">
                    TOEFL iBT {book.toeflIbt} • ITP {book.toeflItp}
                  </p>
                </div>

                {book.coverImage && (
                  <img
                    src={`${base}${book.coverImage}`}
                    alt={isA2 ? `Sampul ${book.title}` : `Cover of ${book.title}`}
                    className="h-24 w-17 shrink-0 rounded-lg object-cover shadow-md ring-1 ring-white/30"
                    loading="lazy"
                  />
                )}
              </div>
            </div>

            <div className="flex flex-1 flex-col justify-between p-5">
              <div>
                {(book.category || book.canonSource) && (
                  <div className="mb-3 flex flex-wrap gap-1.5">
                    {book.category && (
                      <span className="rounded-md bg-slate-100 px-2 py-0.5 text-[11px] font-semibold text-slate-700">
                        {isA2 ? `Kategori: ${book.category}` : `Category: ${book.category}`}
                      </span>
                    )}
                    {book.canonSource && (
                      <span className="rounded-md bg-amber-50 border border-amber-200/70 px-2 py-0.5 text-[11px] font-medium text-amber-800">
                        {book.canonSource}
                      </span>
                    )}
                  </div>
                )}

                <p className="text-sm text-slate-600 leading-relaxed">{book.description}</p>

                <div className="mt-4 flex flex-wrap gap-3 text-xs text-slate-500">
                  <span className="inline-flex items-center gap-1">
                    <FileText className="h-3.5 w-3.5" />
                    {isA2
                      ? `~${book.estimatedPages} hal (${book.chapterCount} bagian)`
                      : `~${book.estimatedPages} pages (${book.chapterCount} sections)`}
                  </span>
                  <span className="inline-flex items-center gap-1">
                    <Clock className="h-3.5 w-3.5" />
                    {book.estimatedTime}
                  </span>
                </div>

                <div className="mt-4">
                  <div className="flex justify-between text-xs mb-1">
                    <span className="text-slate-500">
                      {isA2 ? 'Kosakata unik ditandai dikuasai' : 'Unique words marked known'}
                    </span>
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

              <div className="mt-5 pt-4 border-t border-slate-100 flex items-center justify-between gap-2">
                <a
                  href={bookDetailUrl}
                  className="text-xs font-semibold text-slate-600 hover:text-slate-900 hover:underline"
                >
                  {isA2 ? `Daftar Isi (${book.chapterCount})` : `Contents (${book.chapterCount})`}
                </a>
                <a
                  href={book.isUnabridged && !lastRead ? bookDetailUrl : readerUrl}
                  className="inline-flex items-center gap-1.5 rounded-lg bg-slate-900 px-3.5 py-2 text-xs font-semibold text-white hover:bg-slate-800 transition-colors"
                >
                  {isA2
                    ? lastRead
                      ? 'Lanjutkan Baca'
                      : 'Mulai Baca'
                    : lastRead
                      ? 'Continue Reading'
                      : book.isUnabridged
                        ? 'Select Chapter'
                        : 'Start Reading'}
                  <ArrowRight className="h-3.5 w-3.5" />
                </a>
              </div>
            </div>
          </article>
        );
      })}
    </div>
  );

  if (mode === 'home') {
    const levelCards = [
      {
        code: 'A1',
        href: `${base}level-a1.html`,
        accent: 'border-teal-200 bg-teal-50/60 hover:border-teal-400',
        badge: 'bg-teal-600 text-white',
        count: books.filter((b) => !b.isUnabridged && b.cefr === 'A1').length,
        desc: LEVEL_DESCRIPTIONS.A1.subtitle,
        toefl: LEVEL_DESCRIPTIONS.A1.toefl,
      },
      {
        code: 'A2',
        href: `${base}level-a2.html`,
        accent: 'border-emerald-200 bg-emerald-50/60 hover:border-emerald-400',
        badge: 'bg-emerald-600 text-white',
        count: books.filter((b) => !b.isUnabridged && b.cefr === 'A2').length,
        desc: LEVEL_DESCRIPTIONS.A2.subtitle,
        toefl: LEVEL_DESCRIPTIONS.A2.toefl,
      },
      {
        code: 'B1',
        href: `${base}level-b1.html`,
        accent: 'border-sky-200 bg-sky-50/60 hover:border-sky-400',
        badge: 'bg-sky-600 text-white',
        count: books.filter((b) => !b.isUnabridged && b.cefr === 'B1').length,
        desc: LEVEL_DESCRIPTIONS.B1.subtitle,
        toefl: LEVEL_DESCRIPTIONS.B1.toefl,
      },
      {
        code: 'B2',
        href: `${base}level-b2.html`,
        accent: 'border-amber-200 bg-amber-50/60 hover:border-amber-400',
        badge: 'bg-amber-600 text-white',
        count: books.filter((b) => !b.isUnabridged && b.cefr === 'B2').length,
        desc: LEVEL_DESCRIPTIONS.B2.subtitle,
        toefl: LEVEL_DESCRIPTIONS.B2.toefl,
      },
    ];

    return (
      <main className="mx-auto max-w-5xl px-4 py-8">
        <section className="relative mb-8 overflow-hidden rounded-2xl bg-slate-950 p-6 sm:p-8 text-white shadow-lg border border-amber-500/20">
          <img
            src={`${base}images/hero-library.jpg`}
            alt="Grand Citadel of Books Library"
            className="pointer-events-none absolute inset-0 h-full w-full object-cover object-center opacity-55"
          />
          <div className="pointer-events-none absolute inset-0 bg-gradient-to-r from-slate-950/95 via-slate-900/82 to-slate-950/70" />
          <div className="relative z-10 flex flex-col gap-5 lg:flex-row lg:items-center lg:justify-between">
            <div className="max-w-xl">
              <div className="inline-flex items-center gap-1.5 rounded-full bg-amber-500/15 border border-amber-400/30 px-3 py-1 text-xs font-medium text-amber-300 mb-3">
                <Sparkles className="h-3.5 w-3.5" />
                Graded Classic Readings (Public Domain)
              </div>
              <h1 className="text-2xl sm:text-3xl font-bold tracking-tight">
                Master Vocabulary Through Classic English Literature
              </h1>
              <p className="mt-2 text-sm sm:text-base text-slate-200 leading-relaxed">
                Each reading level has its own dedicated page for easy selection, alongside
                dedicated <strong>Unabridged</strong> collections for full-text classics.
              </p>
            </div>
            <div className="flex flex-wrap items-center gap-4 shrink-0">
              <div className="hidden sm:flex flex-col items-center">
                <div className="h-28 w-24 overflow-hidden rounded-xl border-2 border-amber-300/60 bg-slate-900 shadow-xl ring-4 ring-amber-400/10">
                  <img
                    src={`${base}images/hero-owl.jpg`}
                    alt="Owl of Wisdom"
                    className="h-full w-full object-cover object-top"
                  />
                </div>
                <span className="mt-1.5 text-[10px] font-semibold uppercase tracking-wider text-amber-200/90">
                  Wisdom &amp; Citadel
                </span>
              </div>
              <div className="flex gap-3 sm:flex-col sm:text-right">
                <div className="rounded-xl bg-slate-900/80 backdrop-blur-sm border border-white/15 px-4 py-2.5">
                  <div className="text-xs text-slate-300">Words Known</div>
                  <div className="text-xl font-bold text-emerald-300">{knownTotal}</div>
                </div>
                <div className="rounded-xl bg-slate-900/80 backdrop-blur-sm border border-white/15 px-4 py-2.5">
                  <div className="text-xs text-slate-300">Currently Learning</div>
                  <div className="text-xl font-bold text-amber-300">{learningTotal}</div>
                </div>
              </div>
            </div>
          </div>
        </section>

        <h2 className="text-lg font-bold text-slate-900 mb-4">Choose a Reading Level</h2>
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4 mb-8">
          {levelCards.map((card) => (
            <a
              key={card.code}
              href={card.href}
              className={`group rounded-2xl border p-5 transition-all ${card.accent}`}
            >
              <div className="flex items-center justify-between mb-3">
                <span className={`rounded-full px-3 py-0.5 text-xs font-bold ${card.badge}`}>
                  Level {card.code}
                </span>
                <span className="text-xs font-medium text-slate-500">
                  {loading ? '...' : `${card.count} ${card.count === 1 ? 'book' : 'books'}`}
                </span>
              </div>
              <p className="text-xs font-semibold text-slate-700 mb-1.5">{card.toefl}</p>
              <p className="text-sm text-slate-600 leading-relaxed mb-4">{card.desc}</p>
              <span className="inline-flex items-center gap-1 text-xs font-bold text-slate-900 group-hover:underline">
                Open Level {card.code} <ArrowRight className="h-3.5 w-3.5" />
              </span>
            </a>
          ))}
        </div>

        <h2 className="text-lg font-bold text-slate-900 mb-4">Unabridged Collection (Full Texts)</h2>
        <div className="grid gap-4 sm:grid-cols-2">
          <a
            href={`${base}unabridged-fiction.html`}
            className="group flex flex-col justify-between gap-4 rounded-2xl border border-rose-200 bg-gradient-to-br from-rose-50 via-white to-amber-50 p-6 transition-all hover:border-rose-400 hover:shadow-sm"
          >
            <div>
              <div className="flex items-center justify-between gap-2 mb-2">
                <span className="inline-flex items-center gap-1 rounded-full bg-rose-700 px-3 py-0.5 text-xs font-bold text-white">
                  <BookMarked className="h-3.5 w-3.5" />
                  Unabridged Fiction
                </span>
                <span className="text-xs font-semibold text-slate-500">
                  {loading
                    ? '...'
                    : `${books.filter((b) => b.isUnabridged && b.unabridgedType === 'fiction').length} works`}
                </span>
              </div>
              <h3 className="text-lg font-bold text-slate-900">
                Classic Novels, Short Stories, Epics &amp; Plays
              </h3>
              <p className="mt-1 text-sm text-slate-600">
                Full, unadapted classic fiction with illustrations and CEFR &amp; TOEFL indicators.
              </p>
            </div>
            <span className="inline-flex items-center gap-1.5 text-xs font-bold text-rose-700 group-hover:underline">
              Open Unabridged Fiction
              <ArrowRight className="h-4 w-4" />
            </span>
          </a>

          <a
            href={`${base}unabridged-nonfiction.html`}
            className="group flex flex-col justify-between gap-4 rounded-2xl border border-indigo-200 bg-gradient-to-br from-indigo-50 via-white to-slate-50 p-6 transition-all hover:border-indigo-400 hover:shadow-sm"
          >
            <div>
              <div className="flex items-center justify-between gap-2 mb-2">
                <span className="inline-flex items-center gap-1 rounded-full bg-indigo-700 px-3 py-0.5 text-xs font-bold text-white">
                  <BookMarked className="h-3.5 w-3.5" />
                  Unabridged Non-Fiction
                </span>
                <span className="text-xs font-semibold text-slate-500">
                  {loading
                    ? '...'
                    : `${books.filter((b) => b.isUnabridged && b.unabridgedType === 'nonfiction').length} works`}
                </span>
              </div>
              <h3 className="text-lg font-bold text-slate-900">
                Philosophy, Essays, Politics, Economics &amp; Science
              </h3>
              <p className="mt-1 text-sm text-slate-600">
                Classic liberal arts works from Great Books, Harvard Classics, and Lubbock&apos;s 100.
              </p>
            </div>
            <span className="inline-flex items-center gap-1.5 text-xs font-bold text-indigo-700 group-hover:underline">
              Open Unabridged Non-Fiction
              <ArrowRight className="h-4 w-4" />
            </span>
          </a>
        </div>
      </main>
    );
  }

  const pageHeader =
    mode === 'unabridged-fiction'
      ? {
        badge: 'Unabridged Fiction',
        badgeClass: 'bg-rose-700 text-white',
        title: 'Unabridged Collection — Classic Fiction',
        subtitle:
          'Complete, unadapted novels, short stories, epics, and plays with classic illustrations and CEFR/TOEFL level indicators.',
      }
      : mode === 'unabridged-nonfiction'
        ? {
          badge: 'Unabridged Non-Fiction',
          badgeClass: 'bg-indigo-700 text-white',
          title: 'Unabridged Collection — Non-Fiction (Liberal Arts)',
          subtitle:
            'Complete works in philosophy, essays, politics, economics, and science from Great Books, Harvard Classics, and Lubbock\'s 100.',
        }
        : mode === 'unabridged'
          ? {
            badge: 'Unabridged Collection',
            badgeClass: 'bg-rose-700 text-white',
            title: 'Unabridged Classics Collection',
            subtitle:
              'Presented separately from graded levels, with each title clearly labeled with its CEFR level and TOEFL range.',
          }
          : {
            badge: `CEFR ${level}`,
            badgeClass: 'bg-slate-900 text-white',
            title: LEVEL_DESCRIPTIONS[level || 'A2'].title,
            subtitle: `${LEVEL_DESCRIPTIONS[level || 'A2'].subtitle} (${LEVEL_DESCRIPTIONS[level || 'A2'].toefl})`,
          };

  const isA2Page = mode === 'level' && level === 'A2';

  return (
    <main className="mx-auto max-w-5xl px-4 py-8">
      <div className="mb-8 rounded-2xl border border-slate-200 bg-white p-6 shadow-xs">
        <span className={`inline-block rounded-full px-3 py-0.5 text-xs font-bold mb-2 ${pageHeader.badgeClass}`}>
          {pageHeader.badge}
        </span>
        <h1 className="text-2xl font-bold text-slate-900">{pageHeader.title}</h1>
        <p className="mt-1 text-sm text-slate-600">{pageHeader.subtitle}</p>
      </div>

      {loading ? (
        <div className="py-12 text-center text-slate-500">
          {isA2Page ? 'Memuat daftar bacaan...' : 'Loading reading list...'}
        </div>
      ) : displayedBooks.length === 0 ? (
        <div className="rounded-2xl border border-dashed border-slate-300 bg-white p-10 text-center text-slate-500">
          {isA2Page ? 'Belum ada bacaan di halaman ini.' : 'No books available on this page yet.'}
        </div>
      ) : (
        renderBookGrid(displayedBooks)
      )}
    </main>
  );
};
