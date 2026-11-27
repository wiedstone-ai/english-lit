import React, { useMemo, useState } from 'react';
import { Link } from 'react-router-dom';
import { CheckCircle2, RotateCw, Volume2 } from 'lucide-react';
import { useVocab } from '../store/vocabStore';
import { ReviewRating } from '../utils/srs';
import { speakText } from '../utils/tts';

export const ReviewPage: React.FC = () => {
  const { words, reviewWord } = useVocab();
  const [flipped, setFlipped] = useState(false);

  const dueCards = useMemo(() => {
    const now = Date.now();
    return Object.values(words)
      .filter((w) => w.status === 'learning' && w.nextReviewAt <= now)
      .sort((a, b) => a.nextReviewAt - b.nextReviewAt);
  }, [words]);

  const current = dueCards[0];

  const handleRate = (rating: ReviewRating) => {
    if (!current) return;
    reviewWord(current.lemma, rating);
    setFlipped(false);
  };

  return (
    <main className="mx-auto max-w-xl px-4 py-10">
      <div className="mb-6 flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">Flashcard Review (SRS)</h1>
          <p className="text-sm text-slate-500">
            Ulangi kosakata dari bacaan dengan konteks kalimat aslinya.
          </p>
        </div>
        <span className="rounded-full bg-amber-100 px-3 py-1 text-xs font-bold text-amber-800">
          {dueCards.length} kartu tersisa
        </span>
      </div>

      {!current ? (
        <div className="rounded-2xl border border-slate-200 bg-white p-10 text-center shadow-xs">
          <CheckCircle2 className="mx-auto h-12 w-12 text-emerald-500 mb-3" />
          <h2 className="text-lg font-bold text-slate-900">Semua Review Selesai!</h2>
          <p className="mt-1 text-sm text-slate-500 mb-6">
            Tidak ada kartu yang jatuh tempo saat ini. Lanjutkan membaca untuk menambah kosakata baru.
          </p>
          <Link
            to="/"
            className="inline-flex items-center rounded-xl bg-slate-900 px-4 py-2.5 text-sm font-semibold text-white hover:bg-slate-800"
          >
            Kembali ke Katalog Buku
          </Link>
        </div>
      ) : (
        <div className="rounded-2xl border border-slate-200 bg-white p-6 sm:p-8 shadow-sm">
          {/* Front */}
          <div className="text-center py-4">
            <div className="inline-flex items-center gap-2">
              <span className="text-3xl font-bold text-slate-900">{current.lemma}</span>
              <button
                onClick={() => speakText(current.lemma)}
                className="rounded-full bg-slate-100 p-2 text-slate-700 hover:bg-slate-200 cursor-pointer"
                title="Dengarkan"
              >
                <Volume2 className="h-4 w-4" />
              </button>
            </div>
            {current.ipa && <p className="mt-1 text-sm font-mono text-slate-400">{current.ipa}</p>}
            {current.bookTitle && (
              <p className="mt-2 text-xs text-slate-400">Dari: {current.bookTitle}</p>
            )}
          </div>

          {!flipped ? (
            <div className="mt-6 text-center">
              <button
                onClick={() => setFlipped(true)}
                className="inline-flex items-center gap-2 rounded-xl bg-slate-900 px-6 py-3 text-sm font-semibold text-white hover:bg-slate-800 cursor-pointer"
              >
                <RotateCw className="h-4 w-4" />
                Tampilkan Arti &amp; Konteks
              </button>
            </div>
          ) : (
            <div className="mt-6 pt-6 border-t border-slate-100 space-y-5">
              <div className="text-center">
                {current.meaningId && (
                  <p className="text-lg font-bold text-emerald-700">{current.meaningId}</p>
                )}
                {current.meaningEn && (
                  <p className="mt-1 text-sm text-slate-600">{current.meaningEn}</p>
                )}
              </div>

              {current.contextSentence && (
                <div className="rounded-xl bg-slate-50 p-4 text-sm italic text-slate-700 font-serif-reader leading-relaxed">
                  &ldquo;{current.contextSentence}&rdquo;
                </div>
              )}

              <div className="grid grid-cols-4 gap-2 pt-2">
                <button
                  onClick={() => handleRate('again')}
                  className="rounded-xl border border-rose-200 bg-rose-50 py-2.5 text-xs font-bold text-rose-700 hover:bg-rose-100 cursor-pointer"
                >
                  Ulangi
                </button>
                <button
                  onClick={() => handleRate('hard')}
                  className="rounded-xl border border-amber-200 bg-amber-50 py-2.5 text-xs font-bold text-amber-700 hover:bg-amber-100 cursor-pointer"
                >
                  Sulit
                </button>
                <button
                  onClick={() => handleRate('good')}
                  className="rounded-xl border border-sky-200 bg-sky-50 py-2.5 text-xs font-bold text-sky-700 hover:bg-sky-100 cursor-pointer"
                >
                  Bagus
                </button>
                <button
                  onClick={() => handleRate('easy')}
                  className="rounded-xl border border-emerald-200 bg-emerald-50 py-2.5 text-xs font-bold text-emerald-700 hover:bg-emerald-100 cursor-pointer"
                >
                  Mudah
                </button>
              </div>
            </div>
          )}
        </div>
      )}
    </main>
  );
};
