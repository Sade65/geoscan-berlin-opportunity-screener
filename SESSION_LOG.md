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

## 2026-08-25/26 — ALKIS restored and first authoritative candidate validation

### Completed
- Re-tested the official Berlin ALKIS building WFS after the earlier maintenance outage.
- `GetCapabilities` succeeded and exposed the correct feature type: `alkis_gebaeude:gebaeude`.
- Confirmed official ALKIS attributes including building function (`bezgfk`), above-ground storeys (`aog`), underground storeys (`aug`), building/building-part type (`bezbat`), condition (`bezzus`), area and official UUID.
- Successfully enriched the real TU Berlin candidate with official ALKIS objects.

### TU Berlin initial ALKIS result
- 277 intersecting ALKIS building/building-part objects
- 263 with above-ground storey information
- median above-ground storeys: 3
- maximum above-ground storeys: 21
- total intersecting ALKIS area: approximately 181,160 m2
- 54 objects officially classified as university buildings
- other functions included underground garages, workshops, offices, storage, parking and commercial/industrial uses

### Important methodological finding
The OSM TU Berlin candidate is a `MultiPolygon` with 9 disconnected components. Its combined bbox is approximately 1.6 km wide x 7.1 km tall. The naive single-bbox ALKIS request therefore returned exactly the configured `COUNT=5000`, creating a truncation risk before local intersection filtering.

### Correction
Changed the candidate-level ALKIS test to query each disconnected polygon component separately, filter and clip ALKIS objects to each component, merge the results, and deduplicate by official ALKIS `uuid`.

### Why this matters
The hybrid architecture is now supported by a real test:
- OSM is useful for semantic discovery of named assets and archetypes.
- ALKIS is stronger for authoritative building geometry, functions and storey information.

This does not prove TU Berlin is a customer. It provides objective evidence of physical and functional complexity that justifies further commercial investigation for Scan-to-BIM.

## 2026-08-26 to 2026-08-28 - Full ALKIS Enrichment, Physical Ranking, and Commercial Shortlist

### Goal
Move from one validated ALKIS test case to a complete 30-site physical screen, then add only the minimum commercial research needed to produce an interview-ready market-entry shortlist.

### Full ALKIS enrichment
- Generalised the corrected multipart ALKIS logic from TU Berlin to the full 30-site screening pool.
- Queried disconnected polygon components separately.
- Filtered returned official ALKIS objects to the actual candidate component.
- Clipped object geometry to the candidate component.
- Merged component results and deduplicated with official ALKIS `uuid`.
- Added per-candidate metrics including:
  - ALKIS object count
  - number of objects with above-ground storeys
  - median above-ground storeys
  - maximum above-ground storeys
  - total intersecting ALKIS area
  - primary official building function
  - number of distinct official building functions
  - truncation warning status

### Full-run result
- 28 of 30 screening candidates enriched successfully.
- 2 candidates returned WFS/API format errors.
- Those two failures were treated as unknown/error states rather than as low-complexity observations.

### Sanity-check interpretation
The project explicitly distinguished:
- a WFS bbox, which is only a retrieval window
- an OSM candidate polygon, which is a screening site boundary
- ALKIS building and building-part geometry, which is official physical-object data

Important interpretation rules:
- the bbox is never interpreted as the campus or building footprint
- OSM candidate geometry can represent a campus or facility relation rather than one building
- ALKIS object count is not ordinary building count because official building parts can be separate objects
- ALKIS intersecting-area sums are supporting metrics rather than guaranteed canonical asset footprints

### Physical-complexity ranking
Created `src/build_physical_ranking.py`.

The implemented physical screen uses four transparent within-sample percentile metrics:
1. ALKIS object count
2. maximum above-ground storeys
3. number of distinct ALKIS building functions
4. OSM site area

The four percentile ranks are averaged equally into `physical_complexity_index`.

This index is explicitly interpreted as:
- a relative physical screening heuristic
- not a probability
- not a final sales ranking

### Leading physical candidates
The physical screen placed major universities and healthcare campuses near the top.

Examples included:
- Technische Universität Berlin
- Charité Campus Virchow Klinikum
- Campus Charité Mitte
- Freie Universität Berlin
- Vivantes Klinikum Neukölln
- Charité Campus Benjamin Franklin
- Humboldt-Universität Campus Nord
- HELIOS Klinikum Berlin Buch
- Campus Berlin-Buch

### Key methodological insight
Physical complexity is not equivalent to commercial opportunity.

A technically complex site may:
- have no current project trigger
- already have excellent BIM/as-built information
- be locked into existing supplier frameworks
- have a long procurement cycle

