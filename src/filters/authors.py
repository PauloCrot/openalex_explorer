from typing import Dict, Any
from src.api.client import OpenAlexClient

def filter_authors_by_institution(client: OpenAlexClient, institution_id: str, limit: int = 10, historical: bool = False) -> Dict[str, Any]:
    """Busca autores vinculados a uma instituição (última afiliação conhecida ou histórico completo)."""
    clean_id = institution_id.strip().split("/")[-1].upper()
    filter_key = "affiliations.institution.id" if historical else "last_known_institutions.id"
    params = {
        "filter": f"{filter_key}:{clean_id}",
        "per_page": limit,
        "select": "id,orcid,display_name,last_known_institutions,works_count,cited_by_count,summary_stats,topics"
    }
    return client.get("authors", params=params)

def filter_authors_by_country(client: OpenAlexClient, country_code: str, limit: int = 10, historical: bool = False) -> Dict[str, Any]:
    """Busca autores com afiliação no país especificado."""
    filter_key = "affiliations.institution.country_code" if historical else "last_known_institutions.country_code"
    params = {
        "filter": f"{filter_key}:{country_code.upper()}",
        "per_page": limit,
        "select": "id,orcid,display_name,last_known_institutions,works_count,cited_by_count,summary_stats,topics"
    }
    return client.get("authors", params=params)

def filter_authors_by_topic(client: OpenAlexClient, topic_id: str, country_code: str = "BR", limit: int = 10) -> Dict[str, Any]:
    """Busca autores de um país que pesquisam um tópico específico."""
    params = {
        "filter": f"topics.id:{topic_id},last_known_institutions.country_code:{country_code.upper()}",
        "per_page": limit,
        "select": "id,orcid,display_name,last_known_institutions,works_count,cited_by_count,summary_stats,topics"
    }
    return client.get("authors", params=params)