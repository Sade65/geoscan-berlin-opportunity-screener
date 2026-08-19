# GeoScan Berlin Opportunity Screener — Session Log

## 2026-08-19 — Session 1

### Goal
Get the v0.1 project off the ground, prove that useful Berlin geospatial data can be accessed, and create the first candidate-screening pipeline.

### Completed
- Created the local Git repository:
  `geoscan-berlin-opportunity-screener`
- Created a minimal project structure with:
  - `src/`
  - `data/sample/`
  - `data/processed/`
  - `outputs/`
  - `notebooks/`
- Created and activated a Python virtual environment.
- Installed core dependencies including:
  - `geopandas`
  - `osmnx`
  - `requests`
- Created `requirements.txt`.

### Market / scope decisions
- Locked the project around a Berlin Scan-to-BIM / Digital Twin opportunity screener.
- Kept the project focused on:
  - commercial opportunity screening
  - GIS
  - public data
  - account / asset hypotheses
- Avoided:
  - ML buyer prediction
  - full Berlin LoD2 processing
  - SaaS development
  - large-scale ownership scraping
- Defined the distinction between:
  - GeoScan value
  - sales accessibility
- Defined initial asset archetypes:
  - hospitals / healthcare
  - university campuses
  - stadiums / venues
  - shopping centres
  - museums / heritage

### Data work completed
- Tested Berlin ALKIS building WFS access.
- Confirmed the official ALKIS endpoint is currently returning a maintenance page.
- Added handling so the script fails cleanly rather than crashing.

### OSM candidate pipeline
Created:

- `src/fetch_candidates.py`
- `src/filter_candidates.py`
- `src/build_candidate_pool.py`

Pipeline currently does:

1. Pull named Berlin assets from OpenStreetMap.
2. Filter for relevant asset categories.
3. Reproject geometries to EPSG:25833.
4. Calculate `osm_area_m2` as a physical scale proxy.
5. Classify assets into archetypes.
6. Apply rough size thresholds.
7. Reduce the candidate universe using archetype quotas.

### Current results

Initial OSM query:
- 1,191 raw features
- 951 named features

After tightening categories:
- 568 raw features
- 543 named features

After physical-scale filtering:
- 217 candidate assets

Final working candidate pool:
- 30 assets

Breakdown:
- 8 hospitals / healthcare
- 6 university campuses
- 6 stadium / venue assets
- 5 shopping centres
- 5 museums / heritage assets

Example candidates include:
- HELIOS Klinikum Berlin Buch
- Charité Campus Virchow Klinikum
- Campus Charité Mitte
- Vivantes Klinikum Neukölln
- Technische Universität Berlin
- Freie Universität Berlin
- Olympiastadion Berlin
- Stadion An der Alten Försterei
- Deutsches Technikmuseum
- Jüdisches Museum
- Gropius Passagen
- Mall of Berlin

### Important methodological learning
`osm_area_m2` is NOT necessarily a building footprint.

OSM geometry may represent:
- an individual building
- a site
- a campus
- a facility boundary

Therefore it should only be treated as a rough physical-scale proxy until authoritative building geometry is available.

Also separated:

`asset_archetype`

from

`customer_segment`

because GIS can identify asset types, but commercial segmentation requires additional account / ownership / operator context.

### Git / GitHub
- Created GitHub repository:
  `Sade65/geoscan-berlin-opportunity-screener`
- Added `origin`
- Pushed `main`
- Working tree clean at end of session.

### Next session
1. Test Berlin monument / heritage WFS.
2. Add geospatial enrichment to the 30 candidates.
3. Explore features such as:
   - heritage status
   - site/building complexity
   - nearby structure count
   - OSM building levels where available
   - operator repetition / portfolio signal
4. Re-test ALKIS when available.
5. Only after enrichment, reduce toward ~20 strong candidates and begin transparent opportunity scoring.

### Current project status
Candidate-generation pipeline working.

Next milestone:
**turn the 30-candidate pool into a richer geospatial opportunity dataset before doing manual account research.**