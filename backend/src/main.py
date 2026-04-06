from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from strawberry.fastapi import GraphQLRouter

from src.api.graphql.schema import schema
from src.api.funds import router as funds_router
from src.api.live_market import router as live_market_router
from src.api.market_data import router as market_data_router
from src.api.orders import router as orders_router
from src.api.risk import router as risk_router
from src.api.search import router as search_router
from src.api.users import router as users_router
from src.api.watchlists import router as watchlists_router
from src.api.webhooks import router as webhooks_router
from src.core.config import get_settings
from src.db.database import Base, engine
from src.services import order_service, user_service, watchlist_service  # noqa: F401

settings = get_settings()
app = FastAPI(title=settings.app_name, version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(users_router, prefix="/api")
app.include_router(watchlists_router, prefix="/api")
app.include_router(market_data_router, prefix="/api")
app.include_router(live_market_router, prefix="/api")
app.include_router(funds_router, prefix="/api")
app.include_router(orders_router, prefix="/api")
app.include_router(search_router, prefix="/api")
app.include_router(webhooks_router, prefix="/api")
app.include_router(risk_router, prefix="/api")
app.include_router(GraphQLRouter(schema), prefix="/graphql")


@app.get("/")
async def healthcheck() -> dict[str, str]:
    return {"message": f"{settings.app_name} is running"}
