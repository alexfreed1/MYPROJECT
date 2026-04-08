# Thikattil Attendance System - FastAPI + PostgreSQL + HTML UI

Fully functional attendance management system for admins, lecturers (trainers), students.

## Features
- JWT Auth (admin/trainer/student login)
- CRUD: Departments, Classes, Students, Trainers, Units, ClassUnits
- Attendance submit/view by lecturer
- Student view attendance
- HTML UI with Tailwind + vanilla JS/Axios
- Async SQLAlchemy PostgreSQL
- Alembic migrations
- Render/Docker deploy ready

## Local Development

1. **Start services:**
   ```
   docker-compose up -d
   ```

2. **(Optional) Run migrations in container:**
   ```
   docker-compose exec api alembic upgrade head
   ```

3. **Seed data (optional, create seed_data.py):**
   - Admin: username `admin`, pass `admin123`

4. **Access:**
   - UI: http://localhost:8000
   - API Docs: http://localhost:8000/docs
   - Health: http://localhost:8000/health

## Deploy to Render

1. Push to GitHub repo.
2. New Web Service on Render, connect repo.
3. Auto-detects render.yaml: provisions PG DB, runs pip/alembic/uvicorn.
4. Done! Check logs for migrations.

## API Endpoints

- Auth: POST /api/v1/auth/login/admin etc
- Admin: GET/POST /api/v1/admin/{students|trainers|...}
- Lecturer: POST /api/v1/lecturer/attendance
- Student: GET /api/v1/student/my-attendance

## Structure
```
app/
├── main.py          # FastAPI app + UI routes
├── core/            # config, db, security
├── models/          # SQLAlchemy entities
├── schemas/         # Pydantic
├── routers/         # API endpoints
├── templates/       # Jinja2 HTML
└── static/assets/   # Logo
```

Ready to deploy! 🚀
