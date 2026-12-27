import { cookies } from 'next/headers';
import { redirect } from 'next/navigation';
import Dashboard from '@/components/Dashboard';
import { SESSION_COOKIE, verifySessionToken } from '@/lib/auth';

export const metadata = {
  title: 'Dashboard | Classroom Admin',
  description: 'Manage students, teachers, classes, attendance and assignments.'
};
export const dynamic = 'force-dynamic';

export default async function DashboardPage() {
  const cookieStore = await cookies();
  const token = cookieStore.get(SESSION_COOKIE)?.value;
  const user = verifySessionToken(token);
  if (!user) redirect('/login');
  return <Dashboard />;
}
