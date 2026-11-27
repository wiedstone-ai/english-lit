import React from 'react';
import { HashRouter, Route, Routes } from 'react-router-dom';
import { VocabProvider } from './store/vocabStore';
import { Navbar } from './components/Navbar';
import { LibraryPage } from './pages/LibraryPage';
import { ReaderPage } from './pages/ReaderPage';
import { VocabBankPage } from './pages/VocabBankPage';
import { ReviewPage } from './pages/ReviewPage';

export const App: React.FC = () => {
  return (
    <VocabProvider>
      <HashRouter>
        <div className="min-h-screen bg-slate-50 text-slate-900">
          <Navbar />
          <Routes>
            <Route path="/" element={<LibraryPage />} />
            <Route path="/read/:bookId" element={<ReaderPage />} />
            <Route path="/vocab" element={<VocabBankPage />} />
            <Route path="/review" element={<ReviewPage />} />
          </Routes>
        </div>
      </HashRouter>
    </VocabProvider>
  );
};

export default App;
