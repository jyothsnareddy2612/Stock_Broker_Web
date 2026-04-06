from sqlalchemy.orm import Session

from src.schemas.user import UserCreate
from src.services.user_service import create_user, list_users


def handle_list_users(db: Session) -> list[dict[str, object]]:
    return [{"id": user.id, "name": user.name} for user in list_users(db)]


def handle_create_user(db: Session, payload: UserCreate) -> dict[str, object]:
    user = create_user(db, payload)
    return {"id": user.id, "name": user.name}
