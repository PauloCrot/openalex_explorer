from src.analytics.volumetry import VolumetryService


def handle_volumetry_report(service: VolumetryService) -> None:
    try:
        print("\n[ANALYTICS] Coletando volumetria e serie historica LatAm (2023-2026)...")
        results = service.run()

        print("\n--- VOLUMETRIA TOTAL (LATAM VS GLOBAL) ---")
        for row in results["volumetry"]:
            print(
                f"{row['entity'].upper():<13} | LatAm: {row['latam_count']:>10,} | "
                f"Global: {row['global_count']:>12,} | Share: {row['latam_share_pct']}%"
            )

        print("\n--- SERIE HISTORICA DE WORKS ---")
        for row in results["historical"]:
            yoy = f"{row['latam_yoy_pct']}%" if row["latam_yoy_pct"] is not None else "base"
            print(
                f"{row['year']} | LatAm: {row['latam_works']:>9,} | "
                f"Global: {row['global_works']:>10,} | Share: {row['latam_share_pct']}% | YoY LatAm: {yoy}"
            )
    except Exception as err:
        print(f"\n[ERRO NO RELATORIO] Nao foi possivel gerar a volumetria: {err}\n")