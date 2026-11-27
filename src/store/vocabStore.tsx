import React, { createContext, useContext, useEffect, useMemo, useState } from 'react';
import {
  DictEntry,
  ReaderSettings,
  ReadingProgress,
  SavedWord,
  WordStatus,
} from '../types';
import { calculateNextReview, ReviewRating } from '../utils/srs';

const STORAGE_KEY_WORDS = 'litera_vocab_words_v1';
const STORAGE_KEY_SETTINGS = 'litera_vocab_settings_v1';
const STORAGE_KEY_PROGRESS = 'litera_vocab_progress_v1';
const STORAGE_KEY_DICT_CACHE = 'litera_vocab_dict_cache_v1';

const DEFAULT_SETTINGS: ReaderSettings = {
  theme: 'sepia',
  fontSize: 19,
  lineHeight: 1.8,
  highlightLearning: true,
};

interface VocabContextValue {
  words: Record<string, SavedWord>;
  settings: ReaderSettings;
  progress: Record<string, ReadingProgress>;
  localDict: Record<string, DictEntry>;
  setWordStatus: (
    lemma: string,
    status: WordStatus,
    extra?: Partial<Omit<SavedWord, 'lemma' | 'status'>>
  ) => void;
  reviewWord: (lemma: string, rating: ReviewRating) => void;
  removeWord: (lemma: string) => void;
  updateSettings: (patch: Partial<ReaderSettings>) => void;
  saveProgress: (bookId: string, chapterId: string) => void;
  lookupWord: (lemma: string, surface?: string) => Promise<DictEntry | null>;
  getWordStatus: (lemma: string, isCommonA1?: boolean) => WordStatus;
  exportData: () => string;
  importData: (jsonStr: string) => boolean;
}

const VocabContext = createContext<VocabContextValue | null>(null);

function safeLoad<T>(key: string, fallback: T): T {
  try {
    const raw = localStorage.getItem(key);
    return raw ? (JSON.parse(raw) as T) : fallback;
  } catch {
    return fallback;
  }
}

