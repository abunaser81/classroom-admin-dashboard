import { NextResponse } from 'next/server';
import { createRecord, deleteRecord, getDashboard } from '@/lib/repository';
import { getSessionFromRequest } from '@/lib/auth';

export const dynamic = 'force-dynamic';

function unauthorised() {
  return NextResponse.json({ error: 'Please log in to access the dashboard.' }, { status: 401 });
}

export async function GET(request) {
  if (!getSessionFromRequest(request)) return unauthorised();
  try { return NextResponse.json(await getDashboard()); }
  catch (e) { return NextResponse.json({ error: 'Database error: ' + e.message }, { status: 500 }); }
}

export async function POST(request) {
  if (!getSessionFromRequest(request)) return unauthorised();
  try {
    const body = await request.json();
    return NextResponse.json(await createRecord(body.entity, body.values), { status: 201 });
  } catch (e) { return NextResponse.json({ error: e.message }, { status: 400 }); }
}

export async function DELETE(request) {
  if (!getSessionFromRequest(request)) return unauthorised();
  try {
    const url = new URL(request.url);
    await deleteRecord(url.searchParams.get('entity'), url.searchParams.get('id'));
    return NextResponse.json({ ok: true });
  } catch (e) { return NextResponse.json({ error: e.message }, { status: 400 }); }
}
