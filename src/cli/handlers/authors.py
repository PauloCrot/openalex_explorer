import os
from src.api.client import OpenAlexClient
from src.cli.utils import execute_entity_query, prompt_input
from src.config import OUTPUT_DIR
from src.filters.authors import (
    filter_authors_by_country,
    filter_authors_by_institution,
)
from src.parsers.author import parse_author_summary


def handle_authors(client: OpenAlexClient) -> None:
    mode = prompt_input("Buscar autores por (1) Pais ou (2) ID da Instituicao? [padrao: 1]: ")
    if mode is None:
        return

    hist_ans = prompt_input("Considerar historico completo de afiliacoes? (s/n) [padrao: n]: ")
    if hist_ans is None:
        return
    historical = hist_ans.lower() == "s"

    limit_str = prompt_input("Quantidade limite de autores (padrao 10): ")
    if limit_str is None:
        return
    limit = int(limit_str) if limit_str.isdigit() else 10

    if mode == "2":
        inst_id = prompt_input("Digite o ID OpenAlex da instituicao (ex: I88273585): ")
        if not inst_id:
            return
        clean_id = inst_id.strip().split("/")[-1].upper()
        filename = os.path.join(OUTPUT_DIR, "authors", f"autores_inst_{clean_id.lower()}.csv")
        execute_entity_query(
            fetch_fn=lambda: filter_authors_by_institution(client, clean_id, limit=limit, historical=historical),
            parser_fn=parse_author_summary,
            output_csv=filename,
        )
    else:
        country = prompt_input("Digite a sigla do pais (ex: BR): ")
        if not country:
            return
        country = country.upper()
        filename = os.path.join(OUTPUT_DIR, "authors", f"autores_pais_{country.lower()}.csv")
        execute_entity_query(
            fetch_fn=lambda: filter_authors_by_country(client, country, limit=limit, historical=historical),
            parser_fn=parse_author_summary,
            output_csv=filename,
        )