const items = [
  ['overview','Overview','▦'],['students','Students','🎓'],['teachers','Teachers','👩‍🏫'],
  ['classes','Classes','🏫'],['attendance','Attendance','✅'],['assignments','Assignments','📚']
];
export default function Sidebar({ section, setSection, source }) {
  return (<aside className="sidebar">
    <div className="brand"><span className="logo">🎓</span><div><strong>Classroom</strong><small>Admin Dashboard</small></div></div>
    <nav>{items.map(([key,label,icon]) => (
      <button key={key} className={section===key?'nav active':'nav'} onClick={() => setSection(key)}>{icon} {label}</button>
    ))}</nav>
    <div className="db-status"><span className="dot" />{source==='mysql'?'MySQL connected':'Demo data mode'}<small>{source==='mysql'?'Live database records':'Set DATABASE_URL for MySQL'}</small></div>
  </aside>);
}
