'use client';
import { useEffect, useMemo, useState } from 'react';
import Sidebar from './Sidebar';
import DashboardHeader from './dashboard/DashboardHeader';
import DashboardOverview from './dashboard/DashboardOverview';
import DashboardRecords from './dashboard/DashboardRecords';
import DashboardStats from './dashboard/DashboardStats';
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
  return (
    <main className="shell">
      <Sidebar section={section} setSection={(value) => { setSection(value); setForm({}); setSearch(''); }} source={data.source} />
      <section className="content">
        <DashboardHeader section={section} config={config} />
        {message && <div className="notice">{message}</div>}
        <DashboardStats data={data} rate={rate} present={present} />
        {section === 'overview' ? (
          <DashboardOverview data={data} rate={rate} />
        ) : (
          <DashboardRecords
            config={config}
            section={section}
            form={form}
            setForm={setForm}
            submit={submit}
            search={search}
            setSearch={setSearch}
            rows={rows}
            remove={remove}
          />
        )}
        <footer>Classroom Admin Dashboard · Built with Next.js, React, Node.js and MySQL</footer>
      </section>
    </main>
  );
}
