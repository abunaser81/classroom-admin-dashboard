export default function DashboardHeader({ section, config }) {
  return (
    <header className="topbar">
      <div>
        <p className="eyebrow">Next.js · React · Node.js · MySQL</p>
        <h1>{section === 'overview' ? 'Classroom overview' : config[section].title}</h1>
        <p>Manage your school records from one secure admin dashboard.</p>
      </div>
      <span className="badge">Admin</span>
    </header>
  );
}
