import { NextResponse } from 'next/server';
import { hasDatabase } from '@/lib/db';
export function GET(){ return NextResponse.json({ status:'ok', database:hasDatabase()?'mysql-configured':'demo', time:new Date().toISOString() }); }
