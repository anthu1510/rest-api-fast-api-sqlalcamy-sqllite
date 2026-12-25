from fastapi.routing import APIRouter
from src.db import get_db
from sqlalchemy.orm import Session
from fastapi import Depends
from src.models.user_model import UserModal
from src.schemas.user_schema import UserCreate, UserResponse


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get("/", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db)):
    db_users = db.query(UserModal).all()
    return db_users


@router.get("/{id}", response_model=UserResponse)
def get_user_by_id(id: int, db: Session = Depends(get_db)):
    db_user = db.query(UserModal).where(UserModal.id == id).first()
    return db_user


@router.post("/", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = UserModal(**user.dict())
    db_user.password_hashed()
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
