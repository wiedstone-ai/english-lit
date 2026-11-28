import React, { useState } from 'react';
import { CheckCircle2, Lock, Save, ShieldCheck, Wifi } from 'lucide-react';
import { useAuth } from '../store/authStore';

const ADMIN_PASSWORD_SHA256 =
  'da35c72234c888d616e2a383ae737551ff5c8a150d985cc742a930418261d36b';

async function sha256Hex(text: string): Promise<string> {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text));
  return Array.from(new Uint8Array(buf))
    .map((b) => b.toString(16).padStart(2, '0'))
    .join('');
}

export const AdminPage: React.FC = () => {
  const { gasUrl, updateGasUrl } = useAuth();
  const [unlocked, setUnlocked] = useState(false);
  const [passwordInput, setPasswordInput] = useState('');
  const [authError, setAuthError] = useState('');
  const [urlInput, setUrlInput] = useState(gasUrl);
  const [statusMsg, setStatusMsg] = useState('');
  const [testing, setTesting] = useState(false);

  const handleUnlock = async (e: React.FormEvent) => {
    e.preventDefault();
    setAuthError('');
    const hash = await sha256Hex(passwordInput);
    if (hash === ADMIN_PASSWORD_SHA256) {
      setUnlocked(true);
      setPasswordInput('');
    } else {
      setAuthError('Incorrect admin password.');
    }
  };

  const handleSave = (e: React.FormEvent) => {
    e.preventDefault();
    updateGasUrl(urlInput);
    setStatusMsg('GAS Web App URL saved in this browser.');
    setTimeout(() => setStatusMsg(''), 3500);
  };

  const handleTest = async () => {
    const target = urlInput.trim();
    if (!target) return;
    setTesting(true);
    setStatusMsg('');
    try {
      const res = await fetch(`${target}?action=ping`);
      const data = await res.json();
      setStatusMsg(
        data?.ok ? 'Connection OK: GAS Web App is active!' : 'GAS responded, but status was not ok.'
      );
    } catch {
      setStatusMsg('Connection failed. Verify the Web App URL and deployment permissions.');
    } finally {
      setTesting(false);
    }
  };

  return (
    <main className="mx-auto max-w-lg px-4 py-12">
      {!unlocked ? (
        <div className="rounded-2xl border border-slate-200 bg-white p-6 sm:p-8 shadow-sm">
          <div className="flex items-center gap-2.5 mb-4">
            <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-slate-900 text-white">
              <Lock className="h-5 w-5" />
            </div>
            <div>
              <h1 className="text-lg font-bold text-slate-900">Admin Access</h1>
              <p className="text-xs text-slate-500">Enter admin password to manage backend settings.</p>
            </div>
          </div>

          {authError && (
            <div className="mb-4 rounded-xl border border-rose-200 bg-rose-50 px-3.5 py-2 text-xs font-medium text-rose-800">
              {authError}
            </div>
          )}

          <form onSubmit={handleUnlock} className="space-y-4">
            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">
                Admin Password
              </label>
              <input
                type="password"
                value={passwordInput}
                onChange={(e) => setPasswordInput(e.target.value)}
                required
                autoFocus
                className="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-slate-500"
              />
            </div>
            <button
              type="submit"
              className="w-full rounded-xl bg-slate-900 py-2.5 text-sm font-semibold text-white hover:bg-slate-800 cursor-pointer"
            >
              Unlock Admin Panel
            </button>
          </form>
        </div>
      ) : (
        <div className="rounded-2xl border border-slate-200 bg-white p-6 sm:p-8 shadow-sm space-y-5">
          <div className="flex items-center justify-between border-b border-slate-100 pb-4">
            <div className="flex items-center gap-2.5">
              <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-emerald-600 text-white">
                <ShieldCheck className="h-5 w-5" />
              </div>
              <div>
                <h1 className="text-lg font-bold text-slate-900">Admin Configuration</h1>
                <p className="text-xs text-slate-500">Google Apps Script Web App Endpoint</p>
              </div>
            </div>
          </div>

          {statusMsg && (
            <div className="flex items-center gap-2 rounded-xl border border-emerald-200 bg-emerald-50 px-3.5 py-2.5 text-xs font-medium text-emerald-800">
              <CheckCircle2 className="h-4 w-4 shrink-0" />
              <span>{statusMsg}</span>
            </div>
          )}

          <form onSubmit={handleSave} className="space-y-4">
            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">
                GAS Web App URL
              </label>
              <input
                type="url"
                value={urlInput}
                onChange={(e) => setUrlInput(e.target.value)}
                placeholder="https://script.google.com/macros/s/.../exec"
                className="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-slate-500"
                required
              />
              <p className="mt-1.5 text-xs text-slate-500 leading-relaxed">
                Stored in this browser&apos;s local storage so you can update and test your GAS URL
                whenever it changes. For global default across all visitors, set{' '}
                <code>DEFAULT_GAS_URL</code> in <code>src/config/gas.ts</code>.
              </p>
            </div>

            <div className="flex flex-wrap gap-2">
              <button
                type="submit"
                className="inline-flex flex-1 items-center justify-center gap-1.5 rounded-xl bg-slate-900 px-4 py-2.5 text-sm font-semibold text-white hover:bg-slate-800 cursor-pointer"
              >
                <Save className="h-4 w-4" />
                Save URL
              </button>
              <button
                type="button"
                onClick={handleTest}
                disabled={testing || !urlInput.trim()}
                className="inline-flex items-center justify-center gap-1.5 rounded-xl border border-slate-200 px-4 py-2.5 text-sm font-semibold text-slate-700 hover:bg-slate-50 disabled:opacity-50 cursor-pointer"
              >
                <Wifi className="h-4 w-4" />
                {testing ? 'Testing...' : 'Test Connection'}
              </button>
            </div>
          </form>
        </div>
      )}
    </main>
  );
};
