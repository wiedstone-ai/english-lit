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

export interface ChapterIllustration {
  src: string;
  caption: string;
}

export interface ChapterData {
  id: string;
  title: string;
  wordCount: number;
  illustration?: ChapterIllustration;
  uniqueLemmas: string[];
  paragraphs: Array<string | ParagraphData>;
  translationsId?: string[];
}

export interface ChapterSummary {
  id: string;
  title: string;
  wordCount: number;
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
  coverImage?: string;
  isUnabridged?: boolean;
  unabridgedType?: 'fiction' | 'nonfiction';
  category?: string;
  canonSource?: string;
  description: string;
  chapterCount: number;
  totalWords: number;
  uniqueLemmas: string[];
}

export interface BookManifest extends Omit<BookMeta, 'chapterCount' | 'totalWords' | 'uniqueLemmas'> {
  chapters: ChapterSummary[];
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

export type LevelTrack = 'A1' | 'A2' | 'B1' | 'B2' | 'Unabridged';

export interface MemberProfile {
  email: string;
  emailVerified: boolean;
  name: string;
  dob: string;
  city: string;
  country: string;
  totalXp: number;
  xpByLevel: Record<LevelTrack, number>;
  ranksByLevel: Record<LevelTrack, string>;
  completedBooks: string[];
  completedChapters: string[]; // format: `${bookId}::${chapterId}`
  difficultVocab: string[];
  masteredVocab: string[];
}
