import React from 'react';
import { VocabProvider } from './store/vocabStore';
import { AuthProvider } from './store/authStore';
import { Navbar } from './components/Navbar';
import { LibraryPage } from './pages/LibraryPage';
import { BookDetailPage } from './pages/BookDetailPage';
import { ReaderPage } from './pages/ReaderPage';
import { VocabBankPage } from './pages/VocabBankPage';
import { ReviewPage } from './pages/ReviewPage';
import { AdminPage } from './pages/AdminPage';

export type PageKind =
  | 'home'
  | 'level-a1'
  | 'level-a2'
  | 'level-b1'
  | 'level-b2'
  | 'unabridged'
  | 'unabridged-fiction'
  | 'unabridged-nonfiction'
  | 'book'
  | 'reader'
  | 'vocab'
  | 'review'
  | 'admin';

export const App: React.FC<{ page: PageKind }> = ({ page }) => {
  return (
    <VocabProvider>
      <AuthProvider>
        <div className="min-h-screen bg-slate-50 text-slate-900">
          <Navbar currentPage={page} />
          {page === 'home' && <LibraryPage mode="home" />}
          {page === 'level-a1' && <LibraryPage mode="level" level="A1" />}
          {page === 'level-a2' && <LibraryPage mode="level" level="A2" />}
          {page === 'level-b1' && <LibraryPage mode="level" level="B1" />}
          {page === 'level-b2' && <LibraryPage mode="level" level="B2" />}
          {page === 'unabridged' && <LibraryPage mode="unabridged" />}
          {page === 'unabridged-fiction' && <LibraryPage mode="unabridged-fiction" />}
          {page === 'unabridged-nonfiction' && <LibraryPage mode="unabridged-nonfiction" />}
          {page === 'book' && <BookDetailPage />}
          {page === 'reader' && <ReaderPage />}
          {page === 'vocab' && <VocabBankPage />}
          {page === 'review' && <ReviewPage />}
          {page === 'admin' && <AdminPage />}
        </div>
      </AuthProvider>
    </VocabProvider>
  );
};

export default App;
