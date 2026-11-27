import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { BookOpen, Layers, Library } from 'lucide-react';
import { useVocab } from '../store/vocabStore';

export const Navbar: React.FC = () => {
  const location = useLocation();
  const { words } = useVocab();

  const now = Date.now();
  const dueCount = Object.values(words).filter(
    (w) => w.status === 'learning' && w.nextReviewAt <= now
  ).length;
  const savedCount = Object.keys(words).length;

  const navItems = [
    { to: '/', label: 'Katalog', icon: Library },
    { to: '/vocab', label: `Kosakata (${savedCount})`, icon: BookOpen },
    {
      to: '/review',
      label: 'Flashcard',
      icon: Layers,
      badge: dueCount > 0 ? dueCount : undefined,
    },
  ];

  return (
    <header className="sticky top-0 z-30 border-b border-slate-200 bg-white/90 backdrop-blur">
      <div className="mx-auto flex max-w-5xl items-center justify-between px-4 py-3">
        <Link to="/" className="flex items-center gap-2.5 text-slate-900">
          <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-slate-900 text-white font-serif-reader font-bold text-lg">
            L
          </div>
          <div>
            <span className="font-bold tracking-tight text-lg">Litera Vocab</span>
            <span className="hidden sm:inline-block ml-2 rounded-full bg-slate-100 px-2 py-0.5 text-xs font-medium text-slate-600">
              Graded Classics
            </span>
          </div>
        </Link>

        <nav className="flex items-center gap-1 sm:gap-2">
          {navItems.map(({ to, label, icon: Icon, badge }) => {
            const active =
              to === '/' ? location.pathname === '/' : location.pathname.startsWith(to);
            return (
              <Link
                key={to}
                to={to}
                className={`relative flex items-center gap-1.5 rounded-lg px-3 py-1.5 text-sm font-medium transition-colors ${
                  active
                    ? 'bg-slate-900 text-white'
                    : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900'
                }`}
              >
                <Icon className="h-4 w-4" />
                <span>{label}</span>
                {badge !== undefined && (
                  <span className="ml-1 rounded-full bg-amber-500 px-1.5 py-0.2 text-[11px] font-bold text-white">
                    {badge}
                  </span>
                )}
              </Link>
            );
          })}
        </nav>
      </div>
    </header>
  );
};
