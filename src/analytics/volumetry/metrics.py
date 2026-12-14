from typing import Any, Dict, List


def compute_volumetry_share(counts: Dict[str, Dict[str, int]]) -> List[Dict[str, Any]]:
    """Calcula participacao percentual da LatAm sobre o total global por entidade."""
    rows = []
    for entity, values in counts.items():
        latam_total = values.get("latam", 0)
        global_total = values.get("global", 0)
        share_pct = round((latam_total / global_total) * 100, 4) if global_total > 0 else 0.0

        rows.append({
            "entity": entity,
            "latam_count": latam_total,
            "global_count": global_total,
            "latam_share_pct": share_pct,
        })
    return rows


def compute_historical_series(
    global_groups: List[Dict[str, Any]],
    latam_groups: List[Dict[str, Any]],
    target_years: List[int],
) -> List[Dict[str, Any]]:
    """Cruza series anuais de Works (Global vs LatAm) e calcula Share e variacao YoY."""
    global_map = {int(item["key"]): item["count"] for item in global_groups}
    latam_map = {int(item["key"]): item["count"] for item in latam_groups}

    rows = []
    prev_latam = None
    prev_global = None

    for year in sorted(target_years):
        g_count = global_map.get(year, 0)
        l_count = latam_map.get(year, 0)
        share_pct = round((l_count / g_count) * 100, 4) if g_count > 0 else 0.0

        latam_yoy = (
            round(((l_count - prev_latam) / prev_latam) * 100, 2)
            if prev_latam and prev_latam > 0 else None
        )
        global_yoy = (
            round(((g_count - prev_global) / prev_global) * 100, 2)
            if prev_global and prev_global > 0 else None
        )

        rows.append({
            "year": year,
            "latam_works": l_count,
            "global_works": g_count,
            "latam_share_pct": share_pct,
            "latam_yoy_pct": latam_yoy,
            "global_yoy_pct": global_yoy,
        })

        prev_latam = l_count
        prev_global = g_count

    return rows


def compute_country_ranking(
    country_groups: List[Dict[str, Any]],
    latam_countries_map: Dict[str, str],
) -> List[Dict[str, Any]]:
    """Filtra e ordena o volume de Works por pais da America Latina."""
    rows = []
    for item in country_groups:
        code = item.get("key", "").split("/")[-1].upper()
        if code in latam_countries_map:
            rows.append({
                "country_code": code,
                "country_name": latam_countries_map[code],
                "works_count": item.get("count", 0),
            })
    return sorted(rows, key=lambda r: r["works_count"], reverse=True)