from pathlib import Path

import geopandas as gpd

INPUT_PATH = Path("data/sample/osm_candidates_sample.geojson")
OUTPUT_PATH = Path("data/processed/candidate_universe.geojson")


def classify_archetype(row):
    if row.get("leisure") == "stadium":
        return "stadium_venue"

    if row.get("amenity") == "hospital":
        return "hospital_healthcare"

    if row.get("amenity") == "university":
        return "university_campus"

    if row.get("shop") == "mall":
        return "shopping_centre"

    if row.get("tourism") == "museum":
        return "museum_heritage"

    return "other"


def main():
    print("Loading OSM candidates...")

    gdf = gpd.read_file(INPUT_PATH)

    print(f"Input features: {len(gdf)}")

    # Berlin OSM geometries normally arrive in WGS84.
    # Reproject to metric CRS before calculating area.
    gdf = gdf.to_crs(epsg=25833)

    # OSM geometry may represent a building, facility, campus, or site boundary.
    # Therefore this is a physical scale proxy, NOT an authoritative building footprint.    

    # Area only makes sense for polygon / multipolygon features.
    gdf["osm_area_m2"] = gdf.geometry.area

    gdf["asset_archetype"] = gdf.apply(classify_archetype, axis=1)

    # Keep meaningful building/site geometries.
    gdf = gdf[gdf["osm_area_m2"] > 0].copy()

    # First-pass thresholds.
    #
    # These are NOT statements that smaller buildings have no Scan-to-BIM value.
    # They are simply screening rules to keep this 8-hour exercise focused on
    # physically substantial assets.
    conditions = (
        ((gdf["leisure"] == "stadium") & (gdf["osm_area_m2"] >= 5_000))
        |
        ((gdf["amenity"] == "hospital") & (gdf["osm_area_m2"] >= 3_000))
        |
        ((gdf["amenity"] == "university") & (gdf["osm_area_m2"] >= 3_000))
        |
        ((gdf["shop"] == "mall") & (gdf["osm_area_m2"] >= 5_000))
        |
        ((gdf["tourism"] == "museum") & (gdf["osm_area_m2"] >= 3_000))
    )

    filtered = gdf[conditions].copy()

    filtered = filtered.sort_values(
        "osm_area_m2",
        ascending=False,
    )

    display_columns = [
        col
        for col in [
            "name",
            "asset_archetype",
            "leisure",
            "amenity",
            "shop",
            "tourism",
            "operator",
            "osm_area_m2",
        ]
        if col in filtered.columns
    ]

    print(f"\nFiltered candidates: {len(filtered)}")

    print("\nLargest candidates:")
    print(
        filtered[display_columns]
        .head(40)
        .to_string(index=False)
    )

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    filtered.to_file(
        OUTPUT_PATH,
        driver="GeoJSON",
    )

    print(f"\nSaved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()