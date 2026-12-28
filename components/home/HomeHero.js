import Link from 'next/link';

export default function HomeHero() {
  return (
    <section className="hero">
      <div className="hero-copy">
        <p className="eyebrow">Next.js · React · Node.js · MySQL</p>
        <h1>Run your classroom from one calm, organised dashboard.</h1>
        <p className="hero-lead">Students, teachers, classes, attendance and assignments — managed in a fast, modern admin panel backed by a real MySQL database.</p>
        <div className="hero-actions">
          <Link href="/dashboard" className="btn-primary">Open admin dashboard →</Link>
          <a href="#modules" className="btn-ghost">Explore modules</a>
        </div>
        <ul className="hero-points">
          <li>✓ Live MySQL records</li>
          <li>✓ Search, add and delete</li>
          <li>✓ Responsive on any device</li>
        </ul>
      </div>
      <div className="hero-panel" aria-label="Dashboard preview">
        <div className="panel-head"><span className="dot" /> MySQL connected <em>Admin</em></div>
        <div className="panel-stats">
          <div><small>Students</small><strong>3</strong></div>
          <div><small>Teachers</small><strong>2</strong></div>
          <div><small>Classes</small><strong>2</strong></div>
          <div><small>Attendance</small><strong>67%</strong></div>
        </div>
        <div className="panel-row"><span><strong>Algebra worksheet</strong><small>Grade 8-A</small></span><em>Open</em></div>
        <div className="panel-row"><span><strong>Essay: My hometown</strong><small>Grade 9-B</small></span><em>Open</em></div>
        <div className="panel-row"><span><strong>Ayesha Rahman</strong><small>Grade 8-A · Present</small></span><em>✓</em></div>
        <Link href="/dashboard" className="panel-link">Go to the live dashboard →</Link>
      </div>
    </section>
  );
}
