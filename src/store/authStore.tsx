import React, { createContext, useContext, useEffect, useMemo, useState } from 'react';
import { LevelTrack, MemberProfile } from '../types';
import { getGasUrl, setGasUrl as saveGasUrl } from '../config/gas';
import { calculateQuizXp, getRankForTrack } from '../utils/gamification';
import { useVocab } from './vocabStore';

const MEMBER_STORAGE_KEY = 'english_lit_member_v1';

interface SignUpPayload {
  email: string;
  password: string;
  name: string;
  dob: string;
  city: string;
  country: string;
}

export interface LeaderboardEntry {
  name: string;
  country: string;
  totalXp: number;
  ranksByLevel: Record<LevelTrack, string>;
}

interface AuthContextValue {
  member: MemberProfile | null;
  gasUrl: string;
  updateGasUrl: (url: string) => void;
  signUp: (payload: SignUpPayload) => Promise<{ ok: boolean; error?: string }>;
  verifyEmail: (email: string, code: string) => Promise<{ ok: boolean; error?: string }>;
  signIn: (email: string, password: string) => Promise<{ ok: boolean; error?: string; needsVerification?: boolean }>;
  signOut: () => void;
  recordChapterMastery: (params: {
    bookId: string;
    chapterId: string;
    totalChaptersInBook: number;
    track: LevelTrack;
    score: number;
    maxScore: number;
  }) => Promise<{ xpEarned: number; passed: boolean; synced: boolean }>;
  fetchLeaderboard: () => Promise<LeaderboardEntry[]>;
  syncNow: () => Promise<boolean>;
}

const AuthContext = createContext<AuthContextValue | null>(null);

