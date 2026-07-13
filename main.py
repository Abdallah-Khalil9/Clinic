from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

from database import get_db
import models
from database import engine
import schemas

app = FastAPI()

# السماح لتطبيق الفلاتر بالاتصال
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"status": "سيرفر FastAPI شغال وجاهز للاختبار مع Flutter!"}

# 1. رابط لجلب جميع المستخدمين من جدولك الحالي (عشان بتاع الفلاتر يعرضهم)
@app.get("/users/", response_model=List[schemas.UserResponse])
def get_all_users(db: Session = Depends(get_db)):
    users = db.query(models.User).all()
    return users

# 2. رابط لإضافة مستخدم جديد لجدولك
@app.post("/users/", response_model=schemas.UserResponse)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="الإيميل ده مسجل بالفعل!")
    
    new_user = models.User(
    full_name=user.full_name,
    email=user.email,
    password_hash=user.password_hash,
    phone=user.phone,
    role_id=user.role_id
)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)