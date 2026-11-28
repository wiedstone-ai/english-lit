import React, { useEffect, useState } from 'react';
import { Award, CheckCircle2, LogOut, RefreshCw, Settings, Trophy, X } from 'lucide-react';
import { LeaderboardEntry, useAuth } from '../store/authStore';
import { LevelTrack } from '../types';

export type AuthModalMode = 'signin' | 'signup' | 'verify' | 'profile' | 'settings';

interface AuthModalProps {
  open: boolean;
  initialMode: AuthModalMode;
  onClose: () => void;
}

export const AuthModal: React.FC<AuthModalProps> = ({ open, initialMode, onClose }) => {
  const {
    member,
    gasUrl,
    updateGasUrl,
    signUp,
    verifyEmail,
    signIn,
    signOut,
    fetchLeaderboard,
    syncNow,
  } = useAuth();

  const [mode, setMode] = useState<AuthModalMode>(initialMode);
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [name, setName] = useState('');
  const [dob, setDob] = useState('');
  const [city, setCity] = useState('');
  const [country, setCountry] = useState('');
  const [code, setCode] = useState('');
  const [gasInput, setGasInput] = useState(gasUrl);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [info, setInfo] = useState('');
  const [leaders, setLeaders] = useState<LeaderboardEntry[]>([]);

  useEffect(() => {
    setMode(initialMode);
    setError('');
    setInfo('');
  }, [initialMode, open]);

  useEffect(() => {
    if (open && mode === 'profile') {
      fetchLeaderboard().then(setLeaders);
    }
  }, [open, mode]);

  if (!open) return null;

  const handleSignUp = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setLoading(true);
    const res = await signUp({ email, password, name, dob, city, country });
    setLoading(false);
    if (res.ok) {
      setInfo('A 6-digit verification code has been sent to your email.');
      setMode('verify');
    } else {
      setError(res.error || 'Sign up failed.');
    }
  };

  const handleVerify = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setLoading(true);
    const res = await verifyEmail(email, code);
    setLoading(false);
    if (res.ok) {
      setInfo('Email verified! Welcome.');
      setMode('profile');
    } else {
      setError(res.error || 'Invalid verification code.');
    }
  };

  const handleSignIn = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setLoading(true);
    const res = await signIn(email, password);
    setLoading(false);
    if (res.ok) {
      setMode('profile');
    } else if (res.needsVerification) {
      setError('Your email is not verified yet. Please enter your verification code.');
      setMode('verify');
    } else {
      setError(res.error || 'Sign in failed.');
    }
  };

  const handleSaveGas = (e: React.FormEvent) => {
    e.preventDefault();
    updateGasUrl(gasInput);
    setInfo('Google Apps Script URL saved.');
    setTimeout(() => setInfo(''), 2500);
  };

  const tracks: LevelTrack[] = ['A2', 'B1', 'B2', 'Unabridged'];

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/50 p-4 backdrop-blur-xs">
      <div className="relative w-full max-w-lg max-h-[90vh] overflow-y-auto rounded-2xl border border-slate-200 bg-white p-6 shadow-2xl">
        <div className="flex items-center justify-between mb-4 pb-3 border-b border-slate-100">
          <div className="flex items-center gap-2">
            <h2 className="text-lg font-bold text-slate-900">
              {mode === 'signup' && 'Create Member Account'}
              {mode === 'signin' && 'Member Sign In'}
              {mode === 'verify' && 'Verify Your Email'}
              {mode === 'profile' && 'Member Profile & Leaderboard'}
              {mode === 'settings' && 'Google Sheet Sync Settings'}
            </h2>
          </div>
          <div className="flex items-center gap-1">
            <button
              onClick={() => setMode(mode === 'settings' ? (member ? 'profile' : 'signin') : 'settings')}
              className="rounded-lg p-1.5 text-slate-400 hover:bg-slate-100 hover:text-slate-700 cursor-pointer"
              title="Configure Google Apps Script URL"
            >
              <Settings className="h-4 w-4" />
            </button>
            <button
              onClick={onClose}
              className="rounded-lg p-1.5 text-slate-400 hover:bg-slate-100 hover:text-slate-700 cursor-pointer"
            >
              <X className="h-5 w-5" />
            </button>
          </div>
        </div>

        {!gasUrl && mode !== 'settings' && (
          <div className="mb-4 rounded-xl border border-amber-200 bg-amber-50 p-3 text-xs text-amber-900">
            Google Apps Script Web App URL is not set yet. Click the{' '}
            <button
              type="button"
              onClick={() => setMode('settings')}
              className="font-bold underline cursor-pointer"
            >
              Settings icon
            </button>{' '}
            to paste your deployed GAS URL.
          </div>
        )}

        {error && (
          <div className="mb-4 rounded-xl border border-rose-200 bg-rose-50 px-3.5 py-2.5 text-xs font-medium text-rose-800">
            {error}
          </div>
        )}
        {info && (
          <div className="mb-4 rounded-xl border border-emerald-200 bg-emerald-50 px-3.5 py-2.5 text-xs font-medium text-emerald-800">
            {info}
          </div>
        )}

        {mode === 'settings' && (
          <form onSubmit={handleSaveGas} className="space-y-4">
            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">
                Google Apps Script Web App URL
              </label>
              <input
                type="url"
                value={gasInput}
                onChange={(e) => setGasInput(e.target.value)}
                placeholder="https://script.google.com/macros/s/.../exec"
                className="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-slate-500"
                required
              />
              <p className="mt-1.5 text-xs text-slate-500">
                Deploy <code>gas/Code.gs</code> as a Web App (Execute as: Me, Access: Anyone) on
                your Google Sheet, then paste the URL here.
              </p>
            </div>
            <button
              type="submit"
              className="w-full rounded-xl bg-slate-900 py-2.5 text-sm font-semibold text-white hover:bg-slate-800 cursor-pointer"
            >
              Save GAS URL
            </button>
          </form>
        )}

        {mode === 'signup' && (
          <form onSubmit={handleSignUp} className="space-y-3">
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div>
                <label className="block text-xs font-semibold text-slate-700 mb-1">Full Name</label>
                <input
                  type="text"
                  value={name}
                  onChange={(e) => setName(e.target.value)}
                  required
                  className="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-slate-500"
                />
              </div>
              <div>
                <label className="block text-xs font-semibold text-slate-700 mb-1">Date of Birth</label>
                <input
                  type="date"
                  value={dob}
                  onChange={(e) => setDob(e.target.value)}
                  required
                  className="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-slate-500"
                />
              </div>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div>
                <label className="block text-xs font-semibold text-slate-700 mb-1">City</label>
                <input
                  type="text"
                  value={city}
                  onChange={(e) => setCity(e.target.value)}
                  required
                  className="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-slate-500"
                />
              </div>
              <div>
                <label className="block text-xs font-semibold text-slate-700 mb-1">Country</label>
                <input
                  type="text"
                  value={country}
                  onChange={(e) => setCountry(e.target.value)}
                  required
                  className="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-slate-500"
                />
              </div>
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Email Address</label>
              <input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
                className="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-slate-500"
              />
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Password</label>
              <input
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                minLength={6}
                required
                className="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-slate-500"
              />
            </div>

            <button
              type="submit"
              disabled={loading}
              className="w-full rounded-xl bg-slate-900 py-2.5 text-sm font-semibold text-white hover:bg-slate-800 disabled:opacity-50 cursor-pointer"
            >
              {loading ? 'Sending Verification Code...' : 'Sign Up & Send Verification Email'}
            </button>

            <p className="text-center text-xs text-slate-500 pt-1">
              Already have an account?{' '}
              <button
                type="button"
                onClick={() => setMode('signin')}
                className="font-semibold text-slate-900 underline cursor-pointer"
              >
                Sign In
              </button>
            </p>
          </form>
        )}

        {mode === 'verify' && (
          <form onSubmit={handleVerify} className="space-y-4">
            <p className="text-xs text-slate-600">
              Enter the 6-digit verification code sent to <strong>{email}</strong>.
            </p>
            <input
              type="text"
              value={code}
              onChange={(e) => setCode(e.target.value)}
              placeholder="6-digit code"
              required
              className="w-full rounded-xl border border-slate-200 px-3 py-2.5 text-center text-lg font-mono tracking-widest outline-none focus:border-slate-500"
            />
            <button
              type="submit"
              disabled={loading}
              className="w-full rounded-xl bg-emerald-600 py-2.5 text-sm font-semibold text-white hover:bg-emerald-700 disabled:opacity-50 cursor-pointer"
            >
              {loading ? 'Verifying...' : 'Verify Email'}
            </button>
          </form>
        )}

        {mode === 'signin' && (
          <form onSubmit={handleSignIn} className="space-y-3">
            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Email Address</label>
              <input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
                className="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-slate-500"
              />
            </div>
            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Password</label>
              <input
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
                className="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-slate-500"
              />
            </div>
            <button
              type="submit"
              disabled={loading}
              className="w-full rounded-xl bg-slate-900 py-2.5 text-sm font-semibold text-white hover:bg-slate-800 disabled:opacity-50 cursor-pointer"
            >
              {loading ? 'Signing In...' : 'Sign In'}
            </button>
            <p className="text-center text-xs text-slate-500 pt-1">
              New here?{' '}
              <button
                type="button"
                onClick={() => setMode('signup')}
                className="font-semibold text-slate-900 underline cursor-pointer"
              >
                Create an account
              </button>
            </p>
          </form>
        )}

        {mode === 'profile' && member && (
          <div className="space-y-5">
            <div className="flex items-center justify-between rounded-xl bg-slate-900 p-4 text-white">
              <div>
                <div className="flex items-center gap-1.5">
                  <span className="font-bold text-base">{member.name}</span>
                  {member.emailVerified && (
                    <span className="inline-flex items-center gap-0.5 rounded-full bg-emerald-500/20 px-2 py-0.5 text-[10px] font-semibold text-emerald-300">
                      <CheckCircle2 className="h-3 w-3" /> Verified
                    </span>
                  )}
                </div>
                <p className="text-xs text-slate-300">
                  {member.city}, {member.country} • {member.email}
                </p>
              </div>
              <div className="text-right">
                <div className="text-[11px] text-slate-400">Total XP</div>
                <div className="text-xl font-bold text-amber-300">{member.totalXp}</div>
              </div>
            </div>

            <div>
              <h3 className="text-xs font-bold uppercase tracking-wider text-slate-500 mb-2 flex items-center gap-1.5">
                <Award className="h-3.5 w-3.5" /> Ranks by Level Track
              </h3>
              <div className="grid grid-cols-2 gap-2.5">
                {tracks.map((tr) => (
                  <div key={tr} className="rounded-xl border border-slate-200 p-3">
                    <div className="flex items-center justify-between text-xs">
                      <span className="font-bold text-slate-900">{tr}</span>
                      <span className="font-semibold text-amber-700">
                        {member.xpByLevel?.[tr] || 0} XP
                      </span>
                    </div>
                    <div className="mt-1 text-xs font-medium text-slate-600">
                      {member.ranksByLevel?.[tr] || '-'}
                    </div>
                  </div>
                ))}
              </div>
            </div>

            <div className="grid grid-cols-2 gap-2.5 text-xs">
              <div className="rounded-xl bg-slate-50 p-3 border border-slate-100">
                <span className="text-slate-500">Completed Chapters</span>
                <div className="text-base font-bold text-slate-900 mt-0.5">
                  {member.completedChapters.length}
                </div>
              </div>
              <div className="rounded-xl bg-slate-50 p-3 border border-slate-100">
                <span className="text-slate-500">Completed Books</span>
                <div className="text-base font-bold text-slate-900 mt-0.5">
                  {member.completedBooks.length}
                </div>
              </div>
            </div>

            {leaders.length > 0 && (
              <div>
                <h3 className="text-xs font-bold uppercase tracking-wider text-slate-500 mb-2 flex items-center gap-1.5">
                  <Trophy className="h-3.5 w-3.5 text-amber-500" /> Top Members
                </h3>
                <div className="space-y-1.5 max-h-40 overflow-y-auto">
                  {leaders.slice(0, 5).map((l, idx) => (
                    <div
                      key={idx}
                      className="flex items-center justify-between rounded-lg bg-slate-50 px-3 py-1.5 text-xs"
                    >
                      <span>
                        <strong>#{idx + 1}</strong> {l.name} ({l.country})
                      </span>
                      <span className="font-bold text-amber-700">{l.totalXp} XP</span>
                    </div>
                  ))}
                </div>
              </div>
            )}

            <div className="flex items-center justify-between pt-3 border-t border-slate-100">
              <button
                onClick={async () => {
                  const ok = await syncNow();
                  setInfo(ok ? 'Synced to Google Sheet!' : 'Sync failed — check GAS URL.');
                }}
                className="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 px-3 py-1.5 text-xs font-semibold text-slate-700 hover:bg-slate-50 cursor-pointer"
              >
                <RefreshCw className="h-3.5 w-3.5" />
                Sync to Sheet
              </button>
              <button
                onClick={() => {
                  signOut();
                  onClose();
                }}
                className="inline-flex items-center gap-1.5 rounded-lg bg-rose-50 px-3 py-1.5 text-xs font-semibold text-rose-700 hover:bg-rose-100 cursor-pointer"
              >
                <LogOut className="h-3.5 w-3.5" />
                Sign Out
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};
