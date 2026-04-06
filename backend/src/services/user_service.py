from sqlalchemy import String, select
from sqlalchemy.orm import Mapped, Session, mapped_column

from src.db.database import Base
from src.schemas.user import UserCreate


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(120), unique=True, index=True)


def list_users(db: Session) -> list[User]:
    return db.execute(select(User).order_by(User.id.asc())).scalars().all()


def create_user(db: Session, payload: UserCreate) -> User:
    existing = db.execute(select(User).where(User.name == payload.name)).scalar_one_or_none()
    if existing:
        return existing

    user = User(name=payload.name)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
