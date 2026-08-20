import requests


WFS_URL = "https://gdi.berlin.de/services/wfs/denkmale"


def main():
    url = (
        f"{WFS_URL}"
        "?SERVICE=WFS"
        "&REQUEST=GetCapabilities"
    )

    print("Checking Berlin monument WFS...")

    response = requests.get(url, timeout=30)

    print(f"HTTP status: {response.status_code}")
    print(f"Content type: {response.headers.get('content-type')}")

    text = response.text.lower()

    if "wartungsarbeiten" in text or "<html" in text:
        print("Service currently unavailable / returning HTML.")
        return

    if "wfs_capabilities" in text or "featuretype" in text:
        print("Berlin monument WFS appears available.")

        with open("data/sample/heritage_capabilities.xml", "w") as f:
            f.write(response.text)

        print("Saved capabilities document.")
    else:
        print("Unexpected response:")
        print(response.text[:500])


if __name__ == "__main__":
    main()