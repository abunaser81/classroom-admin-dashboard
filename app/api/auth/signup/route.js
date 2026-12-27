import { NextResponse } from 'next/server';
import { getPool } from '@/lib/db';
import { createSessionToken, ensureUsersTable, hashPassword, sessionCookie, validateCredentials } from '@/lib/auth';

export const dynamic = 'force-dynamic';

export async function POST(request) {
  try {
    const body = await request.json();
    const name = String(body.name || '').trim();
    const email = String(body.email || '').trim().toLowerCase();
    const password = String(body.password || '');
    const error = validateCredentials({ name, email, password }, true);
    if (error) return NextResponse.json({ error }, { status: 400 });
    await ensureUsersTable();
    const [result] = await getPool().execute(
      'INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, ?)',
      [name, email, hashPassword(password), 'admin']
    );
    const user = { id: result.insertId, name, email, role: 'admin' };
    const response = NextResponse.json({ user }, { status: 201 });
    response.headers.set('Set-Cookie', sessionCookie(createSessionToken(user)));
    return response;
  } catch (e) {
    if (e.code === 'ER_DUP_ENTRY') return NextResponse.json({ error: 'An account with this email already exists. Please log in.' }, { status: 409 });
    return NextResponse.json({ error: e.message }, { status: 500 });
  }
}
