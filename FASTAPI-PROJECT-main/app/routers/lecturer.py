from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from datetime import date
from app.core.database import get_db
from app.core.security import verify_token
from app.models.entities import Trainer, ClassUnit, Attendance
from app.schemas.entities import (
    AttendanceCreate, Attendance, ClassUnit, Student
)

router = APIRouter()

# Temp no auth
# @router.get('/my-class-units')
# async def get_my_class_units(token: str = Header(None), db: AsyncSession = Depends(get_db)):

@router.get('/class-units', response_model=List[ClassUnit])
async def get_class_units(db: AsyncSession = Depends(get_db)):
    stmt = select(ClassUnit)
    result = await db.execute(stmt)
    return result.scalars().all()

@router.post('/attendance', response_model=Attendance)
async def submit_attendance(att: AttendanceCreate, db: AsyncSession = Depends(get_db)):
    db_att = Attendance(**att.dict())
    db.add(db_att)
    await db.commit()
    await db.refresh(db_att)
    return db_att

@router.get('/attendance', response_model=List[Attendance])
async def get_attendance(class_unit_id: int, date: date, db: AsyncSession = Depends(get_db)):
    stmt = select(Attendance).where(
        Attendance.trainer_id == Trainer.id,  # Temp
        Attendance.attendance_date == date
    )
    result = await db.execute(stmt)
    return result.scalars().all()

@router.get("/")
async def lecturer_root():
    return {"message": "Lecturer - submit/view attendance ready"}
