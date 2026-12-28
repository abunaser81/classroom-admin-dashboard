export default function DashboardOverview({ data, rate }) {
  return (
    <div className="grid-two">
      <section className="card">
        <h2>Recent assignments</h2>
        {data.assignments.slice(0, 5).map((assignment) => (
          <div className="list-row" key={assignment.id}>
            <span><strong>{assignment.title}</strong><small>{assignment.class_name}</small></span>
            <em>{assignment.status}</em>
          </div>
        ))}
      </section>
      <section className="card">
        <h2>Today at a glance</h2>
        <div className="list-row"><span>Attendance rate</span><strong>{rate}%</strong></div>
        <div className="list-row"><span>Database</span><strong>{data.source === 'mysql' ? 'MySQL' : 'Demo mode'}</strong></div>
        <div className="list-row"><span>Open assignments</span><strong>{data.assignments.filter((assignment) => String(assignment.status).toLowerCase() === 'open').length}</strong></div>
        <p className="muted">Use the sidebar to add, search and delete students, teachers, classes, attendance and assignments.</p>
      </section>
    </div>
  );
}
