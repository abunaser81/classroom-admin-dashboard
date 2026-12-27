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

## Authentication
The dashboard at `/dashboard` is protected by sign-up/login. Accounts are stored in the MySQL `users` table with scrypt-hashed passwords (never plain text). Sessions use a signed, HttpOnly cookie. Set `AUTH_SECRET` in production for a dedicated session secret.
