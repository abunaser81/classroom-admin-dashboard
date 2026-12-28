import StatCard from '../StatCard';

export default function DashboardStats({ data, rate, present }) {
  return (
    <div className="stats">
      <StatCard icon="🎓" label="Students" value={data.students.length} note="Enrolled learners" />
      <StatCard icon="👩‍🏫" label="Teachers" value={data.teachers.length} note="Teaching staff" />
      <StatCard icon="🏫" label="Classes" value={data.classes.length} note="Active classrooms" />
      <StatCard icon="✅" label="Attendance" value={rate + '%'} note={present + ' present records'} />
      <StatCard icon="📚" label="Assignments" value={data.assignments.length} note="Homework tasks" />
    </div>
  );
}
