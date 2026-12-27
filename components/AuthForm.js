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
