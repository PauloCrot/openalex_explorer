from typing import Any, Dict, List
from src.etl.extract import OpenAlexExtractor
from src.filters.geo import (
    build_authors_country_filter,
    build_institutions_country_filter,
    build_works_country_filter,
)


class VolumetryCollector:
    """Coleta agregacoes brutas (counts e group_by) da API para volumetria."""

    def __init__(self, extractor: OpenAlexExtractor):
        self.extractor = extractor

    def fetch_entity_counts(self, country_codes: List[str]) -> Dict[str, Dict[str, int]]:
        geo_filters = {
            "works": build_works_country_filter(country_codes),
            "authors": build_authors_country_filter(country_codes),
            "institutions": build_institutions_country_filter(country_codes),
        }
        return {
            entity: {
                "global": self.extractor.fetch_count(entity),
                "latam": self.extractor.fetch_count(entity, filter_str=latam_filter),
            }
            for entity, latam_filter in geo_filters.items()
        }

    def fetch_works_history_groups(
        self, country_codes: List[str], target_years: List[int]
    ) -> Dict[str, List[Dict[str, Any]]]:
        years_str = "|".join(map(str, target_years))
        works_filter = build_works_country_filter(country_codes)

        return {
            "global_years": self.extractor.fetch_group_by(
                "works", "publication_year", f"publication_year:{years_str}"
            ),
            "latam_years": self.extractor.fetch_group_by(
                "works", "publication_year", f"{works_filter},publication_year:{years_str}"
            ),
            "countries": self.extractor.fetch_group_by(
                "works", "authorships.countries", f"{works_filter},publication_year:{years_str}"
            ),
        }