from pydantic import BaseModel, EmailStr
from typing import Optional, Any
from datetime import datetime

class RegisterIn(BaseModel):
    name: str
    email: EmailStr
    password: str
    phone: Optional[str] = None
    dob: Optional[str] = None
    gender: Optional[str] = None
    blood: Optional[str] = None

class LoginIn(BaseModel):
    email: EmailStr
    password: str
    role: str

class UserUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    dob: Optional[str] = None
    gender: Optional[str] = None
    blood: Optional[str] = None
    spec: Optional[str] = None
    exp: Optional[str] = None
    fee: Optional[str] = None
    bio: Optional[str] = None
    schedule: Optional[Any] = None

class UserOut(BaseModel):
    id: str
    name: str
    email: str
    role: str
    phone: Optional[str] = None
    dob: Optional[str] = None
    gender: Optional[str] = None
    blood: Optional[str] = None
    spec: Optional[str] = None
    exp: Optional[str] = None
    fee: Optional[str] = None
    bio: Optional[str] = None
    schedule: Optional[Any] = None
    join_date: Optional[datetime] = None
    class Config:
        from_attributes = True

class AppointmentIn(BaseModel):
    doctor_id: str
    doctor_name: str
    doctor_spec: Optional[str] = None
    doctor_fee: Optional[str] = None
    date: str
    time: str
    reason: Optional[str] = "General Consultation"
    notes: Optional[str] = None

class AppointmentStatusIn(BaseModel):
    status: str

class AppointmentOut(BaseModel):
    id: str
    patient_id: str
    patient_email: str
    patient_name: str
    doctor_id: str
    doctor_name: str
    doctor_spec: Optional[str] = None
    doctor_fee: Optional[str] = None
    date: str
    time: str
    reason: Optional[str] = None
    notes: Optional[str] = None
    status: str
    booked_at: Optional[datetime] = None
    class Config:
        from_attributes = True

class DoctorIn(BaseModel):
    name: str
    email: EmailStr
    password: str
    phone: Optional[str] = None
    spec: Optional[str] = None

class FeedbackIn(BaseModel):
    doctor_id: str
    doctor_name: str
    rating: int
    review: Optional[str] = None
