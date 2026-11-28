import React, { useMemo, useState } from 'react';
import { CheckCircle2, HelpCircle, Sparkles, XCircle } from 'lucide-react';
import { DictEntry, LevelTrack } from '../types';
import { generateChapterQuiz } from '../utils/quizGenerator';
import { useAuth } from '../store/authStore';

interface ChapterQuizProps {
  bookId: string;
  chapterId: string;
  totalChaptersInBook: number;
  track: LevelTrack;
  paragraphsRaw: string[];
  uniqueLemmas: string[];
  localDict: Record<string, DictEntry>;
  cardClass: string;
  mutedClass: string;
}

export const ChapterQuiz: React.FC<ChapterQuizProps> = ({
  bookId,
  chapterId,
  totalChaptersInBook,
  track,
  paragraphsRaw,
  uniqueLemmas,
  localDict,
  cardClass,
  mutedClass,
}) => {
  const { member, recordChapterMastery } = useAuth();
  const [open, setOpen] = useState(false);
  const [answers, setAnswers] = useState<Record<string, number>>({});
  const [result, setResult] = useState<{
    score: number;
    maxScore: number;
    xpEarned: number;
    passed: boolean;
    synced: boolean;
  } | null>(null);
  const [submitting, setSubmitting] = useState(false);

  const questions = useMemo(
    () => generateChapterQuiz(paragraphsRaw, uniqueLemmas, localDict),
    [bookId, chapterId, paragraphsRaw.length]
  );

  const chKey = `${bookId}::${chapterId}`;
  const alreadyMastered = member?.completedChapters.includes(chKey);

  if (questions.length === 0) return null;

  const handleSubmit = async () => {
    let score = 0;
    for (const q of questions) {
      if (answers[q.id] === q.correctIndex) score += 1;
    }
    setSubmitting(true);
    const res = await recordChapterMastery({
      bookId,
      chapterId,
      totalChaptersInBook,
      track,
      score,
      maxScore: questions.length,
    });
    setSubmitting(false);
    setResult({
      score,
      maxScore: questions.length,
      xpEarned: res.xpEarned,
      passed: res.passed,
      synced: res.synced,
    });
  };

  return (
    <section className={`mt-10 rounded-2xl border p-5 sm:p-6 ${cardClass}`}>
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <div className="flex items-center gap-2">
            <Sparkles className="h-4 w-4 text-amber-500" />
            <h3 className="font-bold text-base">
              Chapter Mastery Mini-Quiz ({questions.length} Questions • {track} Track)
            </h3>
            {alreadyMastered && (
              <span className="inline-flex items-center gap-1 rounded-full bg-emerald-100 px-2.5 py-0.5 text-xs font-bold text-emerald-800">
                <CheckCircle2 className="h-3.5 w-3.5" /> Mastered
              </span>
            )}
          </div>
          <p className={`mt-1 text-xs ${mutedClass}`}>
            Score at least 60% to mark this chapter as mastered and earn {track} XP.
          </p>
        </div>

        <button
          onClick={() => {
            setOpen((v) => !v);
            setResult(null);
          }}
          className="rounded-xl bg-slate-900 px-4 py-2 text-xs font-semibold text-white hover:bg-slate-800 cursor-pointer"
        >
          {open ? 'Hide Mini-Quiz' : alreadyMastered ? 'Retake Mini-Quiz' : 'Start Mini-Quiz'}
        </button>
      </div>

      {open && (
        <div className="mt-6 space-y-6 pt-5 border-t border-slate-300/40">
          {questions.map((q, idx) => (
            <div key={q.id} className="space-y-2.5">
              <div className="flex items-start gap-2 text-sm font-semibold">
                <HelpCircle className="h-4 w-4 shrink-0 mt-0.5 text-amber-600" />
                <span>
                  {idx + 1}. {q.prompt}
                </span>
              </div>
              {q.context && (
                <p className={`ml-6 rounded-lg bg-slate-500/10 p-3 text-xs italic font-serif-reader leading-relaxed ${mutedClass}`}>
                  &ldquo;{q.context}&rdquo;
                </p>
              )}
              <div className="ml-6 grid gap-2 sm:grid-cols-2">
                {q.options.map((opt, optIdx) => {
                  const selected = answers[q.id] === optIdx;
                  const showCorrect = result && optIdx === q.correctIndex;
                  const showWrong = result && selected && optIdx !== q.correctIndex;
                  return (
                    <button
                      key={optIdx}
                      type="button"
                      disabled={Boolean(result)}
                      onClick={() => setAnswers((p) => ({ ...p, [q.id]: optIdx }))}
                      className={`rounded-xl border px-3 py-2 text-left text-xs transition-colors cursor-pointer ${
                        showCorrect
                          ? 'border-emerald-500 bg-emerald-500/15 font-semibold'
                          : showWrong
                          ? 'border-rose-500 bg-rose-500/15'
                          : selected
                          ? 'border-slate-900 bg-slate-900 text-white'
                          : 'border-slate-300/60 hover:bg-slate-500/10'
                      }`}
                    >
                      {opt}
                    </button>
                  );
                })}
              </div>
            </div>
          ))}

          {!result ? (
            <div className="pt-2 flex items-center justify-between gap-3">
              <span className={`text-xs ${mutedClass}`}>
                Answered {Object.keys(answers).length} / {questions.length}
              </span>
              <button
                onClick={handleSubmit}
                disabled={submitting || Object.keys(answers).length < questions.length}
                className="rounded-xl bg-emerald-600 px-5 py-2.5 text-xs font-bold text-white hover:bg-emerald-700 disabled:opacity-50 cursor-pointer"
              >
                {submitting ? 'Submitting...' : 'Submit Answers'}
              </button>
            </div>
          ) : (
            <div
              className={`rounded-xl border p-4 text-sm ${
                result.passed
                  ? 'border-emerald-300 bg-emerald-500/10'
                  : 'border-rose-300 bg-rose-500/10'
              }`}
            >
              <div className="flex items-center gap-2 font-bold">
                {result.passed ? (
                  <CheckCircle2 className="h-5 w-5 text-emerald-600" />
                ) : (
                  <XCircle className="h-5 w-5 text-rose-600" />
                )}
                <span>
                  Score: {result.score} / {result.maxScore} —{' '}
                  {result.passed
                    ? result.xpEarned > 0
                      ? `Chapter Mastered! +${result.xpEarned} ${track} XP earned`
                      : 'Chapter Passed!'
                    : 'Keep practicing — score at least 60% to master this chapter.'}
                </span>
              </div>
              {!member && (
                <p className={`mt-1 text-xs ${mutedClass}`}>
                  Sign in as a member to save your XP, rank, and completed chapters to Google Sheets.
                </p>
              )}
              {member && result.passed && (
                <p className={`mt-1 text-xs ${mutedClass}`}>
                  {result.synced
                    ? 'Progress synced to Google Sheets.'
                    : 'Saved locally (configure Google Apps Script URL in Sign In/Profile to sync to Google Sheets).'}
                </p>
              )}
            </div>
          )}
        </div>
      )}
    </section>
  );
};
