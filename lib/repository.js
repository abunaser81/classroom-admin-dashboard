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
