import { SavedWord } from '../types';

export type ReviewRating = 'again' | 'hard' | 'good' | 'easy';

const DAY_MS = 24 * 60 * 60 * 1000;

/**
 * Simplified SM-2 Spaced Repetition calculation.
 */
export function calculateNextReview(word: SavedWord, rating: ReviewRating): SavedWord {
  const now = Date.now();
  let { interval, easeFactor, repetitions } = word;

  if (rating === 'again') {
    repetitions = 0;
    interval = 0;
    easeFactor = Math.max(1.3, easeFactor - 0.2);
    return {
      ...word,
      repetitions,
      interval,
      easeFactor,
      status: 'learning',
      nextReviewAt: now + 10 * 60 * 1000, // 10 minutes
      updatedAt: now,
    };
  }

  if (rating === 'hard') {
    interval = repetitions === 0 ? 1 : Math.max(1, Math.round(interval * 1.2));
    easeFactor = Math.max(1.3, easeFactor - 0.15);
    repetitions += 1;
  } else if (rating === 'good') {
    if (repetitions === 0) interval = 1;
    else if (repetitions === 1) interval = 3;
    else interval = Math.round(interval * easeFactor);
    repetitions += 1;
  } else if (rating === 'easy') {
    if (repetitions === 0) interval = 3;
    else if (repetitions === 1) interval = 6;
    else interval = Math.round(interval * easeFactor * 1.3);
    easeFactor = easeFactor + 0.15;
    repetitions += 1;
  }

  const nextStatus = repetitions >= 3 && interval >= 7 ? 'known' : 'learning';

  return {
    ...word,
    repetitions,
    interval,
    easeFactor,
    status: nextStatus,
    nextReviewAt: now + interval * DAY_MS,
    updatedAt: now,
  };
}

export function formatIntervalLabel(days: number): string {
  if (days <= 0) return '10 menit';
  if (days === 1) return '1 hari';
  return `${days} hari`;
}
