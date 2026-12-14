import os
from src.api.client import OpenAlexClient
from src.cli.utils import execute_entity_query, prompt_input
from src.config import OUTPUT_DIR
from src.filters.institutions import filter_institutions_multiple_countries_or
from src.parsers.institution import parse_institution_summary


def handle_institutions(client: OpenAlexClient) -> None:
    paises_raw = prompt_input("Digite o(s) pais(es) separados por virgula (ex: BR ou BR, AR, CL): ")
    if not paises_raw:
        return

    countries = [p.strip().upper() for p in paises_raw.split(",") if p.strip()]
    if not countries:
        return

    limit_str = prompt_input("Quantidade limite de instituicoes (padrao 15): ")
    if limit_str is None:
        return
    limit = int(limit_str) if limit_str.isdigit() else 15

    tag = "_".join([c.lower() for c in countries])
    filename = os.path.join(OUTPUT_DIR, "institutions", f"instituicoes_{tag}.csv")

    execute_entity_query(
        fetch_fn=lambda: filter_institutions_multiple_countries_or(client, countries, limit=limit),
        parser_fn=parse_institution_summary,
        output_csv=filename,
    )