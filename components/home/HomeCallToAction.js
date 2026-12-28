import Link from 'next/link';

export default function HomeCallToAction() {
  return (
    <section className="home-cta">
      <div>
        <h2>Ready to manage your classroom?</h2>
        <p>Open the separate admin dashboard to view live students, teachers, classes, attendance and assignments.</p>
      </div>
      <Link href="/dashboard" className="btn-primary light">Open dashboard →</Link>
    </section>
  );
}
