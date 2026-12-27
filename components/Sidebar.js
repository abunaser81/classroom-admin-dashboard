import Link from 'next/link';
import LogoutButton from './LogoutButton';

const items = [
  ['overview','Overview','▦'],['students','Students','🎓'],['teachers','Teachers','👩‍🏫'],
  ['classes','Classes','🏫'],['attendance','Attendance','✅'],['assignments','Assignments','📚']
];

export default function Sidebar({ section, setSection, source }) {
  return (
    <aside className="sidebar">
      <Link href="/" className="brand" style={{ color: '#fff' }}>
        <span className="logo">🎓</span>
        <span><strong>Classroom</strong><small>Admin Dashboard</small></span>
      </Link>
      <nav>
        <Link href="/" className="nav" style={{ display: 'block' }}>🏠 Home page</Link>
        {items.map(([key, label, icon]) => (
          <button key={key} className={section === key ? 'nav active' : 'nav'} onClick={() => setSection(key)}>{icon} {label}</button>
        ))}
      </nav>
      <LogoutButton />
      <div className="db-status">
        <span className="dot" />{source === 'mysql' ? 'MySQL connected' : 'Demo data mode'}
        <small>{source === 'mysql' ? 'Live database records' : 'Set DATABASE_URL for MySQL'}</small>
      </div>
    </aside>
  );
}
