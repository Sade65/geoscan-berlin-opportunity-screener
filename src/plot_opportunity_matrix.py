from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


INPUT_PATH = Path("data/processed/commercial_shortlist.csv")
OUTPUT_PATH = Path("outputs/value_access_matrix.png")

X_COL = "access_score"
Y_COL = "value_score_15"
LABEL_COL = "account"
SITE_COL = "pilot_site"

X_DIVIDER = 3.5
Y_DIVIDER = 11.5


def short_label(row):
    site = str(row[SITE_COL])
    account = str(row[LABEL_COL])

    if "HELIOS" in site.upper():
        return "Helios"
    if "Mall of Berlin" in site:
        return "HGHI / Mall"
    if "Vivantes" in site:
        return "Vivantes"
    if "Charité" in site:
        return "Charité"
    if "Technische Universität Berlin" in site:
        return "TU Berlin"
    if "Campus Berlin-Buch" in site:
        return "Campus Buch"
    if "Olympiastadion" in site:
        return "Olympiastadion ★"
    if (
        "Technikmuseum" in site
        or "BIM Berliner Immobilienmanagement" in account
    ):
        return "BIM / Technikmuseum"

    return account


# Hand-tuned offsets keep labels clear of quadrant lines and each other.
LABEL_OFFSETS = {
    "Charité": (8, 10),
    "TU Berlin": (8, 8),
    "Vivantes": (8, 8),
    "Helios": (8, 8),
    "HGHI / Mall": (8, 8),
    "Campus Buch": (8, 10),
    "BIM / Technikmuseum": (8, 8),
    "Olympiastadion ★": (8, 8),
}


def main():
    df = pd.read_csv(INPUT_PATH).copy()
    df["plot_label"] = df.apply(short_label, axis=1)

    fig, ax = plt.subplots(figsize=(11.5, 7.2))

    ax.scatter(
        df[X_COL],
        df[Y_COL],
        s=120,
        zorder=3,
    )

    for _, row in df.iterrows():
        label = row["plot_label"]
        offset = LABEL_OFFSETS.get(label, (8, 8))

        ax.annotate(
            label,
            (row[X_COL], row[Y_COL]),
            xytext=offset,
            textcoords="offset points",
            zorder=4,
        )

    ax.axvline(
        X_DIVIDER,
        linewidth=1.2,
        zorder=1,
    )
    ax.axhline(
        Y_DIVIDER,
        linewidth=1.2,
        zorder=1,
    )

    ax.set_xlim(0, 5)
    ax.set_ylim(0, 15.5)

    ax.set_xlabel("Sales accessibility (0–5)")
    ax.set_ylabel("Potential GeoScan value (0–15)")
    ax.set_title(
        "Berlin Scan-to-BIM Opportunity Matrix\n"
        "Preliminary screening hypotheses"
    )

    ax.text(
        0.2,
        14.65,
        "Strategic / access-constrained",
        va="top",
    )
    ax.text(
        3.65,
        15.1,
        "Low-hanging-fruit hypotheses",
        va="top",
    )
    ax.text(
        0.2,
        0.85,
        "Lower priority",
        va="bottom",
    )
    ax.text(
        4.05,
        0.85,
        "Opportunistic",
        va="bottom",
    )

    caption = (
        "Relative screening priorities based on open geospatial evidence and "
        "targeted public-source commercial enrichment. "
        "Scores are not purchase probabilities."
    )

    fig.text(
        0.5,
        0.012,
        caption,
        ha="center",
    )

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    plt.tight_layout(
        rect=(0, 0.045, 1, 1)
    )

    plt.savefig(
        OUTPUT_PATH,
        dpi=220,
        bbox_inches="tight",
    )

    print(f"Saved plot: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
