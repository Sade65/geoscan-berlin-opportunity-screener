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

    content_type = response.headers.get("content-type", "")

    if "html" in content_type.lower() or "<html" in response.text.lower():
        print("\nBerlin ALKIS WFS is currently unavailable.")
        print("The server returned an HTML maintenance page.")
        print("\nSkipping ALKIS retrieval for now.")
        return

    print("WFS appears available.")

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
        f"&BBOX={bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]},EPSG:25833"
        "&COUNT=20"
    )

    buildings = gpd.read_file(url)

    print(f"\nFeatures retrieved: {len(buildings)}")
    print(f"CRS: {buildings.crs}")
    print("\nColumns:")
    print(buildings.columns.tolist())

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    buildings.to_file(OUTPUT_PATH, driver="GeoJSON")

    print(f"\nSaved sample to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()