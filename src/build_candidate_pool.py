from pathlib import Path

import geopandas as gpd
import pandas as pd


INPUT_PATH = Path("data/processed/candidate_universe.geojson")
OUTPUT_GEOJSON = Path("data/processed/candidate_pool.geojson")
OUTPUT_CSV = Path("data/processed/candidate_pool.csv")


# Deliberately small quotas.
# The purpose is coverage of useful archetypes, not statistical representation.
QUOTAS = {
    "hospital_healthcare": 8,
    "university_campus": 6,
    "stadium_venue": 6,
    "shopping_centre": 5,
    "museum_heritage": 5,
}


def main():
    print("Loading filtered candidate universe...")

    gdf = gpd.read_file(INPUT_PATH)

    print(f"Candidate universe: {len(gdf)}")

    # Remove exact duplicate names within the same archetype.
    # Keep the largest OSM geometry as the representative feature.
    gdf = (
        gdf.sort_values("osm_area_m2", ascending=False)
        .drop_duplicates(
            subset=["name", "asset_archetype"],
            keep="first",
        )
    )

    selected_groups = []

    for archetype, quota in QUOTAS.items():
        group = gdf[
            gdf["asset_archetype"] == archetype
        ].copy()

        group = group.sort_values(
            "osm_area_m2",
            ascending=False,
        ).head(quota)

        selected_groups.append(group)

        print(
            f"{archetype}: selected {len(group)} "
            f"of {len(gdf[gdf['asset_archetype'] == archetype])}"
        )

    pool = gpd.GeoDataFrame(
        pd.concat(selected_groups, ignore_index=True),
        crs=gdf.crs,
    )

    # Add columns we will populate during later research.
    pool["owner_verified"] = None
    pool["operator_verified"] = None
    pool["customer_segment"] = None
    pool["current_trigger"] = None
    pool["value_score"] = None
    pool["sales_access_score"] = None
    pool["quadrant"] = None
    pool["evidence_source"] = None
    pool["notes"] = None

    pool = pool.sort_values(
        ["asset_archetype", "osm_area_m2"],
        ascending=[True, False],
    )

    print(f"\nFinal candidate pool: {len(pool)}")

    print(
        pool[
            [
                "name",
                "asset_archetype",
                "operator",
                "osm_area_m2",
            ]
        ].to_string(index=False)
    )

    OUTPUT_GEOJSON.parent.mkdir(parents=True, exist_ok=True)

    pool.to_file(
        OUTPUT_GEOJSON,
        driver="GeoJSON",
    )

    # CSV cannot store geometry usefully here, so drop it.
    pool.drop(columns="geometry").to_csv(
        OUTPUT_CSV,
        index=False,
    )

    print(f"\nSaved GeoJSON: {OUTPUT_GEOJSON}")
    print(f"Saved CSV:     {OUTPUT_CSV}")


if __name__ == "__main__":
    main()