export default function StatCard({ icon, label, value, note }) {
  return (<article className="card stat"><span className="stat-icon">{icon}</span><div><small>{label}</small><strong>{value}</strong><p>{note}</p></div></article>);
}
