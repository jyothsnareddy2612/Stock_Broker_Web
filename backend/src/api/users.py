from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.db.database import get_db
from src.handlers.users import handle_create_user, handle_list_users
from src.schemas.user import UserCreate

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/get")
async def get_users(db: Session = Depends(get_db)) -> list[dict[str, object]]:
    return handle_list_users(db)


@router.post("/add")
async def add_user(payload: UserCreate, db: Session = Depends(get_db)) -> dict[str, object]:
    return handle_create_user(db, payload)
