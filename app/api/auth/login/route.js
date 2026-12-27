import { NextResponse } from 'next/server';
import { getPool } from '@/lib/db';
import { createSessionToken, ensureUsersTable, sessionCookie, validateCredentials, verifyPassword } from '@/lib/auth';

export const dynamic = 'force-dynamic';

export async function POST(request) {
  try {
    const body = await request.json();
    const email = String(body.email || '').trim().toLowerCase();
    const password = String(body.password || '');
    const error = validateCredentials({ email, password }, false);
    if (error) return NextResponse.json({ error }, { status: 400 });
    await ensureUsersTable();
    const [rows] = await getPool().execute('SELECT id, name, email, password_hash, role FROM users WHERE email = ? LIMIT 1', [email]);
    const row = rows[0];
    if (!row || !verifyPassword(password, row.password_hash)) {
      return NextResponse.json({ error: 'Invalid email or password.' }, { status: 401 });
    }
    const user = { id: row.id, name: row.name, email: row.email, role: row.role };
    const response = NextResponse.json({ user });
    response.headers.set('Set-Cookie', sessionCookie(createSessionToken(user)));
    return response;
  } catch (e) {
    return NextResponse.json({ error: e.message }, { status: 500 });
  }
}