async function postGas(url: string, body: Record<string, unknown>) {
  const res = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'text/plain;charset=utf-8' },
    body: JSON.stringify(body),
  });
  return res.json();
}

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const { words } = useVocab();
  const [gasUrl, setGasUrlState] = useState<string>(() => getGasUrl());
  const [member, setMember] = useState<MemberProfile | null>(() => {
    try {
      const raw = localStorage.getItem(MEMBER_STORAGE_KEY);
      return raw ? (JSON.parse(raw) as MemberProfile) : null;
    } catch {
      return null;
    }
  });

  useEffect(() => {
    try {
      if (member) {
        localStorage.setItem(MEMBER_STORAGE_KEY, JSON.stringify(member));
      } else {
        localStorage.removeItem(MEMBER_STORAGE_KEY);
      }
    } catch {}
  }, [member]);

  const updateGasUrl = (url: string) => {
    saveGasUrl(url);
    setGasUrlState(url.trim());
  };

  const getVocabLists = () => {
    const all = Object.values(words);
    const difficultVocab = all.filter((w) => w.status === 'learning').map((w) => w.lemma);
    const masteredVocab = all.filter((w) => w.status === 'known').map((w) => w.lemma);
    return { difficultVocab, masteredVocab };
  };

  const syncProfileToSheet = async (
    targetMember: MemberProfile,
    quizLog?: {
      bookId: string;
      chapterId: string;
      track: LevelTrack;
      score: number;
      maxScore: number;
      xpEarned: number;
    }
  ): Promise<boolean> => {
    if (!gasUrl) return false;
    const { difficultVocab, masteredVocab } = getVocabLists();
    try {
      const res = await postGas(gasUrl, {
        action: 'syncProgress',
        email: targetMember.email,
        totalXp: targetMember.totalXp,
        xpByLevel: targetMember.xpByLevel,
        ranksByLevel: targetMember.ranksByLevel,
        completedBooks: targetMember.completedBooks,
        completedChapters: targetMember.completedChapters,
        difficultVocab,
        masteredVocab,
        quizLog,
      });
      return Boolean(res?.ok);
    } catch {
      return false;
    }
  };

  const signUp: AuthContextValue['signUp'] = async (payload) => {
    if (!gasUrl) {
      return { ok: false, error: 'Google Apps Script URL is not configured yet.' };
    }
    try {
      const res = await postGas(gasUrl, { action: 'signup', ...payload });
      return res.ok ? { ok: true } : { ok: false, error: res.error || 'Sign up failed.' };
    } catch {
      return { ok: false, error: 'Failed to reach Google Apps Script server.' };
    }
  };

  const verifyEmail: AuthContextValue['verifyEmail'] = async (email, code) => {
    if (!gasUrl) {
      return { ok: false, error: 'Google Apps Script URL is not configured yet.' };
    }
    try {
      const res = await postGas(gasUrl, { action: 'verifyEmail', email, code });
      if (res.ok && res.member) {
        setMember(res.member as MemberProfile);
        return { ok: true };
      }
      return { ok: false, error: res.error || 'Verification failed.' };
    } catch {
      return { ok: false, error: 'Failed to reach Google Apps Script server.' };
    }
  };

  const signIn: AuthContextValue['signIn'] = async (email, password) => {
    if (!gasUrl) {
      return { ok: false, error: 'Google Apps Script URL is not configured yet.' };
    }
    try {
      const res = await postGas(gasUrl, { action: 'signin', email, password });
      if (res.ok && res.member) {
        setMember(res.member as MemberProfile);
        return { ok: true };
      }
      return {
        ok: false,
        error: res.error || 'Sign in failed.',
        needsVerification: Boolean(res.needsVerification),
      };
    } catch {
      return { ok: false, error: 'Failed to reach Google Apps Script server.' };
    }
  };

  const signOut = () => setMember(null);

  const recordChapterMastery: AuthContextValue['recordChapterMastery'] = async ({
    bookId,
    chapterId,
    totalChaptersInBook,
    track,
    score,
    maxScore,
  }) => {
    const xpEarned = calculateQuizXp(track, score, maxScore);
    const passed = xpEarned > 0;
    const chKey = `${bookId}::${chapterId}`;

    if (!member) {
      return { xpEarned, passed, synced: false };
    }

    const alreadyDone = member.completedChapters.includes(chKey);
    const effectiveXp = passed && !alreadyDone ? xpEarned : 0;

    const nextXpByLevel = {
      ...member.xpByLevel,
      [track]: (member.xpByLevel[track] || 0) + effectiveXp,
    };
    const nextRanksByLevel = {
      ...member.ranksByLevel,
      [track]: getRankForTrack(track, nextXpByLevel[track]),
    };

    const nextChapters =
      passed && !alreadyDone
        ? [...member.completedChapters, chKey]
        : member.completedChapters;

    const completedInThisBook = nextChapters.filter((k) => k.startsWith(`${bookId}::`)).length;
    const nextBooks =
      passed &&
      totalChaptersInBook > 0 &&
      completedInThisBook >= totalChaptersInBook &&
      !member.completedBooks.includes(bookId)
        ? [...member.completedBooks, bookId]
        : member.completedBooks;

    const { difficultVocab, masteredVocab } = getVocabLists();

    const updated: MemberProfile = {
      ...member,
      totalXp: member.totalXp + effectiveXp,
      xpByLevel: nextXpByLevel,
      ranksByLevel: nextRanksByLevel,
      completedChapters: nextChapters,
      completedBooks: nextBooks,
      difficultVocab,
      masteredVocab,
    };

    setMember(updated);
    const synced = await syncProfileToSheet(updated, {
      bookId,
      chapterId,
      track,
      score,
      maxScore,
      xpEarned: effectiveXp,
    });

    return { xpEarned: effectiveXp, passed, synced };
  };

  const syncNow = async (): Promise<boolean> => {
    if (!member) return false;
    return syncProfileToSheet(member);
  };

  const fetchLeaderboard = async (): Promise<LeaderboardEntry[]> => {
    if (!gasUrl) return [];
    try {
      const res = await fetch(`${gasUrl}?action=leaderboard`);
      const data = await res.json();
      return data?.ok && Array.isArray(data.leaderboard) ? data.leaderboard : [];
    } catch {
      return [];
    }
  };

  const value = useMemo<AuthContextValue>(
    () => ({
      member,
      gasUrl,
      updateGasUrl,
      signUp,
      verifyEmail,
      signIn,
      signOut,
      recordChapterMastery,
      fetchLeaderboard,
      syncNow,
    }),
    [member, gasUrl, words]
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

export function useAuth(): AuthContextValue {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error('useAuth must be used inside AuthProvider');
  return ctx;
}
