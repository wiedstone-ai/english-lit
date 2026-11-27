import React, { useRef, useState } from 'react';
import { Download, Search, Trash2, Upload, Volume2 } from 'lucide-react';
import { useVocab } from '../store/vocabStore';
import { WordStatus } from '../types';
import { speakText } from '../utils/tts';

export const VocabBankPage: React.FC = () => {
  const { words, setWordStatus, removeWord, exportData, importData } = useVocab();
  const [filter, setFilter] = useState<'all' | WordStatus>('all');
  const [query, setQuery] = useState('');
  const [importMsg, setImportMsg] = useState('');
  const fileInputRef = useRef<HTMLInputElement>(null);

  const wordList = Object.values(words)
    .filter((w) => (filter === 'all' ? true : w.status === filter))
    .filter(
      (w) =>
        w.lemma.includes(query.toLowerCase()) ||
        (w.meaningId || '').toLowerCase().includes(query.toLowerCase()) ||
        (w.meaningEn || '').toLowerCase().includes(query.toLowerCase())
    )
    .sort((a, b) => b.updatedAt - a.updatedAt);

  const handleExport = () => {
    const blob = new Blob([exportData()], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `litera-vocab-backup-${new Date().toISOString().slice(0, 10)}.json`;
    a.click();
    URL.revokeObjectURL(url);
  };

  const handleImportFile = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      const ok = importData(String(reader.result || ''));
      setImportMsg(ok ? 'Data berhasil dipulihkan!' : 'Format file tidak valid.');
      setTimeout(() => setImportMsg(''), 3000);
    };
    reader.readAsText(file);
  };

  return (
    <main className="mx-auto max-w-4xl px-4 py-8">
      <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between mb-6">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">Bank Kosakata</h1>
          <p className="text-sm text-slate-500">
            Semua kata yang Anda tandai tersimpan lokal di browser ini.
          </p>
        </div>

        <div className="flex items-center gap-2">
          <button
            onClick={handleExport}
            className="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-3 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50 cursor-pointer"
          >
            <Download className="h-3.5 w-3.5" />
            Export JSON
          </button>
          <button
            onClick={() => fileInputRef.current?.click()}
            className="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-3 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50 cursor-pointer"
          >
            <Upload className="h-3.5 w-3.5" />
            Import JSON
          </button>
          <input
            ref={fileInputRef}
            type="file"
            accept="application/json"
            onChange={handleImportFile}
            className="hidden"
          />
        </div>
      </div>

      {importMsg && (
        <div className="mb-4 rounded-lg bg-emerald-50 border border-emerald-200 px-4 py-2 text-sm text-emerald-800">
          {importMsg}
        </div>
      )}

      {/* Search & Filter */}
      <div className="mb-6 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
        <div className="relative flex-1 max-w-sm">
          <Search className="absolute left-3 top-2.5 h-4 w-4 text-slate-400" />
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Cari kata atau arti..."
            className="w-full rounded-xl border border-slate-200 bg-white pl-9 pr-3 py-2 text-sm outline-none focus:border-slate-400"
          />
        </div>

        <div className="flex items-center gap-1.5">
          {(['all', 'learning', 'known'] as const).map((f) => (
            <button
              key={f}
              onClick={() => setFilter(f)}
              className={`rounded-full px-3.5 py-1 text-xs font-semibold capitalize cursor-pointer ${
                filter === f
                  ? 'bg-slate-900 text-white'
                  : 'bg-white text-slate-600 border border-slate-200 hover:bg-slate-50'
              }`}
            >
              {f === 'all' ? 'Semua' : f === 'learning' ? 'Dipelajari' : 'Dikuasai'}
            </button>
          ))}
        </div>
      </div>

      {wordList.length === 0 ? (
        <div className="rounded-2xl border border-dashed border-slate-300 bg-white p-10 text-center text-slate-500">
          Belum ada kata yang disimpan. Klik kata saat membaca buku untuk menambahkannya ke sini.
        </div>
      ) : (
        <div className="space-y-3">
          {wordList.map((w) => (
            <div
              key={w.lemma}
              className="rounded-xl border border-slate-200 bg-white p-4 flex flex-col gap-2 sm:flex-row sm:items-center sm:justify-between"
            >
              <div className="space-y-1">
                <div className="flex items-center gap-2">
                  <span className="font-bold text-slate-900 text-base">{w.lemma}</span>
                  {w.pos && (
                    <span className="rounded bg-slate-100 px-1.5 py-0.5 text-[11px] text-slate-600">
                      {w.pos}
                    </span>
                  )}
                  <button
                    onClick={() => speakText(w.lemma)}
                    className="p-1 text-slate-400 hover:text-slate-700 cursor-pointer"
                    title="Dengarkan"
                  >
                    <Volume2 className="h-4 w-4" />
                  </button>
                  <span
                    className={`rounded-full px-2 py-0.5 text-[11px] font-semibold ${
                      w.status === 'known'
                        ? 'bg-emerald-100 text-emerald-700'
                        : 'bg-amber-100 text-amber-700'
                    }`}
                  >
                    {w.status === 'known' ? 'Dikuasai' : 'Dipelajari'}
                  </span>
                </div>
                {(w.meaningId || w.meaningEn) && (
                  <p className="text-sm text-slate-700">
                    {w.meaningId ? <strong>{w.meaningId}</strong> : w.meaningEn}
                    {w.meaningId && w.meaningEn ? ` — ${w.meaningEn}` : ''}
                  </p>
                )}
                {w.contextSentence && (
                  <p className="text-xs italic text-slate-500 font-serif-reader">
                    &ldquo;{w.contextSentence}&rdquo;
                  </p>
                )}
              </div>

              <div className="flex items-center gap-2 shrink-0">
                <button
                  onClick={() =>
                    setWordStatus(w.lemma, w.status === 'known' ? 'learning' : 'known')
                  }
                  className="rounded-lg border border-slate-200 px-2.5 py-1.5 text-xs font-medium text-slate-700 hover:bg-slate-50 cursor-pointer"
                >
                  {w.status === 'known' ? 'Pindah ke Pelajari' : 'Tandai Dikuasai'}
                </button>
                <button
                  onClick={() => removeWord(w.lemma)}
                  className="rounded-lg p-1.5 text-slate-400 hover:bg-rose-50 hover:text-rose-600 cursor-pointer"
                  title="Hapus"
                >
                  <Trash2 className="h-4 w-4" />
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
    </main>
  );
};
