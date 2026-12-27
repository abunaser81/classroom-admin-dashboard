import os
files = {}
files['lib/auth.js'] = r'''
import crypto from 'crypto';
import { getPool, hasDatabase } from './db';

export const SESSION_COOKIE = 'classroom_session';
const MAX_AGE = 60 * 60 * 24 * 7;

function secret() {
  return process.env.AUTH_SECRET || process.env.DATABASE_URL || 'classroom-local-development-secret';
}

function base64url(input) {
  return Buffer.from(input).toString('base64url');
}

export async function ensureUsersTable() {
  if (!hasDatabase()) throw new Error('Database is not configured. Set DATABASE_URL to enable sign-up and login.');
  await getPool().query(`CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(120) NOT NULL,
    email VARCHAR(160) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(30) NOT NULL DEFAULT 'admin',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
  )`);
}

export function hashPassword(password) {
  const salt = crypto.randomBytes(16).toString('hex');
  const hash = crypto.scryptSync(password, salt, 64).toString('hex');
  return 'scrypt:' + salt + ':' + hash;
}

export function verifyPassword(password, stored) {
  const parts = String(stored || '').split(':');
  if (parts.length !== 3 || parts[0] !== 'scrypt') return false;
  const expected = Buffer.from(parts[2], 'hex');
  const actual = crypto.scryptSync(password, parts[1], 64);
  return expected.length === actual.length && crypto.timingSafeEqual(expected, actual);
}

export function createSessionToken(user) {
  const payload = base64url(JSON.stringify({
    id: user.id,
    name: user.name,
    email: user.email,
    role: user.role || 'admin',
    exp: Math.floor(Date.now() / 1000) + MAX_AGE
  }));
  const signature = crypto.createHmac('sha256', secret()).update(payload).digest('base64url');
  return payload + '.' + signature;
}

export function verifySessionToken(token) {
  if (!token || !token.includes('.')) return null;
  const [payload, signature] = token.split('.');
  const expected = crypto.createHmac('sha256', secret()).update(payload).digest('base64url');
  const a = Buffer.from(signature);
  const b = Buffer.from(expected);
  if (a.length !== b.length || !crypto.timingSafeEqual(a, b)) return null;
  try {
    const user = JSON.parse(Buffer.from(payload, 'base64url').toString('utf8'));
    if (!user.exp || user.exp < Math.floor(Date.now() / 1000)) return null;
    return user;
  } catch {
    return null;
  }
}

export function sessionCookie(token) {
  const secure = process.env.NODE_ENV === 'production' ? '; Secure' : '';
  return SESSION_COOKIE + '=' + token + '; Path=/; HttpOnly; SameSite=Lax; Max-Age=' + MAX_AGE + secure;
}

export function clearSessionCookie() {
  const secure = process.env.NODE_ENV === 'production' ? '; Secure' : '';
  return SESSION_COOKIE + '=; Path=/; HttpOnly; SameSite=Lax; Max-Age=0' + secure;
}

export function getSessionFromRequest(request) {
  const cookie = request.headers.get('cookie') || '';
  const match = cookie.split(';').map((part) => part.trim()).find((part) => part.startsWith(SESSION_COOKIE + '='));
  if (!match) return null;
  return verifySessionToken(decodeURIComponent(match.slice(SESSION_COOKIE.length + 1)));
}

export function validateCredentials({ name, email, password }, requireName) {
  const cleanEmail = String(email || '').trim().toLowerCase();
  if (requireName && String(name || '').trim().length < 2) return 'Please enter your name.';
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(cleanEmail)) return 'Please enter a valid email address.';
  if (String(password || '').length < 8) return 'Password must be at least 8 characters.';
  return null;
}
'''
files['app/api/auth/signup/route.js'] = r'''
import { NextResponse } from 'next/server';
import { getPool } from '@/lib/db';
import { createSessionToken, ensureUsersTable, hashPassword, sessionCookie, validateCredentials } from '@/lib/auth';

export const dynamic = 'force-dynamic';

export async function POST(request) {
  try {
    const body = await request.json();
    const name = String(body.name || '').trim();
    const email = String(body.email || '').trim().toLowerCase();
    const password = String(body.password || '');
    const error = validateCredentials({ name, email, password }, true);
    if (error) return NextResponse.json({ error }, { status: 400 });
    await ensureUsersTable();
    const [result] = await getPool().execute(
      'INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, ?)',
      [name, email, hashPassword(password), 'admin']
    );
    const user = { id: result.insertId, name, email, role: 'admin' };
    const response = NextResponse.json({ user }, { status: 201 });
    response.headers.set('Set-Cookie', sessionCookie(createSessionToken(user)));
    return response;
  } catch (e) {
    if (e.code === 'ER_DUP_ENTRY') return NextResponse.json({ error: 'An account with this email already exists. Please log in.' }, { status: 409 });
    return NextResponse.json({ error: e.message }, { status: 500 });
  }
}
'''
files['app/api/auth/login/route.js'] = r'''
import { NextResponse } from 'next/server';
import { getPool } from '@/lib/db';
import { createSessionToken, ensureUsersTable, sessionCookie, validateCredentials, verifyPassword } from '@/lib/auth';

export const dynamic = 'force-dynamic';

export async function POST(request) {
  try {
    const body = await request.json();
    const email = String(body.email || '').trim().toLowerCase();
    const password = String(body.password || '');
    const error = validateCredentials({ email, password }, false);
    if (error) return NextResponse.json({ error }, { status: 400 });
    await ensureUsersTable();
    const [rows] = await getPool().execute('SELECT id, name, email, password_hash, role FROM users WHERE email = ? LIMIT 1', [email]);
    const row = rows[0];
    if (!row || !verifyPassword(password, row.password_hash)) {
      return NextResponse.json({ error: 'Invalid email or password.' }, { status: 401 });
    }
    const user = { id: row.id, name: row.name, email: row.email, role: row.role };
    const response = NextResponse.json({ user });
    response.headers.set('Set-Cookie', sessionCookie(createSessionToken(user)));
    return response;
  } catch (e) {
    return NextResponse.json({ error: e.message }, { status: 500 });
  }
}
'''
files['app/api/auth/logout/route.js'] = r'''
import { NextResponse } from 'next/server';
import { clearSessionCookie } from '@/lib/auth';

export async function POST() {
  const response = NextResponse.json({ ok: true });
  response.headers.set('Set-Cookie', clearSessionCookie());
  return response;
}
'''
files['app/api/auth/me/route.js'] = r'''
import { NextResponse } from 'next/server';
import { getSessionFromRequest } from '@/lib/auth';

export const dynamic = 'force-dynamic';

export async function GET(request) {
  const user = getSessionFromRequest(request);
  if (!user) return NextResponse.json({ error: 'Not signed in.' }, { status: 401 });
  return NextResponse.json({ user });
}
'''
files['components/AuthForm.js'] = r'''
'use client';
import Link from 'next/link';
import { useState } from 'react';

export default function AuthForm({ mode }) {
  const isSignup = mode === 'signup';
  const [form, setForm] = useState({ name: '', email: '', password: '' });
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  async function submit(event) {
    event.preventDefault();
    setError('');
    setLoading(true);
    try {
      const response = await fetch(isSignup ? '/api/auth/signup' : '/api/auth/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(form)
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.error || 'Something went wrong. Please try again.');
      window.location.href = '/dashboard';
    } catch (e) {
      setError(e.message);
      setLoading(false);
    }
  }

  return (
    <main className="auth-page">
      <section className="auth-card">
        <Link href="/" className="home-brand"><span className="logo">🎓</span><span><strong>Classroom</strong><small>Admin Dashboard</small></span></Link>
        <h1>{isSignup ? 'Create your account' : 'Welcome back'}</h1>
        <p>{isSignup ? 'Sign up to access the protected classroom dashboard. Your password is hashed before it is stored in MySQL.' : 'Log in to access the protected classroom dashboard.'}</p>
        {error && <div className="auth-error">{error}</div>}
        <form onSubmit={submit} className="auth-form">
          {isSignup && (
            <label>Full name
              <input required autoComplete="name" value={form.name} onChange={(e) => setForm({ ...form, name: e.target.value })} placeholder="Your name" />
            </label>
          )}
          <label>Email address
            <input required type="email" autoComplete="email" value={form.email} onChange={(e) => setForm({ ...form, email: e.target.value })} placeholder="you@example.com" />
          </label>
          <label>Password
            <input required type="password" minLength={8} autoComplete={isSignup ? 'new-password' : 'current-password'} value={form.password} onChange={(e) => setForm({ ...form, password: e.target.value })} placeholder="At least 8 characters" />
          </label>
          <button className="btn-primary auth-submit" type="submit" disabled={loading}>
            {loading ? 'Please wait…' : isSignup ? 'Sign up and open dashboard' : 'Log in to dashboard'}
          </button>
        </form>
        <p className="auth-switch">
          {isSignup ? <>Already have an account? <Link href="/login">Log in</Link></> : <>New to Classroom? <Link href="/signup">Create an account</Link></>}
        </p>
        <Link href="/" className="auth-home">← Back to home page</Link>
      </section>
    </main>
  );
}
'''
files['components/LogoutButton.js'] = r'''
'use client';

export default function LogoutButton() {
  async function logout() {
    await fetch('/api/auth/logout', { method: 'POST' });
    window.location.href = '/login';
  }
  return <button className="nav logout-btn" onClick={logout}>🚪 Log out</button>;
}
'''
files['app/login/page.js'] = r'''
import AuthForm from '@/components/AuthForm';
export const metadata = { title: 'Log in | Classroom Admin', description: 'Log in to the protected classroom dashboard.' };
export default function LoginPage() { return <AuthForm mode="login" />; }
'''
files['app/signup/page.js'] = r'''
import AuthForm from '@/components/AuthForm';
export const metadata = { title: 'Sign up | Classroom Admin', description: 'Create an account for the protected classroom dashboard.' };
export default function SignupPage() { return <AuthForm mode="signup" />; }
'''
files['app/dashboard/page.js'] = r'''
import { cookies } from 'next/headers';
import { redirect } from 'next/navigation';
import Dashboard from '@/components/Dashboard';
import { SESSION_COOKIE, verifySessionToken } from '@/lib/auth';

export const metadata = {
  title: 'Dashboard | Classroom Admin',
  description: 'Manage students, teachers, classes, attendance and assignments.'
};
export const dynamic = 'force-dynamic';

export default async function DashboardPage() {
  const cookieStore = await cookies();
  const token = cookieStore.get(SESSION_COOKIE)?.value;
  const user = verifySessionToken(token);
  if (!user) redirect('/login');
  return <Dashboard />;
}
'''
files['app/api/dashboard/route.js'] = r'''
import { NextResponse } from 'next/server';
import { createRecord, deleteRecord, getDashboard } from '@/lib/repository';
import { getSessionFromRequest } from '@/lib/auth';

export const dynamic = 'force-dynamic';

function unauthorised() {
  return NextResponse.json({ error: 'Please log in to access the dashboard.' }, { status: 401 });
}

export async function GET(request) {
  if (!getSessionFromRequest(request)) return unauthorised();
  try { return NextResponse.json(await getDashboard()); }
  catch (e) { return NextResponse.json({ error: 'Database error: ' + e.message }, { status: 500 }); }
}

export async function POST(request) {
  if (!getSessionFromRequest(request)) return unauthorised();
  try {
    const body = await request.json();
    return NextResponse.json(await createRecord(body.entity, body.values), { status: 201 });
  } catch (e) { return NextResponse.json({ error: e.message }, { status: 400 }); }
}

export async function DELETE(request) {
  if (!getSessionFromRequest(request)) return unauthorised();
  try {
    const url = new URL(request.url);
    await deleteRecord(url.searchParams.get('entity'), url.searchParams.get('id'));
    return NextResponse.json({ ok: true });
  } catch (e) { return NextResponse.json({ error: e.message }, { status: 400 }); }
}
'''
for path, content in files.items():
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, 'w', encoding='utf-8') as handle:
        handle.write(content.strip() + '\n')

