from src.analytics.volumetry import VolumetryService
from src.api.client import OpenAlexClient
from src.cli.handlers.authors import handle_authors
from src.cli.handlers.geo import handle_coauthorship, handle_country_list
from src.cli.handlers.info import show_latam_codes
from src.cli.handlers.institutions import handle_institutions
from src.cli.handlers.topic import handle_topic
from src.cli.handlers.volumetry import handle_volumetry_report
from src.config import EMAIL
from src.etl.pipeline import LatAmResearchPipeline


def show_menu():
    print("\n==============================================")
    print("   OPENALEX EXPLORER - PAINEL DE CONSULTAS    ")
    print("==============================================")
    print("1. [Works] Coautoria direta entre 2 paises (AND)")
    print("2. [Works] Consultar obras por lista de paises (OR)")
    print("3. [Works] Consultar obras por topico/area")
    print("4. [Authors] Consultar pesquisadores (Pais ou Instituicao)")
    print("5. [Institutions] Consultar instituicoes por pais(es)")
    print("6. [Analytics] Volumetria e Historico LatAm (2023-2026)")
    print("7. Listar codigos ISO dos paises da LatAm")
    print("0. Sair")
    print("==============================================")
    print("(digite 'c' ou 'cancelar' para voltar)")


def run_cli():
    client = OpenAlexClient(email=EMAIL)
    pipeline = LatAmResearchPipeline(email=EMAIL)
    volumetry_service = VolumetryService(email=EMAIL)

    while True:
        show_menu()
        option = input("Escolha uma opcao: ").strip()

        if option == "1":
            handle_coauthorship(pipeline)
        elif option == "2":
            handle_country_list(pipeline)
        elif option == "3":
            handle_topic(pipeline)
        elif option == "4":
            handle_authors(client)
        elif option == "5":
            handle_institutions(client)
        elif option == "6":
            handle_volumetry_report(volumetry_service)
        elif option == "7":
            show_latam_codes()
        elif option == "0":
            print("Saindo do sistema. Ate mais!")
            break
        else:
            print("Opcao invalida. Tente novamente.")