A somewhat less complex site may be more attractive if it has:
- an active renovation or retrofit
- a clear buyer/operator
- frequent physical change
- easier procurement
- strong portfolio replication potential

### Why the commercial shortlist was not simply the top eight physical scores
The final manual-research set was deliberately strategically varied.

For example:
- Helios was high in the global physical ranking but outside the diagnostic "top 3 healthcare" display.
- It was still selected for commercial research because it represented an important private multi-hospital operator hypothesis.
- Researching several additional Charité sites would have provided less incremental commercial information than comparing Charité, Vivantes, and Helios.

The "top 3 per archetype" output was therefore a diagnostic view, not a selection gate.

### Final eight commercial research hypotheses
Selected:
- HELIOS Klinikum Berlin Buch / Helios
- Mall of Berlin / HGHI
- Vivantes Klinikum Neukölln / Vivantes
- Charité Campus Virchow / Charité
- Technische Universität Berlin
- Campus Berlin-Buch
- Olympiastadion Berlin
- Deutsches Technikmuseum with BIM Berliner Immobilienmanagement as the strategic account hypothesis

### Commercial research fields
For each finalist, researched:
- owner/operator
- why-now trigger
- portfolio multiplier
- provisional sales accessibility
- bounded pilot hypothesis
- important unknown
- public evidence source

### Evolved commercial framework
The project adopted the conceptual framework:

**Opportunity attractiveness is approximately driven by:**

**Need × Trigger × Portfolio multiplier × Value of certainty × Sales accessibility**

divided by

**Capture difficulty × Procurement friction**

This is a decision framework, not a literal fitted equation.

### Procurement and German-market awareness
Public-sector status was treated as a provisional accessibility proxy.

Reasoning:
- German public-sector and public-institutional opportunities are more likely to involve formal procurement procedures, framework agreements, thresholds, and multi-stage administrative processes.
- This can create longer supplier-entry paths than some private-sector opportunities.
- The assumption is not absolute.
- Private procurement can still be formal and slow.
- Public accounts can still have accessible pilots, direct-award routes, or existing frameworks.

The model therefore treats public/private status as one input into expected procurement friction, not as a deterministic rule.

### Final commercial scorecard
Implemented `src/build_commercial_shortlist.py`.

Visible dimensions:
- physical suitability: 0 to 5
- why-now trigger: 0 to 5
- portfolio potential: 0 to 5
- sales accessibility: 0 to 5

Potential value is represented as:

`physical + trigger + portfolio`

Accessibility stays separate.

A total score exists only as a sorting aid and is not treated as buying probability.

### Current commercial interpretations

#### Low-hanging-fruit hypotheses
**Helios**
- strong healthcare physical suitability
- active building-change trigger
- large multi-clinic portfolio
- private commercial environment
- plausible pilot around an existing/new-building interface

**HGHI / Mall of Berlin**
- lower physical score than major hospital/university campuses
- active repositioning and tenant-space change
- repeated fit-out potential
- private commercial operator
- portfolio leverage

#### Strong opportunities where accessibility should be validated
**Vivantes**
- high healthcare complexity
- major active transformation
- large hospital network
- likely more formal procurement environment

**Campus Berlin-Buch**
- research/laboratory environment
- expansion context
- identifiable campus operator
- multiple possible follow-on sites

#### Strategic accounts
**Charité**
- very high potential value
- strong development trigger
- multi-campus portfolio
- likely institutional procurement friction

**TU Berlin**
- strongest physical-complexity result
- unusually strong renovation need
- public/institutional buying environment

**BIM Berliner Immobilienmanagement / Technikmuseum**
- potentially exceptional public-estate portfolio leverage
- relevant existing-building and modernization context
- likely public framework/procurement constraints

#### Lighthouse/reference opportunity
**Olympiastadion Berlin**
- high recognisability and reference value
- ongoing refurbishment context
- lower portfolio multiplier

### Final opportunity matrix
Created `src/plot_opportunity_matrix.py`.

Matrix axes:
- Y: potential GeoScan value, 0 to 15
- X: sales accessibility, 0 to 5

Quadrants:
- high value / higher access: low-hanging-fruit hypotheses
- high value / lower access: strategic or access-constrained
- lower value / higher access: opportunistic
- lower value / lower access: lower priority

Important:
The matrix contains preliminary screening hypotheses, not customer predictions.

### Final project decision
Freeze the model.

No additional feature engineering is required for the interview sample unless a factual error is discovered.

Remaining work:
- consolidate documentation
- preserve methodology and assumptions
- package final outputs
- prepare concise 5 to 7 minute presentation
- shift interview preparation toward self-introduction, CV, behavioural questions, and CEO-style discussion
