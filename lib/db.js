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
