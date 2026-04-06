from fastapi import APIRouter, Query

from src.handlers.search import handle_search, handle_seed_search

router = APIRouter(prefix="/search", tags=["search"])


@router.get("")
async def search(q: str = Query(..., min_length=1)) -> list[dict[str, str]]:
    return handle_search(q)


@router.post("/seed")
async def seed_index() -> dict[str, object]:
    return handle_seed_search()
