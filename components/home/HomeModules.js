import Link from 'next/link';

const modules = [
  ['🎓', 'Students', 'Keep learner profiles, contact details and class enrolments organised in one place.'],
  ['👩‍🏫', 'Teachers', 'Manage teaching staff, subjects and contact information with ease.'],
  ['🏫', 'Classes', 'See every classroom, its teacher and room at a glance.'],
  ['✅', 'Attendance', 'Track present, absent and late records and monitor the attendance rate.'],
  ['📚', 'Assignments', 'Plan homework by class with due dates and open or closed status.'],
  ['🗄️', 'MySQL database', 'Real records are stored in MySQL and served through secure Next.js API routes.']
];

export default function HomeModules() {
  return (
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
  );
}
