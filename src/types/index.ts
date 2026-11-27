export type WordStatus = 'new' | 'learning' | 'known';

export interface WordToken {
  t: string; // raw text
  w: boolean; // is word
  l?: string; // lemma
  c?: boolean; // is common A1 word
}

export interface ParagraphData {
  raw: string;
  tokens: WordToken[];
}

export interface ChapterData {
  id: string;
  title: string;
  uniqueLemmas: string[];
  paragraphs: ParagraphData[];
}

export interface BookMeta {
  id: string;
  title: string;
  author: string;
  cefr: string;
  toeflIbt: string;
  toeflItp: string;
  estimatedPages: number;
  estimatedTime: string;
  coverColor: string;
  description: string;
  chapterCount: number;
  totalWords: number;
  uniqueLemmas: string[];
}

export interface BookDetail extends Omit<BookMeta, 'chapterCount' | 'totalWords' | 'uniqueLemmas'> {
  chapters: ChapterData[];
}

export interface DictEntry {
  pos: string;
  ipa?: string;
  id?: string;
  en: string;
  cefr?: string;
}

export interface SavedWord {
  lemma: string;
  surface: string;
  status: WordStatus;
  meaningId?: string;
  meaningEn?: string;
  pos?: string;
  ipa?: string;
  contextSentence?: string;
  bookTitle?: string;
  // SRS fields (SM-2)
  interval: number; // days
  easeFactor: number;
  repetitions: number;
  nextReviewAt: number; // timestamp ms
  updatedAt: number;
}

export type ReaderTheme = 'light' | 'sepia' | 'dark';

export interface ReaderSettings {
  theme: ReaderTheme;
  fontSize: number; // px
  lineHeight: number;
  highlightLearning: boolean;
}

export interface ReadingProgress {
  bookId: string;
  chapterId: string;
  updatedAt: number;
}
