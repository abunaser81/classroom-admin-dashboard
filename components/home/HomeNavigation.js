import Link from 'next/link';

export default function HomeNavigation() {
  return (
    <header className="home-nav">
      <Link href="/" className="home-brand"><span className="logo">🎓</span><span><strong>Classroom</strong><small>Admin Dashboard</small></span></Link>
      <nav className="home-links">
        <a href="#features">Features</a>
        <a href="#modules">Modules</a>
        <a href="#how">How it works</a>
        <Link href="/login">Log in</Link>
      </nav>
    </header>
  );
}
