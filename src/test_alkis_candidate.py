from pathlib import Path

import geopandas as gpd
import requests


WFS_URL = "https://gdi.berlin.de/services/wfs/alkis_gebaeude"

CANDIDATE_PATH = Path(
    "data/processed/candidate_pool.geojson"
)

OUTPUT_PATH = Path(
    "data/sample/tu_berlin_alkis.geojson"
)

TARGET_NAME = "Technische Universität Berlin"


def main():
    print("Loading candidate pool...")

    candidates = gpd.read_file(CANDIDATE_PATH)

    target = candidates[
        candidates["name"] == TARGET_NAME
    ].copy()

    if target.empty:
        raise ValueError(
            f"Candidate not found: {TARGET_NAME}"
        )

    print(f"Target found: {TARGET_NAME}")

    # ALKIS expects Berlin metric coordinates.
    target = target.to_crs(epsg=25833)

    target_geom = target.geometry.iloc[0]

    print("\nCandidate geometry type:")
    print(target_geom.geom_type)    

    if target_geom.geom_type == "MultiPolygon":
        print(
            "Number of polygon components:",
            len(target_geom.geoms),
        )

        print("\nComponent areas:")
        for i, geom in enumerate(
            sorted(
                target_geom.geoms,
                key=lambda g: g.area,
                reverse=True,
            ),
            start=1,
        ):
            print(
                f"  Component {i}: "
                f"{geom.area:,.0f} m²"
            )

    minx, miny, maxx, maxy = target_geom.bounds

    print("\nCandidate bbox:")
    print(
        round(minx, 2),
        round(miny, 2),
        round(maxx, 2),
        round(maxy, 2),
    )

    # Check that the WFS is available.
    capabilities_url = (
        f"{WFS_URL}"
        "?SERVICE=WFS"
        "&REQUEST=GetCapabilities"
    )

    response = requests.get(
        capabilities_url,
        timeout=30,
    )

    response.raise_for_status()

    if "<html" in response.text.lower():
        print(
            "ALKIS returned HTML instead of WFS data."
        )
        return

    print("ALKIS WFS appears available.")

    # Query ALKIS objects using the TU Berlin bbox.
    url = (
        f"{WFS_URL}"
        "?SERVICE=WFS"
        "&VERSION=2.0.0"
        "&REQUEST=GetFeature"
        "&TYPENAMES=alkis_gebaeude:gebaeude"
        "&SRSNAME=EPSG:25833"
        "&OUTPUTFORMAT=application/json"
        f"&BBOX={minx},{miny},{maxx},{maxy},EPSG:25833"
        "&COUNT=5000"
    )

    print("\nFetching ALKIS objects...")

    alkis = gpd.read_file(url)

    print(
        f"ALKIS objects in bbox: {len(alkis)}"
    )

    if alkis.empty:
        print("No ALKIS features returned.")
        return

    alkis = alkis.to_crs(epsg=25833)

    # Keep only objects actually intersecting
    # the TU Berlin candidate geometry.
    alkis = alkis[
        alkis.geometry.intersects(
            target_geom
        )
    ].copy()

    print(
        f"ALKIS objects intersecting site: "
        f"{len(alkis)}"
    )

    # Calculate intersection geometry so we
    # only measure area inside the candidate site.
    alkis["geometry"] = (
        alkis.geometry.intersection(
            target_geom
        )
    )

    alkis = alkis[
        ~alkis.geometry.is_empty
    ].copy()

    alkis["alkis_area_m2"] = (
        alkis.geometry.area
    )

    print("\n--- TU BERLIN ALKIS SUMMARY ---")

    print(
        "Total intersecting ALKIS area:",
        f"{alkis['alkis_area_m2'].sum():,.0f} m²"
    )

    if "aog" in alkis.columns:
        levels = alkis["aog"].dropna()

        print(
            "Objects with above-ground storeys:",
            len(levels),
        )

        if not levels.empty:
            print(
                "Median above-ground storeys:",
                levels.median(),
            )
            print(
                "Max above-ground storeys:",
                levels.max(),
            )

    if "bezgfk" in alkis.columns:
        print("\nTop building functions:")

        print(
            alkis["bezgfk"]
            .dropna()
            .value_counts()
            .head(10)
            .to_string()
        )

    if "bezbat" in alkis.columns:
        print("\nTop building-part/types:")

        print(
            alkis["bezbat"]
            .dropna()
            .value_counts()
            .head(10)
            .to_string()
        )

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    alkis.to_file(
        OUTPUT_PATH,
        driver="GeoJSON",
    )

    print(
        f"\nSaved TU Berlin ALKIS sample to: "
        f"{OUTPUT_PATH}"
    )


if __name__ == "__main__":
    main()