from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.core.database import get_db
from app.models.entities import Student, Attendance
from app.schemas.entities import Student, Attendance

router = APIRouter()

@router.get('/my-attendance', response_model=List[Attendance])
async def get_my_attendance(admission_number: str, db: AsyncSession = Depends(get_db)):
    stmt = select(Student).where(Student.admission_number == admission_number)
    result_student = await db.execute(stmt)
    student = result_student.scalar_one_or_none()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    stmt_att = select(Attendance).where(Attendance.student_id == student.id)
    result_att = await db.execute(stmt_att)
    return result_att.scalars().all()

@router.get("/")
async def student_root():
    return {"message": "Student dashboard - view attendance ready"}
