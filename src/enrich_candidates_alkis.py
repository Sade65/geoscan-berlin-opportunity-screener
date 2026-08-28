from pathlib import Path
import time

import geopandas as gpd
import pandas as pd
import requests

WFS_URL = "https://gdi.berlin.de/services/wfs/alkis_gebaeude"
INPUT_PATH = Path("data/processed/candidate_pool.geojson")
OUTPUT_GEOJSON = Path("data/processed/candidate_pool_alkis_enriched.geojson")
OUTPUT_CSV = Path("data/processed/candidate_pool_alkis_enriched.csv")

REQUEST_PAUSE_SECONDS = 0.5
WFS_COUNT_LIMIT = 5000


def check_wfs():
    url = f"{WFS_URL}?SERVICE=WFS&REQUEST=GetCapabilities"
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    if "<html" in response.text.lower():
        raise RuntimeError("ALKIS returned HTML instead of WFS capabilities.")


def components_of(geometry):
    if geometry.geom_type == "MultiPolygon":
        return list(geometry.geoms)
    return [geometry]


def fetch_component(component_geom):
    minx, miny, maxx, maxy = component_geom.bounds

    url = (
        f"{WFS_URL}"
        "?SERVICE=WFS"
        "&VERSION=2.0.0"
        "&REQUEST=GetFeature"
        "&TYPENAMES=alkis_gebaeude:gebaeude"
        "&SRSNAME=EPSG:25833"
        "&OUTPUTFORMAT=application/json"
        f"&BBOX={minx},{miny},{maxx},{maxy},EPSG:25833"
        f"&COUNT={WFS_COUNT_LIMIT}"
    )

    alkis = gpd.read_file(url)
    hit_limit = len(alkis) >= WFS_COUNT_LIMIT

    if alkis.empty:
        return alkis, hit_limit

    alkis = alkis.to_crs(epsg=25833)
    alkis = alkis[alkis.geometry.intersects(component_geom)].copy()

    if alkis.empty:
        return alkis, hit_limit

    alkis["geometry"] = alkis.geometry.intersection(component_geom)
    alkis = alkis[~alkis.geometry.is_empty].copy()

    return alkis, hit_limit


def summarise_candidate(name, geometry):
    components = components_of(geometry)
    all_rows = []
    truncated_components = 0

    for i, component in enumerate(components, start=1):
        print(f"    component {i}/{len(components)}")

        rows, hit_limit = fetch_component(component)

        if hit_limit:
            truncated_components += 1
            print("      WARNING: bbox hit WFS COUNT limit.")

        print(f"      intersecting ALKIS rows: {len(rows)}")

        if not rows.empty:
            all_rows.append(rows)

        time.sleep(REQUEST_PAUSE_SECONDS)

    if not all_rows:
        return {
            "name": name,
            "alkis_status": "no_features",
            "alkis_component_count": len(components),
            "alkis_truncated_components": truncated_components,
            "alkis_object_count": 0,
            "alkis_objects_with_aog": 0,
            "alkis_median_aog": None,
            "alkis_max_aog": None,
            "alkis_total_intersecting_area_m2": 0.0,
            "alkis_primary_function": None,
            "alkis_primary_function_count": 0,
            "alkis_unique_functions": 0,
        }

    alkis = gpd.GeoDataFrame(
        pd.concat(all_rows, ignore_index=True),
        crs="EPSG:25833",
    )

    if "uuid" in alkis.columns:
        alkis = alkis.drop_duplicates(subset=["uuid"], keep="first")

    alkis["alkis_area_m2"] = alkis.geometry.area

    if "aog" in alkis.columns:
        aog = pd.to_numeric(alkis["aog"], errors="coerce").dropna()
    else:
        aog = pd.Series(dtype=float)

    if "bezgfk" in alkis.columns:
        functions = alkis["bezgfk"].dropna()
        function_counts = functions.value_counts()
    else:
        functions = pd.Series(dtype=str)
        function_counts = pd.Series(dtype=int)

    primary_function = function_counts.index[0] if not function_counts.empty else None
    primary_function_count = int(function_counts.iloc[0]) if not function_counts.empty else 0

    status = (
        "success_with_truncation_warning"
        if truncated_components > 0
        else "success"
    )

    return {
        "name": name,
        "alkis_status": status,
        "alkis_component_count": len(components),
        "alkis_truncated_components": truncated_components,
        "alkis_object_count": int(len(alkis)),
        "alkis_objects_with_aog": int(len(aog)),
        "alkis_median_aog": float(aog.median()) if not aog.empty else None,
        "alkis_max_aog": float(aog.max()) if not aog.empty else None,
        "alkis_total_intersecting_area_m2": float(alkis["alkis_area_m2"].sum()),
        "alkis_primary_function": primary_function,
        "alkis_primary_function_count": primary_function_count,
        "alkis_unique_functions": int(functions.nunique()),
    }


def main():
    print("Checking Berlin ALKIS WFS...")
    check_wfs()
    print("ALKIS WFS appears available.")

    candidates = gpd.read_file(INPUT_PATH).to_crs(epsg=25833)
    print(f"\nCandidates: {len(candidates)}")

    results = []

    for position, (_, row) in enumerate(candidates.iterrows(), start=1):
        name = row["name"]
        print(f"\n[{position}/{len(candidates)}] {name}")

        try:
            result = summarise_candidate(name, row.geometry)
        except Exception as exc:
            print(f"  ERROR: {exc}")
            result = {
                "name": name,
                "alkis_status": "api_error",
                "alkis_component_count": None,
                "alkis_truncated_components": None,
                "alkis_object_count": None,
                "alkis_objects_with_aog": None,
                "alkis_median_aog": None,
                "alkis_max_aog": None,
                "alkis_total_intersecting_area_m2": None,
                "alkis_primary_function": None,
                "alkis_primary_function_count": None,
                "alkis_unique_functions": None,
            }

        results.append(result)
        print(
            "  result:",
            result["alkis_status"],
            "| objects:",
            result["alkis_object_count"],
            "| median aog:",
            result["alkis_median_aog"],
            "| max aog:",
            result["alkis_max_aog"],
        )

    enrichment = pd.DataFrame(results)
    enriched = candidates.merge(enrichment, on="name", how="left")

    print("\n--- ALKIS ENRICHMENT STATUS ---")
    print(enriched["alkis_status"].value_counts(dropna=False).to_string())

    display_columns = [
        "name",
        "asset_archetype",
        "alkis_status",
        "alkis_object_count",
        "alkis_objects_with_aog",
        "alkis_median_aog",
        "alkis_max_aog",
        "alkis_total_intersecting_area_m2",
        "alkis_primary_function",
        "alkis_unique_functions",
    ]

    print("\n--- ENRICHED CANDIDATES ---")
    print(
        enriched[display_columns]
        .sort_values("alkis_object_count", ascending=False)
        .to_string(index=False)
    )

    OUTPUT_GEOJSON.parent.mkdir(parents=True, exist_ok=True)
    enriched.to_file(OUTPUT_GEOJSON, driver="GeoJSON")
    enriched.drop(columns="geometry").to_csv(OUTPUT_CSV, index=False)

    print(f"\nSaved GeoJSON: {OUTPUT_GEOJSON}")
    print(f"Saved CSV:     {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
