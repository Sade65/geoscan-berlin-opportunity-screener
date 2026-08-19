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

    # Keep only the columns useful for this first screening step.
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

    # Convert OSM multi-index to normal columns.
    gdf = gdf.reset_index()

    print(f"Named candidate assets: {len(gdf)}")

    print("\nSample:")
    display_columns = [
        column
        for column in [
            "name",
            "leisure",
            "amenity",
            "shop",
            "tourism",
            "operator",
        ]
        if column in gdf.columns
]

    print(gdf[display_columns].head(25).to_string(index=False))

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    gdf.to_file(
        OUTPUT_PATH,
        driver="GeoJSON",
    )

    print(f"\nSaved candidates to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()