import Link from 'next/link';

export default function HomeFooter() {
  return (
    <footer className="home-footer">
      <span>🎓 Classroom Admin Dashboard</span>
      <span>Built with Next.js, React, Node.js and MySQL · Deployed on Netlify</span>
      <Link href="/dashboard">Dashboard</Link>
    </footer>
  );
}
