from sqlalchemy import ForeignKey, String, select
from sqlalchemy.orm import Mapped, Session, mapped_column, relationship, selectinload

from src.db.database import Base
from src.schemas.watchlist import WatchlistAddStock, WatchlistCreate


class Watchlist(Base):
    __tablename__ = "watchlists"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(120), unique=True, index=True)
    stocks: Mapped[list["WatchlistStock"]] = relationship(
        back_populates="watchlist",
        cascade="all, delete-orphan",
    )


class WatchlistStock(Base):
    __tablename__ = "watchlist_stocks"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    symbol: Mapped[str] = mapped_column(String(40), index=True)
    watchlist_id: Mapped[int] = mapped_column(ForeignKey("watchlists.id", ondelete="CASCADE"))
    watchlist: Mapped["Watchlist"] = relationship(back_populates="stocks")


def list_watchlists(db: Session) -> list[Watchlist]:
    return db.execute(
        select(Watchlist).options(selectinload(Watchlist.stocks)).order_by(Watchlist.id.asc())
    ).scalars().all()


def create_watchlist(db: Session, payload: WatchlistCreate) -> Watchlist:
    existing = db.execute(
        select(Watchlist).options(selectinload(Watchlist.stocks)).where(Watchlist.title == payload.title)
    ).scalar_one_or_none()
    if existing:
        return existing

    watchlist = Watchlist(title=payload.title)
    db.add(watchlist)
    db.commit()
    db.refresh(watchlist)
    return watchlist


def add_stock_to_watchlist(db: Session, payload: WatchlistAddStock) -> Watchlist | None:
    watchlist = db.execute(
        select(Watchlist).options(selectinload(Watchlist.stocks)).where(Watchlist.title == payload.watchlist)
    ).scalar_one_or_none()
    if watchlist is None:
        return None

    watchlist.stocks.append(WatchlistStock(symbol=payload.stock))
    db.commit()
    db.refresh(watchlist)
    return watchlist
