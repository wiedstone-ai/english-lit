import React from 'react';
import { BookOpen, Layers, Library } from 'lucide-react';
import { useVocab } from '../store/vocabStore';
import type { PageKind } from '../App';

export const Navbar: React.FC<{ currentPage: PageKind }> = ({ currentPage }) => {
  const { words } = useVocab();
  const base = import.meta.env.BASE_URL;

  const now = Date.now();
  const dueCount = Object.values(words).filter(
    (w) => w.status === 'learning' && w.nextReviewAt <= now
  ).length;
  const savedCount = Object.keys(words).length;

  const levelLinks: Array<{ page: PageKind; href: string; label: string; isUnabridged?: boolean }> = [
    { page: 'home', href: `${base}index.html`, label: 'Beranda' },
    { page: 'level-a2', href: `${base}level-a2.html`, label: 'A2' },
    { page: 'level-b1', href: `${base}level-b1.html`, label: 'B1' },
    { page: 'level-b2', href: `${base}level-b2.html`, label: 'B2' },
    { page: 'unabridged-fiction', href: `${base}unabridged-fiction.html`, label: 'Fiction', isUnabridged: true },
    { page: 'unabridged-nonfiction', href: `${base}unabridged-nonfiction.html`, label: 'Non-Fiction', isUnabridged: true },
  ];

  return (
    <header className="sticky top-0 z-30 border-b border-slate-200 bg-white/90 backdrop-blur">
      <div className="mx-auto flex max-w-5xl flex-wrap items-center justify-between gap-2 px-4 py-3">
        <a href={`${base}index.html`} className="flex items-center gap-2.5 text-slate-900">
          <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-slate-900 text-white font-serif-reader font-bold text-lg">
            E
          </div>
          <div>
            <span className="font-bold tracking-tight text-lg">English Literature</span>
            <span className="hidden md:inline-block ml-2 rounded-full bg-slate-100 px-2 py-0.5 text-xs font-medium text-slate-600">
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
                className={`rounded-lg px-2.5 py-1.5 text-xs sm:text-sm font-medium transition-colors ${
                  active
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
            className={`flex items-center gap-1 rounded-lg px-2.5 py-1.5 text-xs sm:text-sm font-medium transition-colors ${
              currentPage === 'vocab'
                ? 'bg-slate-900 text-white'
                : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900'
            }`}
          >
            <BookOpen className="h-3.5 w-3.5" />
            <span>Kosakata ({savedCount})</span>
          </a>

          <a
            href={`${base}review.html`}
            className={`flex items-center gap-1 rounded-lg px-2.5 py-1.5 text-xs sm:text-sm font-medium transition-colors ${
              currentPage === 'review'
                ? 'bg-slate-900 text-white'
                : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900'
            }`}
          >
            <Layers className="h-3.5 w-3.5" />
            <span>Flashcard</span>
            {dueCount > 0 && (
              <span className="ml-0.5 rounded-full bg-amber-500 px-1.5 text-[11px] font-bold text-white">
                {dueCount}
              </span>
            )}
          </a>
        </nav>
      </div>
    </header>
  );
};
