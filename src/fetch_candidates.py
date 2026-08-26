from pathlib import Path

import geopandas as gpd
import osmnx as ox
import pandas as pd


OUTPUT_PATH = Path("data/sample/osm_candidates_sample.geojson")


TAGS = {
    "leisure": ["stadium"],
    "amenity": ["hospital", "university"],
    "shop": ["mall"],
    "tourism": ["museum"],
}

def main():
    print("Fetching a small set of named Berlin candidate assets from OpenStreetMap...")

    berlin = "Berlin, Germany"

    gdf = ox.features_from_place(
        berlin,
        tags=TAGS,
    )

    print(f"\nRaw features retrieved: {len(gdf)}")

    # Keep only assets with names.
    gdf = gdf[gdf["name"].notna()].copy()

    # Convert OSM multi-index to normal columns.
    gdf = gdf.reset_index()

    # Keep only useful columns.
    keep_columns = [
        column
        for column in [
            "name",
            "leisure",
            "amenity",
            "shop",
            "tourism",
            "operator",
            "owner",
            "website",
            "geometry",
        ]
        if column in gdf.columns
    ]

    gdf = gdf[keep_columns]

    # Classify candidates into simple commercial archetypes.
    def classify_asset(row):
        if row.get("leisure") == "stadium":
            return "stadium_venue"
        elif row.get("amenity") == "hospital":
            return "hospital_healthcare"
        elif row.get("amenity") == "university":
            return "university_campus"
        elif row.get("shop") == "mall":
            return "shopping_centre"
        elif row.get("tourism") == "museum":
            return "museum_heritage"
        else:
            return "other"

    gdf["archetype"] = gdf.apply(classify_asset, axis=1)

    # OSM data comes in EPSG:4326.
    # Reproject to Berlin's metric CRS so areas are calculated in m².
    gdf = gdf.set_crs("EPSG:4326", allow_override=True)
    gdf = gdf.to_crs("EPSG:25833")

    # Calculate area only for polygon / multipolygon geometries.
    gdf["osm_area_m2"] = 0.0

    polygon_mask = gdf.geometry.geom_type.isin(["Polygon", "MultiPolygon"])

    gdf.loc[polygon_mask, "osm_area_m2"] = (
        gdf.loc[polygon_mask].geometry.area
    )

    print(f"Named candidate assets: {len(gdf)}")

    print("\nCandidates by archetype:")
    print(gdf["archetype"].value_counts())

    # Show largest polygon-based examples from each archetype.
    for archetype in [
        "stadium_venue",
        "hospital_healthcare",
        "university_campus",
        "shopping_centre",
        "museum_heritage",
    ]:
        subset = (
            gdf[
                (gdf["archetype"] == archetype)
                & (gdf["osm_area_m2"] > 0)
            ]
            .sort_values("osm_area_m2", ascending=False)
            .head(10)
        )

        print(f"\n--- Top {archetype} candidates ---")

        if subset.empty:
            print("No polygon candidates found.")
        else:
            display_columns = [
                column
                for column in [
                    "name",
                    "operator",
                    "osm_area_m2",
                ]
                if column in subset.columns
            ]

            print(
                subset[display_columns]
                .to_string(index=False)
            )

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    gdf.to_file(
        OUTPUT_PATH,
        driver="GeoJSON",
    )

    print(f"\nSaved candidates to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()