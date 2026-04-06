from src.services.search_service import search_stocks, seed_opensearch_index


def handle_search(query: str) -> list[dict[str, str]]:
    return search_stocks(query)


def handle_seed_search() -> dict[str, object]:
    return seed_opensearch_index()
