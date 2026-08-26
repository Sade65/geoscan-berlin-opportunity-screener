from pathlib import Path
import time

import geopandas as gpd
import osmnx as ox
import pandas as pd


INPUT_PATH = Path("data/processed/candidate_pool.geojson")
OUTPUT_GEOJSON = Path("data/processed/candidate_pool_enriched.geojson")
OUTPUT_CSV = Path("data/processed/candidate_pool_enriched.csv")


MAX_RETRIES = 2
RETRY_WAIT_SECONDS = 8
REQUEST_PAUSE_SECONDS = 3

def fetch_buildings_for_candidate(candidate_geom_wgs84):
    """
    Fetch OSM buildings using a bounding-box query, then filter locally
    against the actual candidate geometry.

    Returns:
        buildings: GeoDataFrame
        status: "success", "no_features", or "api_error"
    """

    tags = {"building": True}

    minx, miny, maxx, maxy = candidate_geom_wgs84.bounds
    bbox = (minx, miny, maxx, maxy)

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            print(
                f"  Fetching bbox buildings "
                f"(attempt {attempt}/{MAX_RETRIES})..."
            )

            buildings = ox.features_from_bbox(
                bbox,
                tags=tags,
            )

            if buildings.empty:
                return (
                    gpd.GeoDataFrame(
                        geometry=[],
                        crs="EPSG:4326",
                    ),
                    "no_features",
                )

            buildings = buildings.reset_index()

            # Keep buildings that intersect the candidate site.
            buildings = buildings[
                buildings.geometry.intersects(
                    candidate_geom_wgs84
                )
            ].copy()

            if buildings.empty:
                return (
                    gpd.GeoDataFrame(
                        geometry=[],
                        crs="EPSG:4326",
                    ),
                    "no_features",
                )

            # Clip building geometry to the candidate boundary.
            buildings["geometry"] = (
                buildings.geometry.intersection(
                    candidate_geom_wgs84
                )
            )

            buildings = buildings[
                ~buildings.geometry.is_empty
            ].copy()

            return buildings, "success"

        except Exception as exc:
            print(f"  API error: {exc}")

            if attempt < MAX_RETRIES:
                print(
                    f"  Waiting {RETRY_WAIT_SECONDS}s "
                    f"before retry..."
                )
                time.sleep(RETRY_WAIT_SECONDS)

    return (
        gpd.GeoDataFrame(
            geometry=[],
            crs="EPSG:4326",
        ),
        "api_error",
    )

def parse_levels(value):
    """
    Convert common OSM building:levels values to numeric where possible.
    """
    if pd.isna(value):
        return None

    try:
        return float(str(value).split(";")[0])
    except (ValueError, TypeError):
        return None


def load_previous_results():
    """
    Reuse successful results from the previous enrichment run.

    The old CSV did not contain enrichment_status, so:
    osm_building_count > 0 is treated as a confirmed previous success.

    Old zero rows are rerun because they may represent API failures.
    """

    if not OUTPUT_CSV.exists():
        return {}

    print("Previous enrichment file found.")

    previous = pd.read_csv(OUTPUT_CSV)

    successful = previous[
        previous["osm_building_count"].fillna(0) > 0
    ].copy()

    print(
        f"Reusing {len(successful)} previously successful candidates."
    )

    previous_results = {}

    for _, row in successful.iterrows():
        previous_results[row["name"]] = {
            "name": row["name"],
            "enrichment_status": "success",
            "osm_building_count": row["osm_building_count"],
            "buildings_with_levels": row["buildings_with_levels"],
            "median_levels": row["median_levels"],
            "max_levels": row["max_levels"],
            "total_building_footprint_m2":
                row["total_building_footprint_m2"],
        }

    return previous_results


