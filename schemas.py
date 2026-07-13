from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# البيانات الأساسية اللي محتاجينها
class UserBase(BaseModel):
    full_name: str
    email: str
    phone: Optional[str] = None
    role_id: Optional[int] = None

# البيانات المطلوبة لما نيجي نكريت مستخدم جديد (بناخد الباسورد)
class UserCreate(UserBase):
    password_hash: str

# الشكل اللي هيرجع في الـ Response للـ Flutter (بنرجع معاه الـ ID ووقت الإنشاء)
class UserResponse(UserBase):
    id: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True