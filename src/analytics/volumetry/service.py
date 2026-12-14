import os
from typing import Any, Dict, List, Optional
from src.analytics.volumetry.collector import VolumetryCollector
from src.analytics.volumetry.metrics import (
    compute_country_ranking,
    compute_historical_series,
    compute_volumetry_share,
)
from src.api.client import OpenAlexClient
from src.config import LATAM_COUNTRIES, OUTPUT_DIR
from src.etl.extract import OpenAlexExtractor
from src.etl.load import DataLoader


class VolumetryService:
    """Orquestra coleta, calculo de metricas e exportacao de volumetria LatAm."""

    def __init__(self, email: str):
        client = OpenAlexClient(email=email)
        extractor = OpenAlexExtractor(client)
        self.collector = VolumetryCollector(extractor)
        self.loader = DataLoader()

    def run(
        self,
        country_codes: Optional[List[str]] = None,
        years: Optional[List[int]] = None,
        output_subdir: str = "volumetry",
    ) -> Dict[str, List[Dict[str, Any]]]:
        codes = country_codes or list(LATAM_COUNTRIES.keys())
        target_years = years or [2023, 2024, 2025, 2026]

        counts = self.collector.fetch_entity_counts(codes)
        groups = self.collector.fetch_works_history_groups(codes, target_years)

        results = {
            "volumetry": compute_volumetry_share(counts),
            "historical": compute_historical_series(
                groups["global_years"], groups["latam_years"], target_years
            ),
            "by_country": compute_country_ranking(groups["countries"], LATAM_COUNTRIES),
        }

        out_folder = os.path.join(OUTPUT_DIR, output_subdir)
        self.loader.save_to_csv(results["volumetry"], os.path.join(out_folder, "latam_total_volumetry.csv"))
        self.loader.save_to_csv(results["historical"], os.path.join(out_folder, "latam_works_historical.csv"))
        self.loader.save_to_csv(results["by_country"], os.path.join(out_folder, "latam_works_by_country.csv"))

        return results