from pathlib import Path

import geopandas as gpd
import requests


WFS_URL = "https://gdi.berlin.de/services/wfs/alkis_gebaeude"
OUTPUT_PATH = Path("data/sample/alkis_buildings_sample.geojson")


def main():
    print("Checking Berlin ALKIS WFS...")

    capabilities_url = (
        f"{WFS_URL}"
        "?SERVICE=WFS"
        "&REQUEST=GetCapabilities"
    )

    response = requests.get(capabilities_url, timeout=30)

    import xml.etree.ElementTree as ET

    content_type = response.headers.get("content-type", "")

    if "html" in content_type.lower() or "<html" in response.text.lower():
        print("\nBerlin ALKIS WFS is currently unavailable.")
        print("The server returned an HTML maintenance page.")
        print("\nSkipping ALKIS retrieval for now.")
        return

    print("WFS appears available.")

    root = ET.fromstring(response.content)

    namespaces = {
        "wfs": "http://www.opengis.net/wfs/2.0",
    }

    # feature_names = root.findall(
    #     ".//wfs:FeatureType/wfs:Name",
    #     namespaces,
    # )

    # print("\nAvailable feature types:")

    # for feature in feature_names:
    #     print(" -", feature.text)

    # return

    bbox = (
        389000,
        5818500,
        390000,
        5819500,
    )

    url = (
        f"{WFS_URL}"
        "?SERVICE=WFS"
        "&VERSION=2.0.0"
        "&REQUEST=GetFeature"
        "&SRSNAME=EPSG:25833"
        "&OUTPUTFORMAT=application/json"
        "&TYPENAMES=alkis_gebaeude:gebaeude"
        f"&BBOX={bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]},EPSG:25833"
        "&COUNT=20"
    )

    buildings = gpd.read_file(url)

    print(f"\nFeatures retrieved: {len(buildings)}")
    print(f"CRS: {buildings.crs}")
    print("\nColumns:")
    print(buildings.columns.tolist())

        # Inspect the attributes most potentially useful
    # for Scan-to-BIM screening.
    display_columns = [
        "bezgfk",
        "aog",
        "aug",
        "hoh",
        "bezbat",
        "bezbaw",
        "bezzus",
        "nam",
        "namlag",
        "hnr",
        "shape_area",
    ]

    display_columns = [
        column
        for column in display_columns
        if column in buildings.columns
    ]

    print("\nSample building attributes:")

    print(
        buildings[display_columns]
        .head(20)
        .to_string(index=False)
    )


    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    buildings.to_file(OUTPUT_PATH, driver="GeoJSON")

    print(f"\nSaved sample to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()