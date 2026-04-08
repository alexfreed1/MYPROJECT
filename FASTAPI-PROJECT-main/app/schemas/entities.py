from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import date
from enum import Enum

class LessonEnum(str, Enum):
    L1 = "L1"
    L2 = "L2"
    L3 = "L3"
    L4 = "L4"

class StatusEnum(str, Enum):
    PRESENT = "present"
    ABSENT = "absent"

# Base
class DepartmentBase(BaseModel):
    name: str = Field(..., max_length=100)

class DepartmentCreate(DepartmentBase):
    pass

class Department(DepartmentBase):
    id: int
    
    class Config:
        from_attributes = True

class ClassBase(BaseModel):
    name: str = Field(..., max_length=100)
    department_id: int

class ClassCreate(ClassBase):
    pass

class Class(ClassBase):
    id: int
    
    class Config:
        from_attributes = True

class StudentBase(BaseModel):
    admission_number: str = Field(..., max_length=50)
    full_name: str = Field(..., max_length=200)
    email: Optional[str] = Field(None, max_length=255)
    password: str  # Will be hashed

class StudentCreate(StudentBase):
    class_id: int

class Student(StudentBase):
    id: int
    class_id: int
    
    class Config:
        from_attributes = True

class UnitBase(BaseModel):
    code: str = Field(..., max_length=50)
    name: str = Field(..., max_length=200)

class UnitCreate(UnitBase):
    pass

class Unit(UnitBase):
    id: int
    
    class Config:
        from_attributes = True

class TrainerBase(BaseModel):
    name: str = Field(..., max_length=200)
    username: str = Field(..., max_length=100)
    password: str
    department_id: Optional[int]

class TrainerCreate(TrainerBase):
    pass

class Trainer(TrainerBase):
    id: int
    
    class Config:
        from_attributes = True

class ClassUnitBase(BaseModel):
    class_id: int
    unit_id: int
    trainer_id: int

class ClassUnitCreate(ClassUnitBase):
    pass

class ClassUnit(ClassUnitBase):
    id: int
    
    class Config:
        from_attributes = True

class AttendanceBase(BaseModel):
    student_id: int
    unit_id: int
    trainer_id: int
    lesson: LessonEnum
    week: int = Field(..., ge=1, le=52)
    attendance_date: date
    status: StatusEnum

class AttendanceCreate(AttendanceBase):
    pass

class Attendance(AttendanceBase):
    id: int
    created_at: date
    
    class Config:
        from_attributes = True

class AdminBase(BaseModel):
    username: str = Field(..., max_length=100)
    password: str

class AdminCreate(AdminBase):
    pass

class Admin(AdminBase):
    id: int
    
    class Config:
        from_attributes = True
