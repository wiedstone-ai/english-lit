import React, { useEffect, useState } from 'react';
import { ArrowLeft, ArrowRight, BookOpen, Clock, FileText, ListOrdered } from 'lucide-react';
import { BookManifest } from '../types';
import { useVocab } from '../store/vocabStore';
import { useAuth } from '../store/authStore';

export const BookDetailPage: React.FC = () => {
  const params = new URLSearchParams(window.location.search);
  const bookId = params.get('book') || '';
  const [book, setBook] = useState<BookManifest | null>(null);
  const [loading, setLoading] = useState(true);
  const { progress } = useVocab();
  const { member } = useAuth();
  const base = import.meta.env.BASE_URL;

  useEffect(() => {
    if (!bookId) {
      setLoading(false);
      return;
    }
    fetch(`${base}data/books/${bookId}/meta.json`, { cache: 'no-cache' })
      .then((r) => (r.ok ? r.json() : null))
      .then((data: BookManifest | null) => {
        setBook(data);
        setLoading(false);
      })
      .catch(() => setLoading(false));
  }, [bookId, base]);

  if (loading) {
    return <div className="py-20 text-center text-slate-500">Memuat daftar isi &amp; bibliografi...</div>;
  }

  if (!book) {
    return (
      <div className="py-20 text-center">
        <p className="text-slate-600 mb-4">Buku tidak ditemukan.</p>
        <a href={`${base}index.html`} className="text-sm font-semibold text-slate-900 underline">
          Kembali ke Beranda
        </a>
      </div>
    );
  }

  const backHref = book.isUnabridged
    ? book.unabridgedType === 'fiction'
      ? `${base}unabridged-fiction.html`
      : `${base}unabridged-nonfiction.html`
    : `${base}level-${book.cefr.toLowerCase()}.html`;
  const backLabel = book.isUnabridged
    ? book.unabridgedType === 'fiction'
      ? 'Unabridged Fiction'
      : 'Unabridged Non-Fiction'
    : `Level ${book.cefr}`;

  const isA2 = book.cefr === 'A2' && !book.isUnabridged;
  const totalWords = book.chapters.reduce((sum, ch) => sum + ch.wordCount, 0);
  const lastRead = progress[book.id];
  const continueChapter = lastRead
    ? book.chapters.find((c) => c.id === lastRead.chapterId)
    : null;
  const startChapter = continueChapter || book.chapters[0];

  return (
    <main className="mx-auto max-w-4xl px-4 py-8">
      <div className="mb-5">
        <a
          href={backHref}
          className="inline-flex items-center gap-1.5 text-sm font-medium text-slate-600 hover:text-slate-900"
        >
          <ArrowLeft className="h-4 w-4" />
          {isA2 ? `Kembali ke ${backLabel}` : `Back to ${backLabel}`}
        </a>
      </div>

      {/* Bibliografi & Info Karya */}
      <section className="rounded-2xl border border-slate-200 bg-white p-6 sm:p-8 shadow-xs mb-8">
        <div className="flex flex-col sm:flex-row gap-6">
          {book.coverImage && (
            <img
              src={`${base}${book.coverImage}`}
              alt={isA2 ? `Sampul ${book.title}` : `Cover of ${book.title}`}
              className="h-56 w-40 shrink-0 rounded-xl object-cover shadow-md ring-1 ring-slate-200 self-center sm:self-start"
            />
          )}

          <div className="flex-1 min-w-0">
            <div className="flex flex-wrap items-center gap-2 mb-3">
              <span className="rounded-full bg-slate-900 px-3 py-0.5 text-xs font-bold text-white">
                CEFR {book.cefr}
              </span>
              {book.isUnabridged && (
                <span className="rounded-full bg-rose-100 px-3 py-0.5 text-xs font-bold text-rose-800">
                  Unabridged
                </span>
              )}
              {book.category && (
                <span className="rounded-full bg-slate-100 px-3 py-0.5 text-xs font-semibold text-slate-700">
                  {book.category}
                </span>
              )}
            </div>

            <h1 className="font-serif-reader text-2xl sm:text-3xl font-bold text-slate-900">
              {book.title}
            </h1>
            <p className="mt-1 text-sm font-medium text-slate-600">
              {isA2 ? `oleh ${book.author}` : `by ${book.author}`}
            </p>

            <p className="mt-3 text-sm text-slate-600 leading-relaxed">{book.description}</p>

            {/* Metadata Bibliografi */}
            <dl className="mt-5 grid grid-cols-2 sm:grid-cols-3 gap-3 rounded-xl bg-slate-50 p-4 text-xs border border-slate-100">
              <div>
                <dt className="text-slate-400">Target TOEFL</dt>
                <dd className="font-semibold text-slate-800 mt-0.5">
                  iBT {book.toeflIbt} • ITP {book.toeflItp}
                </dd>
              </div>
              <div>
                <dt className="text-slate-400">{isA2 ? 'Jumlah Bagian / Bab' : 'Chapters / Sections'}</dt>
                <dd className="font-semibold text-slate-800 mt-0.5">
                  {isA2 ? `${book.chapters.length} bagian` : `${book.chapters.length} sections`}
                </dd>
              </div>
              <div>
                <dt className="text-slate-400">{isA2 ? 'Total Kata & Halaman' : 'Total Words & Pages'}</dt>
                <dd className="font-semibold text-slate-800 mt-0.5">
                  {isA2
                    ? `${totalWords.toLocaleString()} kata (~${book.estimatedPages} hal)`
                    : `${totalWords.toLocaleString()} words (~${book.estimatedPages} pages)`}
                </dd>
              </div>
              <div>
                <dt className="text-slate-400">{isA2 ? 'Estimasi Waktu' : 'Estimated Time'}</dt>
                <dd className="font-semibold text-slate-800 mt-0.5">{book.estimatedTime}</dd>
              </div>
              {book.canonSource && (
                <div className="col-span-2">
                  <dt className="text-slate-400">
                    {isA2 ? 'Sumber Kanon / Bibliografi' : 'Canon / Bibliography Source'}
                  </dt>
                  <dd className="font-semibold text-amber-800 mt-0.5">{book.canonSource}</dd>
                </div>
              )}
            </dl>

            {startChapter && (
              <div className="mt-5">
                <a
                  href={`${base}reader.html?book=${book.id}&ch=${startChapter.id}`}
                  className="inline-flex items-center gap-2 rounded-xl bg-slate-900 px-5 py-2.5 text-sm font-semibold text-white hover:bg-slate-800 transition-colors"
                >
                  <BookOpen className="h-4 w-4" />
                  {continueChapter
                    ? isA2
                      ? `Lanjutkan: ${continueChapter.title}`
                      : `Continue: ${continueChapter.title}`
                    : isA2
                    ? `Mulai Baca: ${startChapter.title}`
                    : `Start Reading: ${startChapter.title}`}
                  <ArrowRight className="h-4 w-4" />
                </a>
              </div>
            )}
          </div>
        </div>
      </section>

      {/* Daftar Isi (Table of Contents) */}
      <section className="rounded-2xl border border-slate-200 bg-white p-6 sm:p-8 shadow-xs">
        <div className="flex items-center justify-between gap-2 mb-5 pb-4 border-b border-slate-100">
          <div className="flex items-center gap-2">
            <ListOrdered className="h-5 w-5 text-slate-700" />
            <h2 className="text-lg font-bold text-slate-900">
              {isA2
                ? `Daftar Isi (${book.chapters.length} Bagian)`
                : `Table of Contents (${book.chapters.length} Sections)`}
            </h2>
          </div>
          <span className="text-xs text-slate-500">
            {isA2 ? 'Pilih bab untuk membaca terpisah' : 'Select any section to read independently'}
          </span>
        </div>

        <div className="divide-y divide-slate-100">
          {book.chapters.map((ch, idx) => {
            const estMinutes = Math.max(1, Math.round(ch.wordCount / 160));
            const isLastRead = lastRead?.chapterId === ch.id;
            const isMastered = member?.completedChapters.includes(`${book.id}::${ch.id}`);
            return (
              <a
                key={ch.id}
                href={`${base}reader.html?book=${book.id}&ch=${ch.id}`}
                className="group flex items-center justify-between gap-4 py-3.5 px-3 -mx-3 rounded-xl hover:bg-slate-50 transition-colors"
              >
                <div className="flex items-center gap-3 min-w-0">
                  <span
                    className={`flex h-7 w-7 shrink-0 items-center justify-center rounded-lg text-xs font-bold transition-colors ${
                      isMastered
                        ? 'bg-emerald-600 text-white'
                        : 'bg-slate-100 text-slate-600 group-hover:bg-slate-900 group-hover:text-white'
                    }`}
                  >
                    {idx + 1}
                  </span>
                  <div className="min-w-0">
                    <div className="flex items-center gap-2">
                      <span className="font-medium text-sm text-slate-900 truncate group-hover:underline">
                        {ch.title}
                      </span>
                      {isMastered && (
                        <span className="rounded-full bg-emerald-100 px-2 py-0.5 text-[10px] font-bold text-emerald-800">
                          Mastered
                        </span>
                      )}
                      {isLastRead && (
                        <span className="rounded-full bg-amber-100 px-2 py-0.5 text-[10px] font-bold text-amber-800">
                          {isA2 ? 'Terakhir Dibaca' : 'Last Read'}
                        </span>
                      )}
                    </div>
                    <div className="mt-0.5 flex items-center gap-3 text-xs text-slate-400">
                      <span className="inline-flex items-center gap-1">
                        <FileText className="h-3 w-3" />
                        {isA2 ? `${ch.wordCount.toLocaleString()} kata` : `${ch.wordCount.toLocaleString()} words`}
                      </span>
                      <span className="inline-flex items-center gap-1">
                        <Clock className="h-3 w-3" />
                        {isA2 ? `~${estMinutes} menit` : `~${estMinutes} min`}
                      </span>
                    </div>
                  </div>
                </div>

                <span className="inline-flex items-center gap-1 text-xs font-semibold text-slate-500 group-hover:text-slate-900 shrink-0">
                  {isA2 ? 'Baca' : 'Read'}
                  <ArrowRight className="h-3.5 w-3.5" />
                </span>
              </a>
            );
          })}
        </div>
      </section>
    </main>
  );
};
