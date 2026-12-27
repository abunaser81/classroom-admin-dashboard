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

CREATE TABLE IF NOT EXISTS users (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(120) NOT NULL, email VARCHAR(160) NOT NULL UNIQUE, password_hash VARCHAR(255) NOT NULL, role VARCHAR(30) NOT NULL DEFAULT 'admin', created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);
