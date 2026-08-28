from pathlib import Path

import geopandas as gpd
import pandas as pd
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

    # Query each disconnected polygon component separately.
    # This avoids one oversized bbox spanning geographically
    # separated TU Berlin site areas and hitting the WFS count cap.
    if target_geom.geom_type == "MultiPolygon":
        components = list(target_geom.geoms)
    else:
        components = [target_geom]

    print(
        f"\nQuerying ALKIS for "
        f"{len(components)} candidate component(s)..."
    )

    all_alkis = []

    for component_index, component_geom in enumerate(
        components,
        start=1,
    ):
        minx, miny, maxx, maxy = component_geom.bounds

        print(
            f"\nComponent "
            f"{component_index}/{len(components)}"
        )
        print(
            "  bbox:",
            round(minx, 2),
            round(miny, 2),
            round(maxx, 2),
            round(maxy, 2),
        )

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

        print("  Fetching ALKIS objects...")
        component_alkis = gpd.read_file(url)

        print(
            f"  Objects returned in bbox: "
            f"{len(component_alkis)}"
        )

        if component_alkis.empty:
            continue

        component_alkis = component_alkis.to_crs(epsg=25833)

        component_alkis = component_alkis[
            component_alkis.geometry.intersects(component_geom)
        ].copy()

        print(
            f"  Objects intersecting component: "
            f"{len(component_alkis)}"
        )

        if component_alkis.empty:
            continue

        component_alkis["geometry"] = (
            component_alkis.geometry.intersection(component_geom)
        )

        component_alkis = component_alkis[
            ~component_alkis.geometry.is_empty
        ].copy()

        all_alkis.append(component_alkis)

    if not all_alkis:
        print("\nNo ALKIS objects intersected the candidate site.")
        return

    alkis = gpd.GeoDataFrame(
        pd.concat(all_alkis, ignore_index=True),
        crs="EPSG:25833",
    )

    print(
        f"\nCombined ALKIS rows before deduplication: "
        f"{len(alkis)}"
    )

    if "uuid" in alkis.columns:
        alkis = alkis.drop_duplicates(
            subset=["uuid"],
            keep="first",
        )

    print(
        f"Unique ALKIS objects after deduplication: "
        f"{len(alkis)}"
    )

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