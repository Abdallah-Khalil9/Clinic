from sqlalchemy import Column, Integer, String, Text, Numeric, Date, Time, DateTime, ForeignKey
from sqlalchemy.sql import func
from database import Base

# 1. جدول الأدوار (Admin, Doctor, etc.)
class Role(Base):
    __tablename__ = "roles"
    
    id = Column(Integer, primary_key=True, index=True)
    role_name = Column(String(50), unique=True, nullable=False)

# 2. جدول التخصصات / أنواع الزيارات
class VisitType(Base):
    __tablename__ = "visit_types"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)

# 3. جدول الدكاترة
class Doctor(Base):
    __tablename__ = "doctors"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    section = Column(String(100), nullable=False)

# 4. جدول المرضى
class Patient(Base):
    __tablename__ = "patients"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    phone = Column(Numeric, nullable=True)
    age = Column(Integer, nullable=True)
    gender = Column(String(10), nullable=True)
    medical_history = Column(Text, nullable=True)

# 5. جدول المستخدمين (الموظفين/السيستم)
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    phone = Column(String(20), nullable=True)
    role_id = Column(Integer, ForeignKey("roles.id", ondelete="RESTRICT"), nullable=False)
    created_at = Column(DateTime, default=func.now())

# 6. جدول الحجوزات / الزيارات
class Visit(Base):
    __tablename__ = "visits"
    
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id", ondelete="CASCADE"), nullable=False)
    doctor_id = Column(Integer, ForeignKey("doctors.id", ondelete="CASCADE"), nullable=False)
    visit_date = Column(Date, nullable=False)
    visit_time = Column(Time, nullable=False)
    status = Column(String(20), default="pending")
    notes = Column(Text, nullable=True)
    visit_type_id = Column(Integer, ForeignKey("visit_types.id"), nullable=True)

# 7. جدول نتائج الكشف والروشتة
class Result(Base):
    __tablename__ = "results"
    
    id = Column(Integer, primary_key=True, index=True)
    visit_id = Column(Integer, ForeignKey("visits.id", ondelete="CASCADE"), nullable=False)
    diagnosis = Column(Text, nullable=False)
    medicines = Column(Text, nullable=True)
    created_at = Column(DateTime, default=func.now())