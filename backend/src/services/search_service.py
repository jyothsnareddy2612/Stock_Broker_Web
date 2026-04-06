from opensearchpy import helpers

from src.clients.opensearch_client import get_opensearch_client
from src.core.config import get_settings
from src.data.stocks_seed import seed_stocks


def search_stocks(query: str) -> list[dict[str, str]]:
    cleaned = query.strip()
    if not cleaned:
        return []

    settings = get_settings()
    try:
        client = get_opensearch_client()
        response = client.search(
            index=settings.opensearch_index,
            body={
                "size": 8,
                "query": {
                    "multi_match": {
                        "query": cleaned,
                        "fields": ["symbol^3", "name^2", "exchange"],
                        "fuzziness": "AUTO",
                    }
                },
            },
        )
        hits = response.get("hits", {}).get("hits", [])
        return [hit["_source"] for hit in hits]
    except Exception:
        lowered = cleaned.lower()
        return [
            stock
            for stock in seed_stocks
            if lowered in stock["symbol"].lower() or lowered in stock["name"].lower()
        ][:8]


def seed_opensearch_index() -> dict[str, object]:
    settings = get_settings()
    client = get_opensearch_client()

    if not client.indices.exists(index=settings.opensearch_index):
        client.indices.create(
            index=settings.opensearch_index,
            body={
                "mappings": {
                    "properties": {
                        "symbol": {"type": "text"},
                        "name": {"type": "text"},
                        "exchange": {"type": "keyword"},
                    }
                }
            },
        )

    actions = [
        {
            "_index": settings.opensearch_index,
            "_id": stock["symbol"],
            "_source": stock,
        }
        for stock in seed_stocks
    ]
    helpers.bulk(client, actions, refresh=True)
    return {"message": "OpenSearch index seeded", "count": len(actions), "index": settings.opensearch_index}