def calculate_building_metrics(name, buildings):
    """
    Calculate candidate-level building metrics from returned OSM features.
    """

    buildings_metric = buildings.to_crs(epsg=25833)

    polygon_mask = buildings_metric.geometry.geom_type.isin(
        ["Polygon", "MultiPolygon"]
    )

    buildings_metric = buildings_metric[polygon_mask].copy()

    buildings_metric["building_area_m2"] = (
        buildings_metric.geometry.area
    )

    if "building:levels" in buildings_metric.columns:
        buildings_metric["levels_numeric"] = (
            buildings_metric["building:levels"]
            .apply(parse_levels)
        )
    else:
        buildings_metric["levels_numeric"] = None

    levels = buildings_metric["levels_numeric"].dropna()

    building_count = len(buildings_metric)
    buildings_with_levels = len(levels)

    median_levels = (
        float(levels.median())
        if not levels.empty
        else None
    )

    max_levels = (
        float(levels.max())
        if not levels.empty
        else None
    )

    total_building_area = (
        buildings_metric["building_area_m2"].sum()
    )

    print(f"  Buildings: {building_count}")
    print(f"  With levels: {buildings_with_levels}")
    print(f"  Median levels: {median_levels}")
    print(f"  Max levels: {max_levels}")
    print(
        f"  Total building footprint: "
        f"{total_building_area:,.0f} m²"
    )

    return {
        "name": name,
        "enrichment_status": "success",
        "osm_building_count": building_count,
        "buildings_with_levels": buildings_with_levels,
        "median_levels": median_levels,
        "max_levels": max_levels,
        "total_building_footprint_m2": total_building_area,
    }


def main():
    print("Loading 30-candidate pool...")

    candidates = gpd.read_file(INPUT_PATH)

    print(f"Candidates: {len(candidates)}")

    candidates_wgs84 = candidates.to_crs(epsg=4326)

    previous_results = load_previous_results()

    results = []

    for position, (_, row) in enumerate(
        candidates_wgs84.iterrows(),
        start=1,
    ):
        name = row["name"]

        print(
            f"\n[{position}/{len(candidates_wgs84)}] "
            f"{name}"
        )

        # Preserve known-good results from previous run.
        if name in previous_results:
            print("  ✓ Reusing previous successful result.")
            results.append(previous_results[name])
            continue

        buildings, status = fetch_buildings_for_candidate(
            row.geometry
        )

        if status == "api_error":
            print("  ✗ API failed after retries.")

            results.append(
                {
                    "name": name,
                    "enrichment_status": "api_error",
                    "osm_building_count": None,
                    "buildings_with_levels": None,
                    "median_levels": None,
                    "max_levels": None,
                    "total_building_footprint_m2": None,
                }
            )

        elif status == "no_features":
            print(
                "  API succeeded, but no building "
                "features were returned."
            )

            results.append(
                {
                    "name": name,
                    "enrichment_status": "no_features",
                    "osm_building_count": 0,
                    "buildings_with_levels": 0,
                    "median_levels": None,
                    "max_levels": None,
                    "total_building_footprint_m2": 0,
                }
            )

        else:
            metrics = calculate_building_metrics(
                name,
                buildings,
            )

            results.append(metrics)

        # Be polite to the Overpass infrastructure.
        time.sleep(REQUEST_PAUSE_SECONDS)

    enrichment = pd.DataFrame(results)

    enriched = candidates.merge(
        enrichment,
        on="name",
        how="left",
    )

    # Only meaningful when enrichment succeeded.
    enriched["building_coverage_ratio"] = (
        enriched["total_building_footprint_m2"]
        / enriched["osm_area_m2"]
    )

    # Count repeated operators in our candidate pool.
    if "operator" in enriched.columns:
        operator_counts = (
            enriched["operator"]
            .dropna()
            .value_counts()
        )

        enriched["operator_asset_count"] = (
            enriched["operator"]
            .map(operator_counts)
            .fillna(0)
            .astype(int)
        )
    else:
        enriched["operator_asset_count"] = 0

    print("\n--- ENRICHMENT STATUS ---")

    print(
        enriched["enrichment_status"]
        .value_counts(dropna=False)
        .to_string()
    )

    print("\n--- ENRICHED CANDIDATES ---")

    display_columns = [
        "name",
        "asset_archetype",
        "enrichment_status",
        "osm_area_m2",
        "osm_building_count",
        "buildings_with_levels",
        "median_levels",
        "max_levels",
        "total_building_footprint_m2",
        "building_coverage_ratio",
        "operator",
        "operator_asset_count",
    ]

    print(
        enriched[display_columns]
        .sort_values(
            [
                "enrichment_status",
                "osm_building_count",
            ],
            ascending=[True, False],
        )
        .to_string(index=False)
    )

    OUTPUT_GEOJSON.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    enriched.to_file(
        OUTPUT_GEOJSON,
        driver="GeoJSON",
    )

    enriched.drop(
        columns="geometry"
    ).to_csv(
        OUTPUT_CSV,
        index=False,
    )

    print(f"\nSaved GeoJSON: {OUTPUT_GEOJSON}")
    print(f"Saved CSV:     {OUTPUT_CSV}")


if __name__ == "__main__":
    main()