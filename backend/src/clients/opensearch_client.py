from opensearchpy import OpenSearch

from src.core.config import get_settings


def get_opensearch_client() -> OpenSearch:
    settings = get_settings()
    return OpenSearch(hosts=[settings.opensearch_url])
