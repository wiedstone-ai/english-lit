import React, { useEffect, useMemo, useState } from 'react';
import { Link, useParams, useSearchParams } from 'react-router-dom';
import {
  ArrowLeft,
  BookOpen,
  Check,
  ChevronDown,
  ChevronUp,
  Eye,
  Minus,
  Plus,
  Volume2,
  X,
} from 'lucide-react';
import { BookDetail, DictEntry, ReaderTheme, WordStatus } from '../types';
import { useVocab } from '../store/vocabStore';
import { speakText } from '../utils/tts';

interface ActiveWord {
  surface: string;
  lemma: string;
  sentence: string;
  isCommonA1: boolean;
}

const THEME_CLASSES: Record<ReaderTheme, { page: string; card: string; text: string; muted: string }> = {
  light: {
    page: 'bg-slate-50 text-slate-900',
    card: 'bg-white border-slate-200',
    text: 'text-slate-900',
    muted: 'text-slate-500',
  },
  sepia: {
    page: 'bg-[#f6f0e4] text-[#2c251d]',
    card: 'bg-[#fbf7ee] border-[#e4d9c5]',
    text: 'text-[#2c251d]',
    muted: 'text-[#736452]',
  },
  dark: {
    page: 'bg-slate-950 text-slate-100',
    card: 'bg-slate-900 border-slate-800',
    text: 'text-slate-100',
    muted: 'text-slate-400',
  },
};

