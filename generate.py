import os
files = {}
files['next.config.mjs'] = r'''
/** @type {import('next').NextConfig} */
const nextConfig = { reactStrictMode: true };
export default nextConfig;
'''
files['jsconfig.json'] = r'''
{ "compilerOptions": { "baseUrl": ".", "paths": { "@/*": ["./*"] } } }
'''
files['.gitignore'] = "node_modules/\n.next/\n.env*.local\n"
files['.env.example'] = r'''
DATABASE_URL=mysql://user:password@host:3306/classroom
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=
MYSQL_DATABASE=classroom
MYSQL_SSL=false
'''
files['app/layout.js'] = r'''
import './globals.css';
export const metadata = {
  title: 'Classroom Admin Dashboard',
  description: 'Manage students, teachers, classes, attendance and assignments with Next.js and MySQL.',
  icons: { icon: '/icon.svg' }
};
export default function RootLayout({ children }) {
  return (<html lang="en"><body>{children}</body></html>);
}
'''
files['app/page.js'] = r'''
import Dashboard from '@/components/Dashboard';
export default function HomePage() { return <Dashboard />; }
'''
files['app/icon.svg'] = r'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#4f46e5"/><path d="M32 14 6 26l26 12 20-9.2V42h6V26L32 14z" fill="#fff"/><path d="M18 34.5V44c0 4 6.3 8 14 8s14-4 14-8v-9.5l-14 6.5-14-6.5z" fill="#c7d2fe"/></svg>
'''
files['components/Sidebar.js'] = r'''
const items = [
  ['overview','Overview','▦'],['students','Students','🎓'],['teachers','Teachers','👩‍🏫'],
  ['classes','Classes','🏫'],['attendance','Attendance','✅'],['assignments','Assignments','📚']
];
export default function Sidebar({ section, setSection, source }) {
  return (<aside className="sidebar">
    <div className="brand"><span className="logo">🎓</span><div><strong>Classroom</strong><small>Admin Dashboard</small></div></div>
    <nav>{items.map(([key,label,icon]) => (
      <button key={key} className={section===key?'nav active':'nav'} onClick={() => setSection(key)}>{icon} {label}</button>
    ))}</nav>
    <div className="db-status"><span className="dot" />{source==='mysql'?'MySQL connected':'Demo data mode'}<small>{source==='mysql'?'Live database records':'Set DATABASE_URL for MySQL'}</small></div>
  </aside>);
}
'''
files['components/StatCard.js'] = r'''
export default function StatCard({ icon, label, value, note }) {
  return (<article className="card stat"><span className="stat-icon">{icon}</span><div><small>{label}</small><strong>{value}</strong><p>{note}</p></div></article>);
}
'''
files['components/DataTable.js'] = r'''
export default function DataTable({ title, columns, rows, onDelete }) {
  return (<section className="card table-card"><div className="card-head"><h2>{title}</h2><span>{rows.length} records</span></div>
    <div className="table-wrap"><table><thead><tr>{columns.map(c=><th key={c.key}>{c.label}</th>)}<th>Action</th></tr></thead>
    <tbody>{rows.length ? rows.map(row => (<tr key={row.id}>{columns.map(c=><td key={c.key}>{String(row[c.key] ?? '—')}</td>)}
      <td><button className="delete" onClick={() => onDelete(row.id)}>Delete</button></td></tr>))
      : <tr><td colSpan={columns.length+1} className="empty">No records found.</td></tr>}</tbody></table></div></section>);
}
'''
files['components/Dashboard.js'] = r'''
'use client';
import { useEffect, useMemo, useState } from 'react';
import Sidebar from './Sidebar';
import StatCard from './StatCard';
import DataTable from './DataTable';
const config = {
  students:{title:'Students',columns:[{key:'id',label:'ID'},{key:'name',label:'Name'},{key:'email',label:'Email'},{key:'class_name',label:'Class'}],fields:[['name','Student name'],['email','Email'],['class_name','Class (e.g. Grade 8-A)']]},
  teachers:{title:'Teachers',columns:[{key:'id',label:'ID'},{key:'name',label:'Name'},{key:'subject',label:'Subject'},{key:'email',label:'Email'}],fields:[['name','Teacher name'],['subject','Subject'],['email','Email']]},
  classes:{title:'Classes',columns:[{key:'id',label:'ID'},{key:'name',label:'Class'},{key:'teacher',label:'Teacher'},{key:'room',label:'Room'}],fields:[['name','Class name'],['teacher','Teacher'],['room','Room']]},
  attendance:{title:'Attendance',columns:[{key:'id',label:'ID'},{key:'student_name',label:'Student'},{key:'date',label:'Date'},{key:'status',label:'Status'}],fields:[['student_name','Student name'],['date','Date (YYYY-MM-DD)'],['status','Present / Absent / Late']]},
  assignments:{title:'Assignments',columns:[{key:'id',label:'ID'},{key:'title',label:'Title'},{key:'class_name',label:'Class'},{key:'due_date',label:'Due date'},{key:'status',label:'Status'}],fields:[['title','Assignment title'],['class_name','Class'],['due_date','Due date (YYYY-MM-DD)'],['status','Open / Closed']]}
};
const empty = { students:[], teachers:[], classes:[], attendance:[], assignments:[], source:'demo' };
export default function Dashboard() {
  const [data,setData]=useState(empty);
  const [section,setSection]=useState('overview');
  const [search,setSearch]=useState('');
  const [form,setForm]=useState({});
  const [message,setMessage]=useState('Loading classroom data…');
  async function load(){ try{ const r=await fetch('/api/dashboard',{cache:'no-store'}); const j=await r.json(); setData(j); setMessage(''); }catch{ setMessage('Could not load data. Please refresh.'); } }
  useEffect(()=>{ load(); },[]);
  const present=data.attendance.filter(a=>String(a.status).toLowerCase()==='present').length;
  const rate=data.attendance.length?Math.round(present/data.attendance.length*100):0;
  const rows=useMemo(()=>{ if(section==='overview') return []; return (data[section]||[]).filter(r=>JSON.stringify(r).toLowerCase().includes(search.toLowerCase())); },[data,section,search]);
  async function submit(e){ e.preventDefault(); const r=await fetch('/api/dashboard',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({entity:section,values:form})}); const j=await r.json(); if(!r.ok){setMessage(j.error||'Could not save record.');return;} setForm({}); setMessage('Record added successfully.'); load(); }
  async function remove(id){ if(!confirm('Delete this record?')) return; await fetch('/api/dashboard?entity='+section+'&id='+id,{method:'DELETE'}); setMessage('Record deleted.'); load(); }
  return (<main className="shell"><Sidebar section={section} setSection={(s)=>{setSection(s);setForm({});setSearch('');}} source={data.source} />
    <section className="content"><header className="topbar"><div><p className="eyebrow">Next.js · React · Node.js · MySQL</p><h1>{section==='overview'?'Classroom overview':config[section].title}</h1><p>Manage your school records from one secure admin dashboard.</p></div><span className="badge">Admin</span></header>
    {message && <div className="notice">{message}</div>}
    <div className="stats">
      <StatCard icon="🎓" label="Students" value={data.students.length} note="Enrolled learners" />
      <StatCard icon="👩‍🏫" label="Teachers" value={data.teachers.length} note="Teaching staff" />
      <StatCard icon="🏫" label="Classes" value={data.classes.length} note="Active classrooms" />
      <StatCard icon="✅" label="Attendance" value={rate+'%'} note={present+' present records'} />
      <StatCard icon="📚" label="Assignments" value={data.assignments.length} note="Homework tasks" />
    </div>
    {section==='overview' ? (<div className="grid-two">
      <section className="card"><h2>Recent assignments</h2>{data.assignments.slice(0,5).map(a=><div className="list-row" key={a.id}><span><strong>{a.title}</strong><small>{a.class_name}</small></span><em>{a.status}</em></div>)}</section>
      <section className="card"><h2>Today at a glance</h2><div className="list-row"><span>Attendance rate</span><strong>{rate}%</strong></div><div className="list-row"><span>Database</span><strong>{data.source==='mysql'?'MySQL':'Demo mode'}</strong></div><div className="list-row"><span>Open assignments</span><strong>{data.assignments.filter(a=>String(a.status).toLowerCase()==='open').length}</strong></div><p className="muted">Use the sidebar to add, search and delete students, teachers, classes, attendance and assignments.</p></section>
    </div>) : (<>
      <section className="card form-card"><h2>Add record</h2><form onSubmit={submit} className="form">
        {config[section].fields.map(([name,label])=><label key={name}>{label}<input required value={form[name]||''} onChange={e=>setForm({...form,[name]:e.target.value})} placeholder={label} /></label>)}
        <button className="primary" type="submit">Add record</button></form></section>
      <div className="search"><input value={search} onChange={e=>setSearch(e.target.value)} placeholder={'Search '+config[section].title.toLowerCase()+'…'} /></div>
      <DataTable title={config[section].title} columns={config[section].columns} rows={rows} onDelete={remove} />
    </>)}
    <footer>Classroom Admin Dashboard · Built with Next.js, React, Node.js and MySQL</footer></section></main>);
}
'''
files['lib/db.js'] = r'''
import mysql from 'mysql2/promise';
let pool;
export function hasDatabase(){ return Boolean(process.env.DATABASE_URL || process.env.MYSQL_HOST); }
export function getPool(){
  if(pool) return pool;
  const ssl = process.env.MYSQL_SSL==='true' ? { rejectUnauthorized:false } : undefined;
  if(process.env.DATABASE_URL){
    const url = new URL(process.env.DATABASE_URL);
    pool = mysql.createPool({ host:url.hostname, port:Number(url.port||3306), user:decodeURIComponent(url.username), password:decodeURIComponent(url.password), database:url.pathname.replace('/',''), ssl, waitForConnections:true, connectionLimit:5 });
  } else {
    pool = mysql.createPool({ host:process.env.MYSQL_HOST, port:Number(process.env.MYSQL_PORT||3306), user:process.env.MYSQL_USER, password:process.env.MYSQL_PASSWORD, database:process.env.MYSQL_DATABASE, ssl, waitForConnections:true, connectionLimit:5 });
  }
  return pool;
}
'''
files['lib/repository.js'] = r'''
import { getPool, hasDatabase } from './db';
export const entities = {
  students:['name','email','class_name'], teachers:['name','subject','email'],
  classes:['name','teacher','room'], attendance:['student_name','date','status'],
  assignments:['title','class_name','due_date','status']
};
const seed = {
  students:[{id:1,name:'Ayesha Rahman',email:'ayesha@example.com',class_name:'Grade 8-A'},{id:2,name:'Tanvir Hasan',email:'tanvir@example.com',class_name:'Grade 8-A'},{id:3,name:'Maya Chowdhury',email:'maya@example.com',class_name:'Grade 9-B'}],
  teachers:[{id:1,name:'Sarah Islam',subject:'Mathematics',email:'sarah@example.com'},{id:2,name:'David Karim',subject:'English',email:'david@example.com'}],
  classes:[{id:1,name:'Grade 8-A',teacher:'Sarah Islam',room:'Room 201'},{id:2,name:'Grade 9-B',teacher:'David Karim',room:'Room 305'}],
  attendance:[{id:1,student_name:'Ayesha Rahman',date:'2026-12-27',status:'Present'},{id:2,student_name:'Tanvir Hasan',date:'2026-12-27',status:'Present'},{id:3,student_name:'Maya Chowdhury',date:'2026-12-27',status:'Late'}],
  assignments:[{id:1,title:'Algebra worksheet',class_name:'Grade 8-A',due_date:'2026-12-30',status:'Open'},{id:2,title:'Essay: My hometown',class_name:'Grade 9-B',due_date:'2027-01-03',status:'Open'}]
};
if(!globalThis.__classroomDemo) globalThis.__classroomDemo = structuredClone(seed);
export async function getDashboard(){
  if(!hasDatabase()) return { ...globalThis.__classroomDemo, source:'demo' };
  const pool=getPool(); const result={source:'mysql'};
  for(const table of Object.keys(entities)){
    const [rows]=await pool.query('SELECT * FROM `'+table+'` ORDER BY id DESC');
    result[table]=rows.map(r=>({ ...r, date:r.date?String(r.date).slice(0,10):r.date, due_date:r.due_date?String(r.due_date).slice(0,10):r.due_date }));
  }
  return result;
}
export async function createRecord(entity, values){
  const columns=entities[entity]; if(!columns) throw new Error('Unknown record type.');
  const clean=columns.map(c=>String(values?.[c]||'').trim());
  if(clean.some(v=>!v)) throw new Error('All fields are required.');
  if(!hasDatabase()){ const rows=globalThis.__classroomDemo[entity]; const row={id:Math.max(0,...rows.map(r=>r.id))+1}; columns.forEach((c,i)=>row[c]=clean[i]); rows.unshift(row); return row; }
  const placeholders=columns.map(()=>'?').join(',');
  const [result]=await getPool().execute('INSERT INTO `'+entity+'` ('+columns.join(',')+') VALUES ('+placeholders+')',clean);
  return { id:result.insertId };
}
export async function deleteRecord(entity,id){
  if(!entities[entity]) throw new Error('Unknown record type.');
  if(!hasDatabase()){ globalThis.__classroomDemo[entity]=globalThis.__classroomDemo[entity].filter(r=>r.id!==Number(id)); return; }
  await getPool().execute('DELETE FROM `'+entity+'` WHERE id=?',[Number(id)]);
}
'''
files['app/api/dashboard/route.js'] = r'''
import { NextResponse } from 'next/server';
import { createRecord, deleteRecord, getDashboard } from '@/lib/repository';
export const dynamic='force-dynamic';
export async function GET(){ try{ return NextResponse.json(await getDashboard()); }catch(e){ return NextResponse.json({error:'Database error: '+e.message},{status:500}); } }
export async function POST(request){ try{ const body=await request.json(); return NextResponse.json(await createRecord(body.entity,body.values),{status:201}); }catch(e){ return NextResponse.json({error:e.message},{status:400}); } }
export async function DELETE(request){ try{ const url=new URL(request.url); await deleteRecord(url.searchParams.get('entity'),url.searchParams.get('id')); return NextResponse.json({ok:true}); }catch(e){ return NextResponse.json({error:e.message},{status:400}); } }
'''
files['app/api/health/route.js'] = r'''
import { NextResponse } from 'next/server';
import { hasDatabase } from '@/lib/db';
export function GET(){ return NextResponse.json({ status:'ok', database:hasDatabase()?'mysql-configured':'demo', time:new Date().toISOString() }); }
'''
files['database/schema.sql'] = r'''
CREATE DATABASE IF NOT EXISTS classroom;
USE classroom;
CREATE TABLE IF NOT EXISTS students (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(120) NOT NULL, email VARCHAR(160) NOT NULL UNIQUE, class_name VARCHAR(80) NOT NULL, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS teachers (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(120) NOT NULL, subject VARCHAR(100) NOT NULL, email VARCHAR(160) NOT NULL UNIQUE, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS classes (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(80) NOT NULL, teacher VARCHAR(120) NOT NULL, room VARCHAR(80) NOT NULL, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS attendance (id INT AUTO_INCREMENT PRIMARY KEY, student_name VARCHAR(120) NOT NULL, date DATE NOT NULL, status ENUM('Present','Absent','Late') NOT NULL, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS assignments (id INT AUTO_INCREMENT PRIMARY KEY, title VARCHAR(180) NOT NULL, class_name VARCHAR(80) NOT NULL, due_date DATE NOT NULL, status ENUM('Open','Closed') NOT NULL DEFAULT 'Open', created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);
INSERT IGNORE INTO students (name,email,class_name) VALUES ('Ayesha Rahman','ayesha@example.com','Grade 8-A'),('Tanvir Hasan','tanvir@example.com','Grade 8-A');
INSERT IGNORE INTO teachers (name,subject,email) VALUES ('Sarah Islam','Mathematics','sarah@example.com');
INSERT INTO classes (name,teacher,room) VALUES ('Grade 8-A','Sarah Islam','Room 201');
INSERT INTO attendance (student_name,date,status) VALUES ('Ayesha Rahman',CURDATE(),'Present');
INSERT INTO assignments (title,class_name,due_date,status) VALUES ('Algebra worksheet','Grade 8-A',DATE_ADD(CURDATE(),INTERVAL 3 DAY),'Open');
'''
files['render.yaml'] = r'''
services:
  - type: web
    name: classroom-admin-dashboard
    runtime: node
    plan: free
    buildCommand: npm install && npm run build
    startCommand: npm start
    healthCheckPath: /api/health
    envVars:
      - key: NODE_VERSION
        value: "20"
      - key: DATABASE_URL
        sync: false
      - key: MYSQL_SSL
        value: "true"
'''
files['app/globals.css'] = r'''
*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#f3f5fb;color:#172033}
.shell{display:grid;grid-template-columns:270px 1fr;min-height:100vh}.sidebar{background:linear-gradient(180deg,#17153a,#312e81);color:#fff;padding:28px 20px;position:sticky;top:0;height:100vh;display:flex;flex-direction:column;gap:28px}
.brand{display:flex;gap:12px;align-items:center}.brand strong{font-size:22px;display:block}.brand small{color:#c7d2fe}.logo{background:#fff;border-radius:14px;padding:10px;font-size:24px}
nav{display:grid;gap:8px}.nav{border:0;background:transparent;color:#e0e7ff;text-align:left;padding:13px 14px;border-radius:12px;cursor:pointer;font-size:16px}.nav:hover,.nav.active{background:rgba(255,255,255,.16);color:#fff}
.db-status{margin-top:auto;background:rgba(255,255,255,.12);padding:14px;border-radius:14px;font-size:14px}.db-status small{display:block;color:#c7d2fe;margin-top:5px}.dot{display:inline-block;width:9px;height:9px;border-radius:50%;background:#34d399;margin-right:8px}
.content{padding:34px;max-width:1440px;width:100%;margin:auto}.topbar{display:flex;justify-content:space-between;gap:20px;align-items:start}.topbar h1{font-size:40px;margin:4px 0}.topbar p{color:#64748b;margin:0}.eyebrow{color:#4f46e5!important;font-weight:700;text-transform:uppercase;letter-spacing:.08em;font-size:12px}.badge{background:#4f46e5;color:#fff;padding:9px 16px;border-radius:999px;font-weight:700}
.notice{background:#eef2ff;border:1px solid #c7d2fe;color:#3730a3;padding:13px 16px;border-radius:12px;margin:20px 0}.stats{display:grid;grid-template-columns:repeat(5,1fr);gap:16px;margin:26px 0}.card{background:#fff;border:1px solid #e5e7eb;border-radius:18px;padding:22px;box-shadow:0 8px 24px rgba(15,23,42,.05)}
.stat{display:flex;gap:14px;align-items:center}.stat-icon{background:#eef2ff;border-radius:14px;padding:12px;font-size:24px}.stat small{color:#64748b}.stat strong{display:block;font-size:30px}.stat p{margin:0;color:#94a3b8;font-size:13px}
.grid-two{display:grid;grid-template-columns:1fr 1fr;gap:18px}.list-row{display:flex;justify-content:space-between;gap:16px;padding:14px 0;border-bottom:1px solid #eef2f7}.list-row small{display:block;color:#64748b;margin-top:3px}.list-row em{color:#059669;font-style:normal;font-weight:700}.muted{color:#64748b;line-height:1.6}
.form{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:14px;align-items:end}.form label{font-size:14px;font-weight:600;color:#475569}input{width:100%;margin-top:7px;padding:12px 13px;border:1px solid #cbd5e1;border-radius:11px;font-size:15px;background:#fff}input:focus{outline:2px solid #a5b4fc;border-color:#6366f1}
.primary{border:0;background:#4f46e5;color:#fff;padding:13px 18px;border-radius:11px;font-weight:700;cursor:pointer}.primary:hover{background:#4338ca}.search{margin:18px 0}.search input{margin:0}
.card-head{display:flex;justify-content:space-between;align-items:center}.card-head span{color:#64748b}.table-wrap{overflow:auto}table{width:100%;border-collapse:collapse}th,td{padding:14px 10px;text-align:left;border-bottom:1px solid #eef2f7}th{color:#64748b;font-size:13px;text-transform:uppercase;letter-spacing:.04em}.delete{border:0;background:#fef2f2;color:#dc2626;padding:8px 11px;border-radius:9px;cursor:pointer;font-weight:700}.empty{text-align:center;color:#94a3b8}footer{color:#94a3b8;text-align:center;padding:28px}
@media(max-width:1000px){.stats{grid-template-columns:repeat(2,1fr)}.grid-two{grid-template-columns:1fr}}
@media(max-width:700px){.shell{grid-template-columns:1fr}.sidebar{position:static;height:auto}.content{padding:20px}.topbar h1{font-size:30px}.stats{grid-template-columns:1fr}}
'''
files['README.md'] = r'''
# Classroom Admin Dashboard

A full-stack classroom management project built with **Next.js, React, Node.js and MySQL**. It includes an admin dashboard for students, teachers, classes, attendance and assignments, with search, add-record forms and delete actions.

## Features
- Admin overview with live totals and attendance rate
- Student, teacher and class management
- Attendance tracking (Present, Absent, Late)
- Assignment management with due dates and status
- Next.js App Router API routes (`/api/dashboard`, `/api/health`)
- MySQL connection pool using `mysql2`
- Demo mode with seed data when no database is configured
- Custom favicon (`app/icon.svg`) and responsive React components

## Project structure
- `app/` — Next.js pages, layout, styles and API routes
- `components/` — Sidebar, StatCard, DataTable and Dashboard components
- `lib/` — MySQL pool and repository/data layer
- `database/schema.sql` — MySQL tables and seed data
- `render.yaml` — Render free web service blueprint

## Run locally
Run `npm install`, copy `.env.example` to `.env.local`, then run `npm run dev` and open http://localhost:3000. Without database variables the app runs in demo mode.

## MySQL setup
Create a MySQL database, run `database/schema.sql`, then set either `DATABASE_URL` or the `MYSQL_*` variables from `.env.example`. Set `MYSQL_SSL=true` for hosted MySQL providers that require TLS.

## Deploy on Render (free)
1. In Render, create a **Web Service** from this private GitHub repository (or use the included `render.yaml` Blueprint).
2. Runtime: Node. Plan: Free.
3. Build command: `npm install && npm run build`
4. Start command: `npm start`
5. Add `DATABASE_URL` for your hosted MySQL database and `MYSQL_SSL=true` if required.

Render does not provide managed MySQL, so use an external hosted MySQL database and connect it with `DATABASE_URL`. The free Render web service may sleep when inactive.
'''
for path, content in files.items():
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, 'w', encoding='utf-8') as handle:
        handle.write(content.strip() + '\n')
print('Generated', len(files), 'files')