# Home page: add Login / Sign up links
path = 'components/HomePage.js'
text = open(path, encoding='utf-8').read()
old = '<Link href="/dashboard" className="home-nav-cta">Open dashboard</Link>'
new = '<Link href="/login">Log in</Link>\n          <Link href="/signup">Sign up</Link>\n          ' + old
if '/login' not in text and old in text:
    open(path, 'w', encoding='utf-8').write(text.replace(old, new, 1))

# Sidebar: add logout button
path = 'components/Sidebar.js'
text = open(path, encoding='utf-8').read()
if 'LogoutButton' not in text:
    text = text.replace("import Link from 'next/link';", "import Link from 'next/link';\nimport LogoutButton from './LogoutButton';", 1)
    text = text.replace('<div className="db-status">', '<LogoutButton />\n      <div className="db-status">', 1)
    open(path, 'w', encoding='utf-8').write(text)

# Styles for auth pages
path = 'app/globals.css'
text = open(path, encoding='utf-8').read()
if '.auth-page' not in text:
    text += r'''

/* Sign-up / login gate */
.auth-page{min-height:100vh;display:grid;place-items:center;padding:32px 20px;background:radial-gradient(900px 500px at 85% -10%,#c7d2fe 0,transparent 60%),radial-gradient(700px 420px at -10% 20%,#bae6fd 0,transparent 55%),#f6f7fc}
.auth-card{width:min(460px,100%);background:#fff;border:1px solid #e5e7eb;border-radius:24px;padding:34px;box-shadow:0 30px 70px rgba(15,23,42,.14)}
.auth-card h1{font-size:34px;letter-spacing:-.02em;margin:26px 0 10px}.auth-card>p{color:#64748b;line-height:1.6}
.auth-form{display:grid;gap:16px;margin-top:22px}.auth-form label{font-size:14px;font-weight:700;color:#475569}
.auth-submit{width:100%;border:0;cursor:pointer;font-size:16px}.auth-submit:disabled{opacity:.65;cursor:wait}
.auth-error{background:#fef2f2;border:1px solid #fecaca;color:#b91c1c;padding:12px 14px;border-radius:12px;margin-top:16px;font-weight:600}
.auth-switch{text-align:center;margin:20px 0 8px}.auth-switch a,.auth-home{color:#4f46e5;font-weight:800}.auth-home{display:block;text-align:center;margin-top:10px}
.logout-btn{width:100%;margin-top:auto}
.sidebar .db-status{margin-top:0}
'''
    open(path, 'w', encoding='utf-8').write(text)

# Schema: users table
path = 'database/schema.sql'
text = open(path, encoding='utf-8').read()
if 'CREATE TABLE IF NOT EXISTS users' not in text:
    text += "\nCREATE TABLE IF NOT EXISTS users (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(120) NOT NULL, email VARCHAR(160) NOT NULL UNIQUE, password_hash VARCHAR(255) NOT NULL, role VARCHAR(30) NOT NULL DEFAULT 'admin', created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);\n"
    open(path, 'w', encoding='utf-8').write(text)

# README: auth note
path = 'README.md'
text = open(path, encoding='utf-8').read()
if '## Authentication' not in text:
    text += "\n## Authentication\nThe dashboard at `/dashboard` is protected by sign-up/login. Accounts are stored in the MySQL `users` table with scrypt-hashed passwords (never plain text). Sessions use a signed, HttpOnly cookie. Set `AUTH_SECRET` in production for a dedicated session secret.\n"
    open(path, 'w', encoding='utf-8').write(text)

print('Authentication update complete:', len(files), 'files written')
