import './globals.css';
export const metadata = {
  title: 'Classroom Admin Dashboard',
  description: 'Manage students, teachers, classes, attendance and assignments with Next.js and MySQL.',
  icons: { icon: '/icon.svg' }
};
export default function RootLayout({ children }) {
  return (<html lang="en"><body>{children}</body></html>);
}
