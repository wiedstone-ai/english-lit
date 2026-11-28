import React, { useEffect, useMemo, useState } from 'react';
import {
  ArrowLeft,
  ArrowRight,
  BookOpen,
  Check,
  ChevronDown,
  ChevronUp,
  Eye,
  Languages,
  ListOrdered,
  Minus,
  PanelRightClose,
  PanelRightOpen,
  Plus,
  Volume2,
  X,
} from 'lucide-react';
import { BookManifest, ChapterData, DictEntry, ReaderTheme, WordStatus } from '../types';
import { useVocab } from '../store/vocabStore';
import { speakText } from '../utils/tts';
import { tokenizeParagraph } from '../utils/tokenizer';
import { summarizeParagraph } from '../utils/summarizer';
import { getTrackForBook } from '../utils/gamification';
import { ChapterQuiz } from '../components/ChapterQuiz';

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
  const initialParams = new URLSearchParams(window.location.search);
  const bookId = initialParams.get('book') || '';
  const [selectedCh, setSelectedCh] = useState<string>(initialParams.get('ch') || '');

  const [book, setBook] = useState<BookManifest | null>(null);
  const [chapter, setChapter] = useState<ChapterData | null>(null);
  const [loadingBook, setLoadingBook] = useState(true);
  const [loadingChapter, setLoadingChapter] = useState(false);
  const [showPreview, setShowPreview] = useState(false);
  const [showSummaries, setShowSummaries] = useState(false);
  const [showTranslation, setShowTranslation] = useState(false);
  const [activeWord, setActiveWord] = useState<ActiveWord | null>(null);
  const [dictResult, setDictResult] = useState<DictEntry | null>(null);
  const [dictLoading, setDictLoading] = useState(false);

  const base = import.meta.env.BASE_URL;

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
    if (!bookId) {
      setLoadingBook(false);
      return;
    }
    setLoadingBook(true);
    setBook(null);
    setChapter(null);
    fetch(`${base}data/books/${bookId}/meta.json`, { cache: 'no-cache' })
      .then((r) => (r.ok ? r.json() : null))
      .then((data: BookManifest | null) => {
        setBook(data);
        setLoadingBook(false);
      })
      .catch(() => setLoadingBook(false));
  }, [bookId, base]);

  const currentChapterId = selectedCh || book?.chapters[0]?.id;
  const currentChapterIdx = book?.chapters.findIndex((c) => c.id === currentChapterId) ?? -1;

  useEffect(() => {
    if (!book || !currentChapterId) return;
    setLoadingChapter(true);
    setActiveWord(null);
    fetch(`${base}data/books/${book.id}/${currentChapterId}.json`)
      .then((r) => (r.ok ? r.json() : null))
      .then((data: ChapterData | null) => {
        setChapter(data);
        setLoadingChapter(false);
        window.scrollTo({ top: 0, behavior: 'smooth' });
      })
      .catch(() => setLoadingChapter(false));

    saveProgress(book.id, currentChapterId);
  }, [book?.id, currentChapterId, base]);

  const previewWords = useMemo(() => {
    if (!chapter) return [];
    const list: Array<{ lemma: string; entry: DictEntry }> = [];
    for (const lemma of chapter.uniqueLemmas) {
      if (getWordStatus(lemma, false) !== 'known' && localDict[lemma]) {
        list.push({ lemma, entry: localDict[lemma] });
      }
      if (list.length >= 8) break;
    }
    return list;
  }, [chapter, localDict]);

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

  const goToChapter = (chId: string) => {
    setSelectedCh(chId);
    const url = new URL(window.location.href);
    url.searchParams.set('ch', chId);
    window.history.replaceState({}, '', url.toString());
  };

  const theme = THEME_CLASSES[settings.theme];

  if (loadingBook) {
    return <div className="py-20 text-center text-slate-500">Loading book...</div>;
  }

  if (!book) {
    return (
      <div className="py-20 text-center">
        <p className="text-slate-600 mb-4">Book not found.</p>
        <a href={`${base}index.html`} className="text-sm font-semibold text-slate-900 underline">
          Back to Home
        </a>
      </div>
    );
  }

  const isA2 = book.cefr === 'A2' && !book.isUnabridged;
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

  const activeStatus = activeWord
    ? getWordStatus(activeWord.lemma, activeWord.isCommonA1)
    : 'new';

  const prevChapter = currentChapterIdx > 0 ? book.chapters[currentChapterIdx - 1] : null;
  const nextChapter =
    currentChapterIdx >= 0 && currentChapterIdx < book.chapters.length - 1
      ? book.chapters[currentChapterIdx + 1]
      : null;

  return (
    <div className={`min-h-[calc(100vh-61px)] transition-colors ${theme.page}`}>
      <div className={`sticky top-[61px] z-20 border-b backdrop-blur ${theme.card}`}>
        <div className="mx-auto flex max-w-3xl flex-wrap items-center justify-between gap-3 px-4 py-2.5">
          <div className="flex items-center gap-3 min-w-0">
            <a
              href={backHref}
              className={`inline-flex items-center gap-1 text-xs font-medium hover:underline ${theme.muted}`}
            >
              <ArrowLeft className="h-3.5 w-3.5" />
              {backLabel}
            </a>
            <a
              href={`${base}book.html?book=${book.id}`}
              className={`inline-flex items-center gap-1 text-xs font-semibold hover:underline ${theme.muted}`}
              title={isA2 ? 'Buka Daftar Isi & Bibliografi' : 'Open Table of Contents & Bibliography'}
            >
              <ListOrdered className="h-3.5 w-3.5" />
              <span className="hidden sm:inline">{isA2 ? 'Daftar Isi' : 'Contents'}</span>
            </a>
            <select
              value={currentChapterId || ''}
              onChange={(e) => goToChapter(e.target.value)}
              className="max-w-[200px] sm:max-w-xs truncate rounded-lg border border-slate-300/60 bg-transparent px-2.5 py-1 text-xs font-semibold outline-none"
            >
              {book.chapters.map((ch) => (
                <option key={ch.id} value={ch.id} className="text-slate-900">
                  {ch.title} ({ch.wordCount.toLocaleString()} {isA2 ? 'kata' : 'words'})
                </option>
              ))}
            </select>
          </div>

          <div className="flex items-center gap-2">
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

            {chapter?.translationsId && chapter.translationsId.length > 0 && (
              <button
                onClick={() => setShowTranslation((v) => !v)}
                className={`inline-flex items-center gap-1.5 rounded-lg border px-2.5 py-1 text-xs font-semibold cursor-pointer transition-colors ${
                  showTranslation
                    ? 'border-emerald-500 bg-emerald-500/15 text-emerald-700 dark:text-emerald-300'
                    : `border-slate-300/50 ${theme.muted} hover:bg-slate-500/10`
                }`}
                title="Show / hide Indonesian translation"
              >
                <Languages className="h-3.5 w-3.5" />
                <span className="hidden sm:inline">
                  {showTranslation ? 'Hide ID' : 'Translation (ID)'}
                </span>
              </button>
            )}

            {book.isUnabridged && (
              <button
                onClick={() => setShowSummaries((v) => !v)}
                className={`inline-flex items-center gap-1.5 rounded-lg border px-2.5 py-1 text-xs font-semibold cursor-pointer transition-colors ${
                  showSummaries
                    ? 'border-amber-500 bg-amber-500/15 text-amber-700 dark:text-amber-300'
                    : `border-slate-300/50 ${theme.muted} hover:bg-slate-500/10`
                }`}
                title="Buka / tutup kolom ringkasan tiap paragraf"
              >
                {showSummaries ? (
                  <PanelRightClose className="h-3.5 w-3.5" />
                ) : (
                  <PanelRightOpen className="h-3.5 w-3.5" />
                )}
                <span className="hidden sm:inline">
                  {showSummaries ? 'Close Summary' : 'Summary'}
                </span>
              </button>
            )}
          </div>
        </div>
      </div>

      <div
        className={`mx-auto px-4 py-8 pb-44 transition-all ${
          book.isUnabridged && showSummaries ? 'max-w-5xl' : 'max-w-3xl'
        }`}
      >
        <div className="mb-6">
          <div className={`text-xs font-semibold uppercase tracking-wider ${theme.muted}`}>
            {book.title} • CEFR {book.cefr}
            {book.isUnabridged ? ' • Unabridged' : ''}
          </div>
          <h1 className="mt-1 font-serif-reader text-2xl sm:text-3xl font-bold">
            {chapter?.title || (isA2 ? 'Memuat bab...' : 'Loading chapter...')}
          </h1>
          {chapter && (
            <p className={`mt-1 text-xs ${theme.muted}`}>
              {chapter.wordCount.toLocaleString()} {isA2 ? 'kata' : 'words'} •{' '}
              {chapter.uniqueLemmas.length.toLocaleString()}{' '}
              {isA2 ? 'kosakata unik' : 'unique words'}
            </p>
          )}
        </div>

        {previewWords.length > 0 && (
          <div className={`mb-8 rounded-xl border p-4 ${theme.card}`}>
            <button
              onClick={() => setShowPreview(!showPreview)}
              className="flex w-full items-center justify-between text-left cursor-pointer"
            >
              <div className="flex items-center gap-2 text-sm font-semibold">
                <BookOpen className="h-4 w-4 text-amber-600" />
                <span>
                  Pre-Reading Vocabulary Preview ({previewWords.length}{' '}
                  {isA2 ? 'kata kunci' : 'key words'})
                </span>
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

        {loadingChapter || !chapter ? (
          <div className={`py-12 text-center text-sm ${theme.muted}`}>
            {isA2 ? 'Memuat isi bab...' : 'Loading chapter...'}
          </div>
        ) : (
          <>
            {chapter.illustration && (
              <figure className={`mb-8 overflow-hidden rounded-2xl border p-3 sm:p-4 ${theme.card}`}>
                <img
                  src={`${base}${chapter.illustration.src}`}
                  alt={chapter.illustration.caption}
                  className="mx-auto max-h-96 w-auto rounded-lg object-contain"
                />
                <figcaption className={`mt-2.5 text-center text-xs italic ${theme.muted}`}>
                  {chapter.illustration.caption}
                </figcaption>
              </figure>
            )}

            <article
              className="font-serif-reader space-y-6"
              style={{ fontSize: `${settings.fontSize}px`, lineHeight: settings.lineHeight }}
            >
              {chapter.paragraphs.map((para, pIdx) => {
                const raw = typeof para === 'string' ? para : para.raw;
                const tokens = typeof para === 'string' ? tokenizeParagraph(para) : para.tokens;
                const summary =
                  book.isUnabridged && showSummaries ? summarizeParagraph(raw) : '';
                const translation =
                  showTranslation && chapter.translationsId?.[pIdx]
                    ? chapter.translationsId[pIdx]
                    : '';
                return (
                  <div
                    key={pIdx}
                    className={
                      book.isUnabridged && showSummaries
                        ? 'grid grid-cols-1 lg:grid-cols-[minmax(0,1fr)_260px] gap-3 lg:gap-6 items-start'
                        : ''
                    }
                  >
                    <div>
                      <p>
                        {tokens.map((tok, tIdx) => {
                          if (!tok.w || !tok.l) {
                            return <React.Fragment key={tIdx}>{tok.t}</React.Fragment>;
                          }
                          const status = getWordStatus(tok.l, tok.c);
                          const isSelected =
                            activeWord?.lemma === tok.l && activeWord?.surface === tok.t;

                          let highlightClass =
                            'hover:bg-slate-400/20 rounded px-0.5 -mx-0.5 transition-colors';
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
                              onClick={() => handleWordClick(tok.t, tok.l!, raw, Boolean(tok.c))}
                              onKeyDown={(e) => {
                                if (e.key === 'Enter' || e.key === ' ') {
                                  e.preventDefault();
                                  handleWordClick(tok.t, tok.l!, raw, Boolean(tok.c));
                                }
                              }}
                              className={`cursor-pointer ${highlightClass}`}
                            >
                              {tok.t}
                            </span>
                          );
                        })}
                      </p>
                      {translation && (
                        <p className={`mt-2 font-sans text-sm italic leading-relaxed pl-3 border-l-2 border-emerald-500/50 ${theme.muted}`}>
                          {translation}
                        </p>
                      )}
                    </div>

                    {book.isUnabridged && showSummaries && summary && (
                      <aside
                        className={`font-sans rounded-xl border p-3 text-xs leading-relaxed ${theme.card}`}
                      >
                        <div className="flex items-center justify-between gap-2 mb-1">
                          <span className={`font-bold uppercase tracking-wider text-[10px] ${theme.muted}`}>
                            Summary §{pIdx + 1}
                          </span>
                          <button
                            onClick={() => setShowSummaries(false)}
                            className={`p-0.5 rounded hover:bg-slate-500/10 cursor-pointer ${theme.muted}`}
                            title="Tutup kolom ringkasan"
                          >
                            <X className="h-3 w-3" />
                          </button>
                        </div>
                        <p className={theme.muted}>{summary}</p>
                      </aside>
                    )}
                  </div>
                );
              })}
            </article>

            <ChapterQuiz
              bookId={book.id}
              chapterId={chapter.id}
              totalChaptersInBook={book.chapters.length}
              track={getTrackForBook(book.cefr, book.isUnabridged)}
              paragraphsRaw={chapter.paragraphs.map((p) => (typeof p === 'string' ? p : p.raw))}
              uniqueLemmas={chapter.uniqueLemmas}
              localDict={localDict}
              cardClass={theme.card}
              mutedClass={theme.muted}
            />
          </>
        )}

        <div className="mt-12 pt-6 border-t border-slate-300/40 flex items-center justify-between gap-4">
          {prevChapter ? (
            <button
              onClick={() => goToChapter(prevChapter.id)}
              className={`inline-flex items-center gap-2 rounded-xl border px-4 py-2.5 text-sm font-semibold cursor-pointer ${theme.card}`}
            >
              <ArrowLeft className="h-4 w-4" />
              <span>{prevChapter.title}</span>
            </button>
          ) : (
            <div />
          )}

          {nextChapter && (
            <button
              onClick={() => goToChapter(nextChapter.id)}
              className="inline-flex items-center gap-2 rounded-xl bg-slate-900 px-4 py-2.5 text-sm font-semibold text-white hover:bg-slate-800 cursor-pointer"
            >
              <span>{isA2 ? `Lanjut: ${nextChapter.title}` : `Next: ${nextChapter.title}`}</span>
              <ArrowRight className="h-4 w-4" />
            </button>
          )}
        </div>
      </div>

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
                      ({isA2 ? 'dasar' : 'lemma'}: <strong>{activeWord.lemma}</strong>)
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
                    title="Listen to pronunciation"
                  >
                    <Volume2 className="h-3.5 w-3.5" />
                    Listen
                  </button>
                </div>

                <div className="mt-2 text-sm leading-relaxed">
                  {dictLoading ? (
                    <span className={theme.muted}>Looking up definition...</span>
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
                      Offline definition not available for this word. You can still mark its status.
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
              <span className={`text-xs ${theme.muted}`}>Mark word status:</span>
              <div className="flex items-center gap-2">
                {(['new', 'learning', 'known'] as WordStatus[]).map((st) => {
                  const labels: Record<WordStatus, string> = {
                    new: 'New',
                    learning: 'Learning (SRS)',
                    known: 'Known',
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
