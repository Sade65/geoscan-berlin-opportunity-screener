from pathlib import Path
import pandas as pd

INPUT_PATH = Path("data/processed/candidate_pool_alkis_enriched.csv")
OUTPUT_PATH = Path("data/processed/candidate_physical_ranking.csv")

EXPECTED = {
    "hospital_healthcare": ["krankenhaus", "klinik"],
    "university_campus": ["hochschul", "forschungsinstitut"],
    "shopping_centre": ["einkaufszentrum", "handel", "laden"],
    "stadium_venue": ["sport", "stadion"],
    "museum_heritage": ["museum", "kulturelle"],
}

def semantic_match(row):
    value = row.get("alkis_primary_function")
    if pd.isna(value):
        return None
    text = str(value).lower()
    return any(
        keyword in text
        for keyword in EXPECTED.get(row["asset_archetype"], [])
    )

def percentile(series):
    numeric = pd.to_numeric(series, errors="coerce")
    return numeric.rank(pct=True, method="average") * 100

def main():
    df = pd.read_csv(INPUT_PATH)
    print(f"Candidates loaded: {len(df)}")

    df["semantic_match"] = df.apply(semantic_match, axis=1)
    df["rank_object_complexity"] = percentile(df["alkis_object_count"])
    df["rank_vertical_complexity"] = percentile(df["alkis_max_aog"])
    df["rank_functional_diversity"] = percentile(df["alkis_unique_functions"])
    df["rank_site_scale"] = percentile(df["osm_area_m2"])

    components = [
        "rank_object_complexity",
        "rank_vertical_complexity",
        "rank_functional_diversity",
        "rank_site_scale",
    ]

    df["physical_complexity_index"] = df[components].mean(
        axis=1,
        skipna=False,
    )

    df.loc[
        df["alkis_status"] != "success",
        "physical_complexity_index",
    ] = None

    df = df.sort_values(
        "physical_complexity_index",
        ascending=False,
        na_position="last",
    )

    show = [
        "name",
        "asset_archetype",
        "semantic_match",
        "alkis_object_count",
        "alkis_max_aog",
        "alkis_unique_functions",
        "osm_area_m2",
        "physical_complexity_index",
    ]

    print("\n--- TOP 15 OBSERVED PHYSICAL COMPLEXITY ---")
    print(
        df[show]
        .head(15)
        .to_string(
            index=False,
            float_format=lambda x: f"{x:,.1f}",
        )
    )

    print("\n--- TOP 3 PER ARCHETYPE ---")

    leaders = (
        df[df["physical_complexity_index"].notna()]
        .sort_values("physical_complexity_index", ascending=False)
        .groupby("asset_archetype", group_keys=False)
        .head(3)
        .sort_values(
            ["asset_archetype", "physical_complexity_index"],
            ascending=[True, False],
        )
    )

    print(
        leaders[
            [
                "name",
                "asset_archetype",
                "physical_complexity_index",
                "semantic_match",
            ]
        ].to_string(
            index=False,
            float_format=lambda x: f"{x:,.1f}",
        )
    )

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)

    print(f"\nSaved ranking: {OUTPUT_PATH}")

if __name__ == "__main__":
    main()
