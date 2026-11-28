import { LevelTrack } from '../types';

export const RANK_LADDERS: Record<LevelTrack, Array<{ minXp: number; title: string }>> = {
  A1: [
    { minXp: 0, title: 'First Steps' },
    { minXp: 60, title: 'Word Starter' },
    { minXp: 150, title: 'Sentence Builder' },
    { minXp: 300, title: 'A1 Master' },
  ],
  A2: [
    { minXp: 0, title: 'Novice Reader' },
    { minXp: 100, title: 'Word Explorer' },
    { minXp: 250, title: 'Fable Scholar' },
    { minXp: 500, title: 'A2 Master' },
  ],
  B1: [
    { minXp: 0, title: 'Apprentice' },
    { minXp: 150, title: 'Storyteller' },
    { minXp: 350, title: 'B1 Voyager' },
    { minXp: 700, title: 'B1 Master' },
  ],
  B2: [
    { minXp: 0, title: 'Analyst' },
    { minXp: 200, title: 'Critic' },
    { minXp: 450, title: 'B2 Scholar' },
    { minXp: 900, title: 'B2 Master' },
  ],
  Unabridged: [
    { minXp: 0, title: 'Initiate' },
    { minXp: 300, title: 'Classicist' },
    { minXp: 750, title: 'Liberal Arts Fellow' },
    { minXp: 1500, title: 'Grand Laureate' },
  ],
};

export const BASE_CHAPTER_XP: Record<LevelTrack, number> = {
  A1: 30,
  A2: 50,
  B1: 75,
  B2: 100,
  Unabridged: 150,
};

export function getTrackForBook(cefr: string, isUnabridged?: boolean): LevelTrack {
  if (isUnabridged) return 'Unabridged';
  if (cefr.startsWith('A1')) return 'A1';
  if (cefr.startsWith('A2')) return 'A2';
  if (cefr.startsWith('B1')) return 'B1';
  return 'B2';
}

export function getRankForTrack(track: LevelTrack, xp: number): string {
  const ladder = RANK_LADDERS[track];
  let current = ladder[0].title;
  for (const tier of ladder) {
    if (xp >= tier.minXp) current = tier.title;
  }
  return current;
}

export function calculateQuizXp(track: LevelTrack, score: number, maxScore: number): number {
  if (maxScore <= 0) return 0;
  const ratio = score / maxScore;
  if (ratio < 0.6) return 0; // Must pass >= 60% to master chapter
  const base = BASE_CHAPTER_XP[track];
  const perfectBonus = ratio === 1 ? Math.round(base * 0.25) : 0;
  return Math.round(base * ratio) + perfectBonus;
}
