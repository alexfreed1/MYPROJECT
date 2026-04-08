from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.core.database import get_db
from app.core.security import get_password_hash
from app.models.entities import Department, Class, Student, Trainer, Unit, Admin
from app.schemas.entities import (
    DepartmentCreate, Department, ClassCreate, Class, 
    StudentCreate, Student, TrainerCreate, Trainer,
    UnitCreate, Unit
)

router = APIRouter()

@router.get('/departments', response_model=List[Department])
async def get_departments(db: AsyncSession = Depends(get_db)):

    stmt = select(Department)
    result = await db.execute(stmt)
    return result.scalars().all()

@router.post('/departments', response_model=Department)
async def create_department(dept: DepartmentCreate, db: AsyncSession = Depends(get_db)):
    db_dept = Department(**dept.dict())
    db.add(db_dept)
    await db.commit()
    await db.refresh(db_dept)
    return db_dept

@router.get('/classes', response_model=List[Class])
async def get_classes(db: AsyncSession = Depends(get_db)):
    stmt = select(Class)
    result = await db.execute(stmt)
    return result.scalars().all()

@router.post('/classes', response_model=Class)
async def create_class(cls: ClassCreate, db: AsyncSession = Depends(get_db)):
    db_class = Class(**cls.dict())
    db.add(db_class)
    await db.commit()
    await db.refresh(db_class)
    return db_class

@router.get('/students', response_model=List[Student])
async def get_students(db: AsyncSession = Depends(get_db)):
    stmt = select(Student)
    result = await db.execute(stmt)
    return result.scalars().all()

@router.post('/students', response_model=Student)
async def create_student(student: StudentCreate, db: AsyncSession = Depends(get_db)):
    student.password = get_password_hash(student.password)
    db_student = Student(**student.dict())
    db.add(db_student)
    await db.commit()
    await db.refresh(db_student)
    return db_student

@router.get('/trainers', response_model=List[Trainer])
async def get_trainers(db: AsyncSession = Depends(get_db)):
    stmt = select(Trainer)
    result = await db.execute(stmt)
    return result.scalars().all()

@router.post('/trainers', response_model=Trainer)
async def create_trainer(trainer: TrainerCreate, db: AsyncSession = Depends(get_db)):
    trainer.password = get_password_hash(trainer.password)
    db_trainer = Trainer(**trainer.dict())
    db.add(db_trainer)
    await db.commit()
    await db.refresh(db_trainer)
    return db_trainer

@router.get('/units', response_model=List[Unit])
async def get_units(db: AsyncSession = Depends(get_db)):
    stmt = select(Unit)
    result = await db.execute(stmt)
    return result.scalars().all()

@router.post('/units', response_model=Unit)
async def create_unit(unit: UnitCreate, db: AsyncSession = Depends(get_db)):
    db_unit = Unit(**unit.dict())
    db.add(db_unit)
    await db.commit()
    await db.refresh(db_unit)
    return db_unit

@router.get("/")
async def admin_root():
    return {"message": "Admin dashboard - CRUD ready"}