export const VocabProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [words, setWords] = useState<Record<string, SavedWord>>(() =>
    safeLoad(STORAGE_KEY_WORDS, {})
  );
  const [settings, setSettings] = useState<ReaderSettings>(() =>
    safeLoad(STORAGE_KEY_SETTINGS, DEFAULT_SETTINGS)
  );
  const [progress, setProgress] = useState<Record<string, ReadingProgress>>(() =>
    safeLoad(STORAGE_KEY_PROGRESS, {})
  );
  const [localDict, setLocalDict] = useState<Record<string, DictEntry>>({});
  const [apiDictCache, setApiDictCache] = useState<Record<string, DictEntry>>(() =>
    safeLoad(STORAGE_KEY_DICT_CACHE, {})
  );

  useEffect(() => {
    fetch(`${import.meta.env.BASE_URL}data/dictionary.json`)
      .then((res) => (res.ok ? res.json() : {}))
      .then((data) => setLocalDict(data))
      .catch(() => {});
  }, []);

  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEY_WORDS, JSON.stringify(words));
    } catch {}
  }, [words]);

  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEY_SETTINGS, JSON.stringify(settings));
    } catch {}
  }, [settings]);

  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEY_PROGRESS, JSON.stringify(progress));
    } catch {}
  }, [progress]);

  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEY_DICT_CACHE, JSON.stringify(apiDictCache));
    } catch {}
  }, [apiDictCache]);

  const setWordStatus: VocabContextValue['setWordStatus'] = (lemma, status, extra) => {
    const key = lemma.toLowerCase();
    setWords((prev) => {
      const existing = prev[key];
      const now = Date.now();
      return {
        ...prev,
        [key]: {
          lemma: key,
          surface: extra?.surface || existing?.surface || key,
          status,
          meaningId: extra?.meaningId ?? existing?.meaningId,
          meaningEn: extra?.meaningEn ?? existing?.meaningEn,
          pos: extra?.pos ?? existing?.pos,
          ipa: extra?.ipa ?? existing?.ipa,
          contextSentence: extra?.contextSentence ?? existing?.contextSentence,
          bookTitle: extra?.bookTitle ?? existing?.bookTitle,
          interval: existing?.interval ?? 0,
          easeFactor: existing?.easeFactor ?? 2.5,
          repetitions: existing?.repetitions ?? 0,
          nextReviewAt:
            status === 'learning'
              ? existing?.nextReviewAt ?? now
              : existing?.nextReviewAt ?? now + 7 * 24 * 60 * 60 * 1000,
          updatedAt: now,
        },
      };
    });
  };

  const reviewWord = (lemma: string, rating: ReviewRating) => {
    const key = lemma.toLowerCase();
    setWords((prev) => {
      const existing = prev[key];
      if (!existing) return prev;
      return {
        ...prev,
        [key]: calculateNextReview(existing, rating),
      };
    });
  };

  const removeWord = (lemma: string) => {
    const key = lemma.toLowerCase();
    setWords((prev) => {
      const next = { ...prev };
      delete next[key];
      return next;
    });
  };

  const updateSettings = (patch: Partial<ReaderSettings>) => {
    setSettings((prev) => ({ ...prev, ...patch }));
  };

  const saveProgress = (bookId: string, chapterId: string) => {
    setProgress((prev) => ({
      ...prev,
      [bookId]: { bookId, chapterId, updatedAt: Date.now() },
    }));
  };

  const getWordStatus = (lemma: string, isCommonA1 = false): WordStatus => {
    const key = lemma.toLowerCase();
    if (words[key]) return words[key].status;
    if (isCommonA1) return 'known';
    return 'new';
  };

  const lookupWord = async (lemma: string, surface?: string): Promise<DictEntry | null> => {
    const key = lemma.toLowerCase();
    if (localDict[key]) return localDict[key];
    if (surface && localDict[surface.toLowerCase()]) return localDict[surface.toLowerCase()];
    if (apiDictCache[key]) return apiDictCache[key];

    const query = (surface || key).toLowerCase();
    try {
      const res = await fetch(`https://api.dictionaryapi.dev/api/v2/entries/en/${encodeURIComponent(query)}`);
      if (!res.ok) {
        if (query !== key) {
          const fallbackRes = await fetch(
            `https://api.dictionaryapi.dev/api/v2/entries/en/${encodeURIComponent(key)}`
          );
          if (!fallbackRes.ok) return null;
          const fallbackJson = await fallbackRes.json();
          const parsed = parseFreeDict(fallbackJson);
          if (parsed) setApiDictCache((p) => ({ ...p, [key]: parsed }));
          return parsed;
        }
        return null;
      }
      const json = await res.json();
      const parsed = parseFreeDict(json);
      if (parsed) setApiDictCache((p) => ({ ...p, [key]: parsed }));
      return parsed;
    } catch {
      return null;
    }
  };

  const exportData = () => {
    return JSON.stringify(
      {
        version: 1,
        exportedAt: new Date().toISOString(),
        words,
        settings,
        progress,
      },
      null,
      2
    );
  };

  const importData = (jsonStr: string): boolean => {
    try {
      const parsed = JSON.parse(jsonStr);
      if (parsed.words && typeof parsed.words === 'object') setWords(parsed.words);
      if (parsed.settings && typeof parsed.settings === 'object') {
        setSettings({ ...DEFAULT_SETTINGS, ...parsed.settings });
      }
      if (parsed.progress && typeof parsed.progress === 'object') setProgress(parsed.progress);
      return true;
    } catch {
      return false;
    }
  };

  const value = useMemo<VocabContextValue>(
    () => ({
      words,
      settings,
      progress,
      localDict,
      setWordStatus,
      reviewWord,
      removeWord,
      updateSettings,
      saveProgress,
      lookupWord,
      getWordStatus,
      exportData,
      importData,
    }),
    [words, settings, progress, localDict, apiDictCache]
  );

  return <VocabContext.Provider value={value}>{children}</VocabContext.Provider>;
};

function parseFreeDict(json: unknown): DictEntry | null {
  if (!Array.isArray(json) || json.length === 0) return null;
  const entry = json[0] as {
    phonetic?: string;
    phonetics?: Array<{ text?: string }>;
    meanings?: Array<{ partOfSpeech?: string; definitions?: Array<{ definition?: string }> }>;
  };
  const ipa = entry.phonetic || entry.phonetics?.find((p) => p.text)?.text;
  const firstMeaning = entry.meanings?.[0];
  const def = firstMeaning?.definitions?.[0]?.definition;
  if (!def) return null;
  return {
    pos: firstMeaning?.partOfSpeech ? `${firstMeaning.partOfSpeech}.` : '',
    ipa,
    en: def,
  };
}

export function useVocab(): VocabContextValue {
  const ctx = useContext(VocabContext);
  if (!ctx) throw new Error('useVocab must be used inside VocabProvider');
  return ctx;
}
