export default function DataTable({ title, columns, rows, onDelete }) {
  return (<section className="card table-card"><div className="card-head"><h2>{title}</h2><span>{rows.length} records</span></div>
    <div className="table-wrap"><table><thead><tr>{columns.map(c=><th key={c.key}>{c.label}</th>)}<th>Action</th></tr></thead>
    <tbody>{rows.length ? rows.map(row => (<tr key={row.id}>{columns.map(c=><td key={c.key}>{String(row[c.key] ?? '—')}</td>)}
      <td><button className="delete" onClick={() => onDelete(row.id)}>Delete</button></td></tr>))
      : <tr><td colSpan={columns.length+1} className="empty">No records found.</td></tr>}</tbody></table></div></section>);
}
