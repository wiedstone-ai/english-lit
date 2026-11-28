import React, { useState } from 'react';
import { BookOpen, Layers, Library, Trophy, User } from 'lucide-react';
import { useVocab } from '../store/vocabStore';
import { useAuth } from '../store/authStore';
import type { PageKind } from '../App';
import { AuthModal, AuthModalMode } from './AuthModal';

export const Navbar: React.FC<{ currentPage: PageKind }> = ({ currentPage }) => {
  const { words } = useVocab();
  const { member } = useAuth();
  const [authOpen, setAuthOpen] = useState(false);
  const [authMode, setAuthMode] = useState<AuthModalMode>('signin');
  const base = import.meta.env.BASE_URL;

  const now = Date.now();
  const dueCount = Object.values(words).filter(
    (w) => w.status === 'learning' && w.nextReviewAt <= now
  ).length;
  const savedCount = Object.keys(words).length;

  const levelLinks: Array<{ page: PageKind; href: string; label: string; isUnabridged?: boolean }> = [
    { page: 'home', href: `${base}index.html`, label: 'Home' },
    { page: 'level-a1', href: `${base}level-a1.html`, label: 'A1' },
    { page: 'level-a2', href: `${base}level-a2.html`, label: 'A2' },
    { page: 'level-b1', href: `${base}level-b1.html`, label: 'B1' },
    { page: 'level-b2', href: `${base}level-b2.html`, label: 'B2' },
    { page: 'unabridged-fiction', href: `${base}unabridged-fiction.html`, label: 'Fiction', isUnabridged: true },
    { page: 'unabridged-nonfiction', href: `${base}unabridged-nonfiction.html`, label: 'Non-Fiction', isUnabridged: true },
  ];

  const openModal = (mode: AuthModalMode) => {
    setAuthMode(mode);
    setAuthOpen(true);
  };

  return (
    <>
      <header className="sticky top-0 z-30 border-b border-slate-200 bg-white/90 backdrop-blur">
        <div className="mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-2 px-4 py-3">
          <a href={`${base}index.html`} className="flex items-center gap-2.5 text-slate-900">
            <div className="flex h-9 min-w-[2.5rem] px-1.5 items-center justify-center rounded-lg bg-slate-900 text-amber-300 font-classic-brand font-bold text-base shadow-sm">
              EL
            </div>
            <div>
              <span className="font-classic-brand font-bold text-lg sm:text-xl text-slate-900">
                English Literature
              </span>
              <span className="hidden lg:inline-block ml-2 rounded-full bg-slate-100 px-2 py-0.5 text-xs font-medium text-slate-600">
                Graded Classics
              </span>
            </div>
          </a>

          <nav className="flex flex-wrap items-center gap-1">
            {levelLinks.map(({ page, href, label, isUnabridged }) => {
              const active = currentPage === page;
              return (
                <a
                  key={page}
                  href={href}
                  className={`rounded-lg px-2.5 py-1.5 text-xs sm:text-sm font-medium transition-colors ${active
                    ? isUnabridged
                      ? 'bg-rose-700 text-white'
                      : 'bg-slate-900 text-white'
                    : isUnabridged
                      ? 'text-rose-700 hover:bg-rose-50'
                      : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900'
                    }`}
                >
                  {page === 'home' && <Library className="inline h-3.5 w-3.5 mr-1 -mt-0.5" />}
                  {label}
                </a>
              );
            })}

            <span className="mx-1 h-4 w-px bg-slate-200 hidden sm:inline-block" />

            <a
              href={`${base}vocab.html`}
              className={`flex items-center gap-1 rounded-lg px-2.5 py-1.5 text-xs sm:text-sm font-medium transition-colors ${currentPage === 'vocab'
                ? 'bg-slate-900 text-white'
                : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900'
                }`}
            >
              <BookOpen className="h-3.5 w-3.5" />
              <span>Vocabulary ({savedCount})</span>
            </a>

            <a
              href={`${base}review.html`}
              className={`flex items-center gap-1 rounded-lg px-2.5 py-1.5 text-xs sm:text-sm font-medium transition-colors ${currentPage === 'review'
                ? 'bg-slate-900 text-white'
                : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900'
                }`}
            >
              <Layers className="h-3.5 w-3.5" />
              <span>Flashcards</span>
              {dueCount > 0 && (
                <span className="ml-0.5 rounded-full bg-amber-500 px-1.5 text-[11px] font-bold text-white">
                  {dueCount}
                </span>
              )}
            </a>

            <span className="mx-1 h-4 w-px bg-slate-200 hidden sm:inline-block" />

            {member ? (
              <button
                onClick={() => openModal('profile')}
                className="inline-flex items-center gap-1.5 rounded-lg bg-amber-50 border border-amber-200 px-2.5 py-1.5 text-xs font-bold text-amber-900 hover:bg-amber-100 cursor-pointer"
              >
                <Trophy className="h-3.5 w-3.5 text-amber-600" />
                <span className="max-w-[90px] truncate">{member.name}</span>
                <span className="rounded bg-amber-600 px-1.5 py-0.2 text-[10px] text-white">
                  {member.totalXp} XP
                </span>
              </button>
            ) : (
              <div className="flex items-center gap-1">
                <button
                  onClick={() => openModal('signin')}
                  className="inline-flex items-center gap-1 rounded-lg border border-slate-200 px-2.5 py-1.5 text-xs font-semibold text-slate-700 hover:bg-slate-50 cursor-pointer"
                >
                  <User className="h-3.5 w-3.5" />
                  Sign In
                </button>
                <button
                  onClick={() => openModal('signup')}
                  className="rounded-lg bg-slate-900 px-2.5 py-1.5 text-xs font-semibold text-white hover:bg-slate-800 cursor-pointer"
                >
                  Sign Up
                </button>
              </div>
            )}
          </nav>
        </div>
      </header>

      <AuthModal open={authOpen} initialMode={authMode} onClose={() => setAuthOpen(false)} />
    </>
  );
};
