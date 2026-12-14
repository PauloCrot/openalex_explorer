from typing import Any, Callable, Dict, Optional
from src.etl.load import DataLoader
from src.etl.pipeline import LatAmResearchPipeline


def prompt_input(message: str) -> Optional[str]:
    """Solicita a entrada do usuario e permite cancelamento."""
    user_val = input(message).strip()
    if user_val.lower() in ["c", "cancelar"]:
        return None
    return user_val


def execute_pipeline_safely(pipeline: LatAmResearchPipeline, **kwargs):
    """Envolve a execucao do pipeline de Works em um bloco try/except seguro."""
    try:
        pipeline.run(**kwargs)
    except Exception as err:
        print("\n[ERRO NA CONSULTA] Nao foi possivel concluir a requisicao.")
        print(f"Detalhe: {err}")
        print("Dica: Verifique se as siglas dos paises estao corretas (ex: UY para Uruguai).\n")


def execute_entity_query(
    fetch_fn: Callable[[], Dict[str, Any]],
    parser_fn: Callable[[Dict[str, Any]], Dict[str, Any]],
    output_csv: str,
) -> None:
    """Executa filtro da API, normaliza registros com o parser e salva em CSV."""
    try:
        print("\n[API] Consultando OpenAlex...")
        raw_response = fetch_fn()
        results = raw_response.get("results", [])

        if not results:
            print("[AVISO] Nenhum registro encontrado para os parametros informados.")
            return

        clean_rows = [parser_fn(item) for item in results]
        DataLoader.save_to_csv(clean_rows, output_csv)
    except Exception as err:
        print("\n[ERRO NA CONSULTA] Falha ao processar entidade.")
        print(f"Detalhe: {err}\n")


def ask_randomize() -> Optional[bool]:
    ans = prompt_input("Deseja uma amostra aleatoria (s) ou os mais citados (n)? [padrao: s]: ")
    if ans is None:
        return None
    return ans.lower() != "n"