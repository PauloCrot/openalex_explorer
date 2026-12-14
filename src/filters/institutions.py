from typing import Any, Dict, List
from src.api.client import OpenAlexClient


def filter_institutions_by_country(client: OpenAlexClient, country_code: str, limit: int = 10) -> Dict[str, Any]:
    """Busca instituições sediadas no país especificado (ex: BR)."""
    params = {
        "filter": f"country_code:{country_code.upper()}",
        "per_page": limit,
        "select": "id,ror,display_name,country_code,type,geo,works_count,cited_by_count,summary_stats,topics,associated_institutions"
    }
    return client.get("institutions", params=params)


def filter_institutions_multiple_countries_or(client: OpenAlexClient, country_codes: List[str], limit: int = 10) -> Dict[str, Any]:
    """Busca instituições de qualquer um dos países da lista usando o operador OR."""
    codes_str = "|".join([c.upper() for c in country_codes])
    params = {
        "filter": f"country_code:{codes_str}",
        "per_page": limit,
        "select": "id,ror,display_name,country_code,type,geo,works_count,cited_by_count,summary_stats,topics,associated_institutions"
    }
    return client.get("institutions", params=params)