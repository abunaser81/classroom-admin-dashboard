import AuthForm from '@/components/AuthForm';
export const metadata = { title: 'Log in | Classroom Admin', description: 'Log in to the protected classroom dashboard.' };
export default function LoginPage() { return <AuthForm mode="login" />; }