export const ReaderPage: React.FC = () => {
  const { bookId } = useParams<{ bookId: string }>();
  const [searchParams, setSearchParams] = useSearchParams();
  const [book, setBook] = useState<BookDetail | null>(null);
  const [loading, setLoading] = useState(true);
  const [showPreview, setShowPreview] = useState(false);
  const [activeWord, setActiveWord] = useState<ActiveWord | null>(null);
  const [dictResult, setDictResult] = useState<DictEntry | null>(null);
  const [dictLoading, setDictLoading] = useState(false);

  const {
    settings,
    updateSettings,
    saveProgress,
    lookupWord,
    getWordStatus,
    setWordStatus,
    localDict,
  } = useVocab();

  useEffect(() => {
    if (!bookId) return;
    setLoading(true);
    fetch(`${import.meta.env.BASE_URL}data/books/${bookId}.json`)
      .then((r) => r.json())
      .then((data: BookDetail) => {
        setBook(data);
        setLoading(false);
      })
      .catch(() => setLoading(false));
  }, [bookId]);

  const currentChapterId = searchParams.get('ch') || book?.chapters[0]?.id;
  const currentChapter = useMemo(
    () => book?.chapters.find((c) => c.id === currentChapterId) || book?.chapters[0],
    [book, currentChapterId]
  );

  useEffect(() => {
    if (book && currentChapter) {
      saveProgress(book.id, currentChapter.id);
    }
  }, [book?.id, currentChapter?.id]);

  // Pre-reading vocabulary preview: pick up to 8 non-known lemmas in this chapter that exist in localDict
  const previewWords = useMemo(() => {
    if (!currentChapter) return [];
    const list: Array<{ lemma: string; entry: DictEntry }> = [];
    for (const lemma of currentChapter.uniqueLemmas) {
      if (getWordStatus(lemma, false) !== 'known' && localDict[lemma]) {
        list.push({ lemma, entry: localDict[lemma] });
      }
      if (list.length >= 8) break;
    }
    return list;
  }, [currentChapter, localDict]);

  const handleWordClick = async (
    surface: string,
    lemma: string,
    sentence: string,
    isCommonA1: boolean
  ) => {
    setActiveWord({ surface, lemma, sentence, isCommonA1 });
    setDictLoading(true);
    setDictResult(null);
    const res = await lookupWord(lemma, surface);
    setDictResult(res);
    setDictLoading(false);
  };

  const handleSetStatus = (status: WordStatus) => {
    if (!activeWord || !book) return;
    setWordStatus(activeWord.lemma, status, {
      surface: activeWord.surface,
      meaningId: dictResult?.id,
      meaningEn: dictResult?.en,
      pos: dictResult?.pos,
      ipa: dictResult?.ipa,
      contextSentence: activeWord.sentence,
      bookTitle: book.title,
    });
  };

  const theme = THEME_CLASSES[settings.theme];

  if (loading) {
    return <div className="py-20 text-center text-slate-500">Memuat bacaan...</div>;
  }

  if (!book || !currentChapter) {
    return (
      <div className="py-20 text-center">
        <p className="text-slate-600 mb-4">Buku tidak ditemukan.</p>
        <Link to="/" className="text-sm font-semibold text-slate-900 underline">
          Kembali ke Katalog
        </Link>
      </div>
    );
  }

  const activeStatus = activeWord
    ? getWordStatus(activeWord.lemma, activeWord.isCommonA1)
    : 'new';

  return (
    <div className={`min-h-[calc(100vh-61px)] transition-colors ${theme.page}`}>
      {/* Reader Toolbar */}
      <div className={`sticky top-[61px] z-20 border-b backdrop-blur ${theme.card}`}>
        <div className="mx-auto flex max-w-3xl flex-wrap items-center justify-between gap-3 px-4 py-2.5">
          <div className="flex items-center gap-3 min-w-0">
            <Link
              to="/"
              className={`inline-flex items-center gap-1 text-xs font-medium hover:underline ${theme.muted}`}
            >
              <ArrowLeft className="h-3.5 w-3.5" />
              Katalog
            </Link>
            <select
              value={currentChapter.id}
              onChange={(e) => {
                setSearchParams({ ch: e.target.value });
                setActiveWord(null);
              }}
              className="max-w-[200px] sm:max-w-xs truncate rounded-lg border border-slate-300/60 bg-transparent px-2.5 py-1 text-xs font-semibold outline-none"
            >
              {book.chapters.map((ch) => (
                <option key={ch.id} value={ch.id} className="text-slate-900">
                  {ch.title}
                </option>
              ))}
            </select>
          </div>

          <div className="flex items-center gap-2">
            {/* Theme pills */}
            <div className="flex items-center rounded-lg border border-slate-300/50 p-0.5 text-xs">
              {(['light', 'sepia', 'dark'] as ReaderTheme[]).map((t) => (
                <button
                  key={t}
                  onClick={() => updateSettings({ theme: t })}
                  className={`rounded-md px-2 py-1 capitalize cursor-pointer ${
                    settings.theme === t ? 'bg-slate-900 text-white' : theme.muted
                  }`}
                >
                  {t}
                </button>
              ))}
            </div>

            {/* Font size */}
            <div className="flex items-center gap-1 rounded-lg border border-slate-300/50 px-1.5 py-0.5">
              <button
                onClick={() => updateSettings({ fontSize: Math.max(15, settings.fontSize - 1) })}
                className="p-1 cursor-pointer"
                title="Perkecil huruf"
              >
                <Minus className="h-3.5 w-3.5" />
              </button>
              <span className="text-xs font-medium w-6 text-center">{settings.fontSize}</span>
              <button
                onClick={() => updateSettings({ fontSize: Math.min(26, settings.fontSize + 1) })}
                className="p-1 cursor-pointer"
                title="Perbesar huruf"
              >
                <Plus className="h-3.5 w-3.5" />
              </button>
            </div>

            <button
              onClick={() => updateSettings({ highlightLearning: !settings.highlightLearning })}
              className={`rounded-lg border border-slate-300/50 p-1.5 cursor-pointer ${
                settings.highlightLearning ? 'text-amber-600' : theme.muted
              }`}
              title="Toggle highlight kosakata"
            >
              <Eye className="h-4 w-4" />
            </button>
          </div>
        </div>
      </div>

      {/* Main Reading Area */}
      <div className="mx-auto max-w-3xl px-4 py-8 pb-44">
        <div className="mb-6">
          <div className={`text-xs font-semibold uppercase tracking-wider ${theme.muted}`}>
            {book.title} • CEFR {book.cefr}
          </div>
          <h1 className="mt-1 font-serif-reader text-2xl sm:text-3xl font-bold">
            {currentChapter.title}
          </h1>
        </div>

        {/* Pre-reading Vocabulary Preview */}
        {previewWords.length > 0 && (
          <div className={`mb-8 rounded-xl border p-4 ${theme.card}`}>
            <button
              onClick={() => setShowPreview(!showPreview)}
              className="flex w-full items-center justify-between text-left cursor-pointer"
            >
              <div className="flex items-center gap-2 text-sm font-semibold">
                <BookOpen className="h-4 w-4 text-amber-600" />
                <span>Pre-Reading Vocabulary Preview ({previewWords.length} kata kunci)</span>
              </div>
              {showPreview ? <ChevronUp className="h-4 w-4" /> : <ChevronDown className="h-4 w-4" />}
            </button>
            {showPreview && (
              <div className="mt-3 grid gap-2 sm:grid-cols-2 pt-3 border-t border-slate-200/50">
                {previewWords.map(({ lemma, entry }) => (
                  <div key={lemma} className="text-xs leading-relaxed">
                    <span className="font-bold">{lemma}</span>{' '}
                    <span className={theme.muted}>({entry.pos})</span> —{' '}
                    <span>{entry.id || entry.en}</span>
                  </div>
                ))}
              </div>
            )}
          </div>
        )}

        {/* Paragraphs */}
        <article
          className="font-serif-reader space-y-6"
          style={{ fontSize: `${settings.fontSize}px`, lineHeight: settings.lineHeight }}
        >
          {currentChapter.paragraphs.map((para, pIdx) => (
            <p key={pIdx}>
              {para.tokens.map((tok, tIdx) => {
                if (!tok.w || !tok.l) {
                  return <React.Fragment key={tIdx}>{tok.t}</React.Fragment>;
                }
                const status = getWordStatus(tok.l, tok.c);
                const isSelected =
                  activeWord?.lemma === tok.l && activeWord?.surface === tok.t;

                let highlightClass = 'hover:bg-slate-400/20 rounded px-0.5 -mx-0.5 transition-colors';
                if (settings.highlightLearning) {
                  if (status === 'learning') {
                    highlightClass +=
                      ' underline decoration-amber-500/80 decoration-2 underline-offset-4 bg-amber-500/10';
                  } else if (status === 'new' && !tok.c) {
                    highlightClass +=
                      ' underline decoration-sky-400/50 decoration-dotted underline-offset-4';
                  }
                }
                if (isSelected) {
                  highlightClass += ' ring-2 ring-slate-500 bg-slate-500/15';
                }

                return (
                  <span
                    key={tIdx}
                    role="button"
                    tabIndex={0}
                    onClick={() => handleWordClick(tok.t, tok.l!, para.raw, Boolean(tok.c))}
                    onKeyDown={(e) => {
                      if (e.key === 'Enter' || e.key === ' ') {
                        e.preventDefault();
                        handleWordClick(tok.t, tok.l!, para.raw, Boolean(tok.c));
                      }
                    }}
                    className={`cursor-pointer ${highlightClass}`}
                  >
                    {tok.t}
                  </span>
                );
              })}
            </p>
          ))}
        </article>
      </div>

      {/* Floating Word Definition Drawer */}
      {activeWord && (
        <div className="fixed inset-x-0 bottom-0 z-40 p-3 sm:p-4 pointer-events-none">
          <div
            className={`pointer-events-auto mx-auto max-w-2xl rounded-2xl border p-4 sm:p-5 shadow-xl ${theme.card}`}
          >
            <div className="flex items-start justify-between gap-3">
              <div>
                <div className="flex flex-wrap items-center gap-2">
                  <span className="text-xl font-bold">{activeWord.surface}</span>
                  {activeWord.lemma !== activeWord.surface.toLowerCase() && (
                    <span className={`text-xs ${theme.muted}`}>
                      (dasar: <strong>{activeWord.lemma}</strong>)
                    </span>
                  )}
                  {dictResult?.ipa && (
                    <span className={`text-xs font-mono ${theme.muted}`}>{dictResult.ipa}</span>
                  )}
                  {dictResult?.pos && (
                    <span className="rounded bg-slate-500/15 px-1.5 py-0.5 text-[11px] font-medium">
                      {dictResult.pos}
                    </span>
                  )}
                  <button
                    onClick={() => speakText(activeWord.surface)}
                    className="inline-flex items-center gap-1 rounded-full bg-slate-900 px-2.5 py-1 text-xs font-medium text-white hover:bg-slate-800 cursor-pointer"
                    title="Dengarkan pelafalan"
                  >
                    <Volume2 className="h-3.5 w-3.5" />
                    Dengar
                  </button>
                </div>

                <div className="mt-2 text-sm leading-relaxed">
                  {dictLoading ? (
                    <span className={theme.muted}>Mencari definisi...</span>
                  ) : dictResult ? (
                    <div>
                      {dictResult.id && (
                        <p className="font-semibold text-emerald-600 dark:text-emerald-400">
                          {dictResult.id}
                        </p>
                      )}
                      <p className={theme.muted}>{dictResult.en}</p>
                    </div>
                  ) : (
                    <p className={theme.muted}>
                      Definisi offline belum tersedia untuk kata ini. Anda tetap bisa menandai statusnya.
                    </p>
                  )}
                </div>
              </div>

              <button
                onClick={() => setActiveWord(null)}
                className={`p-1 rounded-lg hover:bg-slate-500/10 cursor-pointer ${theme.muted}`}
              >
                <X className="h-5 w-5" />
              </button>
            </div>

            <div className="mt-4 flex flex-wrap items-center justify-between gap-2 pt-3 border-t border-slate-300/40">
              <span className={`text-xs ${theme.muted}`}>Tandai status kata:</span>
              <div className="flex items-center gap-2">
                {(['new', 'learning', 'known'] as WordStatus[]).map((st) => {
                  const labels: Record<WordStatus, string> = {
                    new: 'Baru',
                    learning: 'Pelajari (SRS)',
                    known: 'Dikuasai',
                  };
                  const active = activeStatus === st;
                  return (
                    <button
                      key={st}
                      onClick={() => handleSetStatus(st)}
                      className={`inline-flex items-center gap-1 rounded-lg px-3 py-1.5 text-xs font-semibold transition-colors cursor-pointer ${
                        active
                          ? st === 'learning'
                            ? 'bg-amber-500 text-white'
                            : st === 'known'
                            ? 'bg-emerald-600 text-white'
                            : 'bg-slate-700 text-white'
                          : 'border border-slate-300/60 hover:bg-slate-500/10'
                      }`}
                    >
                      {active && <Check className="h-3.5 w-3.5" />}
                      {labels[st]}
                    </button>
                  );
                })}
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
