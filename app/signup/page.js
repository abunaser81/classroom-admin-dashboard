import AuthForm from '@/components/AuthForm';
export const metadata = { title: 'Sign up | Classroom Admin', description: 'Create an account for the protected classroom dashboard.' };
export default function SignupPage() { return <AuthForm mode="signup" />; }
