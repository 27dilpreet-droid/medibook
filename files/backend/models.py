from sqlalchemy import Column, String, Integer, DateTime, JSON, Text
from database import Base
from datetime import datetime
import uuid

def gen_id():
    return str(uuid.uuid4())

class User(Base):
    __tablename__ = "users"
    id        = Column(String, primary_key=True, default=gen_id)
    name      = Column(String, nullable=False)
    email     = Column(String, unique=True, nullable=False, index=True)
    password  = Column(String, nullable=False)
    role      = Column(String, nullable=False)   # patient | doctor | admin
    phone     = Column(String)
    dob       = Column(String)
    gender    = Column(String)
    blood     = Column(String)
    spec      = Column(String)
    exp       = Column(String)
    fee       = Column(String)
    bio       = Column(Text)
    schedule  = Column(JSON)
    join_date = Column(DateTime, default=datetime.utcnow)

class Appointment(Base):
    __tablename__ = "appointments"
    id            = Column(String, primary_key=True, default=gen_id)
    patient_id    = Column(String, nullable=False)
    patient_email = Column(String, nullable=False)
    patient_name  = Column(String, nullable=False)
    doctor_id     = Column(String, nullable=False)
    doctor_name   = Column(String, nullable=False)
    doctor_spec   = Column(String)
    doctor_fee    = Column(String)
    date          = Column(String, nullable=False)
    time          = Column(String, nullable=False)
    reason        = Column(String, default="General Consultation")
    notes         = Column(Text)
    status        = Column(String, default="Confirmed")
    booked_at     = Column(DateTime, default=datetime.utcnow)

class Feedback(Base):
    __tablename__ = "feedback"
    id            = Column(String, primary_key=True, default=gen_id)
    doctor_id     = Column(String, nullable=False)
    doctor_name   = Column(String, nullable=False)
    patient_id    = Column(String, nullable=False)
    patient_email = Column(String, nullable=False)
    rating        = Column(Integer, nullable=False)
    review        = Column(Text)
    created_at    = Column(DateTime, default=datetime.utcnow)
