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
