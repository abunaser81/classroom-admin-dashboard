import Link from 'next/link';

const modules = [
  ['🎓', 'Students', 'Keep learner profiles, contact details and class enrolments organised in one place.'],
  ['👩‍🏫', 'Teachers', 'Manage teaching staff, subjects and contact information with ease.'],
  ['🏫', 'Classes', 'See every classroom, its teacher and room at a glance.'],
  ['✅', 'Attendance', 'Track present, absent and late records and monitor the attendance rate.'],
  ['📚', 'Assignments', 'Plan homework by class with due dates and open or closed status.'],
  ['🗄️', 'MySQL database', 'Real records are stored in MySQL and served through secure Next.js API routes.']
];

const steps = [
  ['01', 'Open the dashboard', 'Go to the separate admin dashboard from the button above.'],
  ['02', 'Choose a module', 'Pick students, teachers, classes, attendance or assignments from the sidebar.'],
  ['03', 'Add, search or delete', 'Use the forms and search box — changes are saved straight to the database.']
];

export default function HomePage() {
  return (
    <main className="home">
      <header className="home-nav">
        <Link href="/" className="home-brand"><span className="logo">🎓</span><span><strong>Classroom</strong><small>Admin Dashboard</small></span></Link>
        <nav className="home-links">
          <a href="#features">Features</a>
          <a href="#modules">Modules</a>
          <a href="#how">How it works</a>
          <Link href="/login">Log in</Link>
          <Link href="/signup">Sign up</Link>
          <Link href="/dashboard" className="home-nav-cta">Open dashboard</Link>
        </nav>
      </header>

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

      <section id="features" className="home-section">
        <p className="eyebrow">Why Classroom</p>
        <h2>Everything a school office needs, without the spreadsheets.</h2>
        <p className="section-lead">A professional home page for visitors, and a separate dashboard for day-to-day administration. Records update instantly through the API and persist in MySQL.</p>
      </section>

      <section id="modules" className="home-section">
        <div className="module-grid">
          {modules.map(([icon, title, text]) => (
            <article className="module-card" key={title}>
              <span className="module-icon">{icon}</span>
              <h3>{title}</h3>
              <p>{text}</p>
              <Link href="/dashboard">Open in dashboard →</Link>
            </article>
          ))}
        </div>
      </section>

      <section id="how" className="home-section">
        <p className="eyebrow">How it works</p>
        <h2>From home page to records in three steps.</h2>
        <div className="step-grid">
          {steps.map(([number, title, text]) => (
            <article className="step-card" key={number}><span>{number}</span><h3>{title}</h3><p>{text}</p></article>
          ))}
        </div>
      </section>

      <section className="home-cta">
        <div>
          <h2>Ready to manage your classroom?</h2>
          <p>Open the separate admin dashboard to view live students, teachers, classes, attendance and assignments.</p>
        </div>
        <Link href="/dashboard" className="btn-primary light">Open dashboard →</Link>
      </section>

      <footer className="home-footer">
        <span>🎓 Classroom Admin Dashboard</span>
        <span>Built with Next.js, React, Node.js and MySQL · Deployed on Netlify</span>
        <Link href="/dashboard">Dashboard</Link>
      </footer>
    </main>
  );
}
