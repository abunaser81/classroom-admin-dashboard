import { NextResponse } from 'next/server';
import { createRecord, deleteRecord, getDashboard } from '@/lib/repository';
export const dynamic='force-dynamic';
export async function GET(){ try{ return NextResponse.json(await getDashboard()); }catch(e){ return NextResponse.json({error:'Database error: '+e.message},{status:500}); } }
export async function POST(request){ try{ const body=await request.json(); return NextResponse.json(await createRecord(body.entity,body.values),{status:201}); }catch(e){ return NextResponse.json({error:e.message},{status:400}); } }
export async function DELETE(request){ try{ const url=new URL(request.url); await deleteRecord(url.searchParams.get('entity'),url.searchParams.get('id')); return NextResponse.json({ok:true}); }catch(e){ return NextResponse.json({error:e.message},{status:400}); } }
