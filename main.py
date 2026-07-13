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

# 1. رابط لجلب جميع المستخدمين في القالب الموحد (Response Wrapper)
@app.get("/users")
def get_users(db: Session = Depends(get_db)):
    # 1. بنجيب الداتا من الداتابيز
    all_users = db.query(models.User).all() 
    
    # 2. بنرجع الـ 3 حاجات اللي أنت طالبهم بالملي
    return {
        "message": "Success",
        "data": all_users,
        "statusCode": 200
    }

# 2. رابط لإضافة مستخدم جديد لجدولك مع إرجاع الاستجابة الثلاثية
@app.post("/users/")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="الإيميل ده مسجل بالفعل!")
    
    # إنشاء اليوزر الجديد بنفس أعمدة جدولك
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
    
    # هنا خلينا حتى الـ POST ترجع الـ 3 حاجات اللي اتفقت معاك عليهم بالملي
    return {
        "message": "Success",
        "data": [new_user], # حطيناه جوه لستة عشان يبقى متناسق
        "statusCode": 200
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)