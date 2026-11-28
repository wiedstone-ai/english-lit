import { DictEntry } from '../types';
import { lemmatize } from './tokenizer';

export interface QuizQuestion {
  id: string;
  type: 'vocab' | 'comprehension';
  prompt: string;
  context?: string;
  options: string[];
  correctIndex: number;
}

function shuffle<T>(arr: T[]): T[] {
  const copy = [...arr];
  for (let i = copy.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

/**
 * Generate up to 5 multiple-choice questions (vocabulary + chapter comprehension)
 * directly from a chapter's text and dictionary entries.
 */
export function generateChapterQuiz(
  paragraphsRaw: string[],
  uniqueLemmas: string[],
  localDict: Record<string, DictEntry>
): QuizQuestion[] {
  const questions: QuizQuestion[] = [];
  const allDictEntries = Object.entries(localDict);

  // 1. Vocabulary questions (up to 3)
  const matchingDictLemmas = uniqueLemmas.filter((l) => Boolean(localDict[l]));
  const pickedVocab = shuffle(matchingDictLemmas).slice(0, 3);

  for (const lemma of pickedVocab) {
    const entry = localDict[lemma];
    const correctMeaning = entry.en;
    const distractors = shuffle(
      allDictEntries
        .filter(([k, v]) => k !== lemma && v.en !== correctMeaning)
        .map(([, v]) => v.en)
    ).slice(0, 3);

    if (distractors.length < 3) continue;

    // Find a sentence in the chapter containing this lemma
    const samplePara = paragraphsRaw.find((p) =>
      p.toLowerCase().includes(lemma.toLowerCase())
    );

    const options = shuffle([correctMeaning, ...distractors]);
    questions.push({
      id: `vocab-${lemma}`,
      type: 'vocab',
      prompt: `What is the meaning of "${lemma}" (${entry.pos || 'word'})?`,
      context: samplePara ? samplePara.slice(0, 220) + (samplePara.length > 220 ? '…' : '') : undefined,
      options,
      correctIndex: options.indexOf(correctMeaning),
    });
  }

  // 2. Chapter comprehension / context fill-in-the-blank questions (fill up to 5 total)
  const candidateSentences: string[] = [];
  for (const p of paragraphsRaw) {
    const sents = p
      .split(/(?<=[.!?])\s+/)
      .map((s) => s.trim())
      .filter((s) => {
        const wc = s.split(/\s+/).length;
        return wc >= 10 && wc <= 30;
      });
    candidateSentences.push(...sents);
  }

  const contentPool = uniqueLemmas.filter((w) => w.length >= 5);
  const pickedSentences = shuffle(candidateSentences);

  for (const sent of pickedSentences) {
    if (questions.length >= 5) break;
    const words = sent.match(/\b[A-Za-z]{5,}\b/g) || [];
    const targetWord = words.find((w) => !questions.some((q) => q.id.includes(w.toLowerCase())));
    if (!targetWord) continue;

    const targetLemma = lemmatize(targetWord);
    const distractors = shuffle(
      contentPool.filter(
        (w) => w !== targetLemma && w !== targetWord.toLowerCase() && Math.abs(w.length - targetWord.length) <= 4
      )
    ).slice(0, 3);

    if (distractors.length < 3) continue;

    const blanked = sent.replace(new RegExp(`\\b${targetWord}\\b`), '________');
    const options = shuffle([targetWord, ...distractors]);
    questions.push({
      id: `comp-${questions.length}-${targetLemma}`,
      type: 'comprehension',
      prompt: 'Choose the word that accurately completes this sentence from the chapter:',
      context: blanked,
      options,
      correctIndex: options.indexOf(targetWord),
    });
  }

  return questions.slice(0, 5);
}
