# Berlin Scan-to-BIM Opportunity Screener

## Purpose

This project explores a practical market-entry question:

> Can open geospatial data help narrow Berlin into a small set of commercially testable Scan-to-BIM account and asset hypotheses?

It is a preliminary business-development screener.

It is not a purchase-probability model, and it does not claim that any shortlisted organisation currently intends to buy Scan-to-BIM services.

## Core logic

The project deliberately separates two questions:

1. Where might accurate existing-condition capture create meaningful technical value?
2. Which of those opportunities also look commercially actionable?

The conceptual decision framework is:

**Opportunity attractiveness is approximately driven by:**

**Need × Trigger × Portfolio multiplier × Value of certainty × Sales accessibility**

divided by

**Capture difficulty × Procurement friction**

This is a commercial reasoning framework, not a literal fitted equation.

## Funnel

The implemented workflow is:

1. OpenStreetMap discovery of relevant Berlin asset types
2. Named-asset filtering
3. Archetype classification and rough scale filtering
4. Balanced 30-site screening pool
5. OSM building and site enrichment
6. Berlin ALKIS validation and official building enrichment
7. Transparent physical-complexity screening
8. Selective commercial research for eight finalists
9. Value versus accessibility matrix

## Current funnel results

- 568 raw OSM features after category tightening
- 543 named assets
- 217 relevant candidate assets
- 30 balanced screening candidates
- 28 of 30 candidates successfully enriched in the final ALKIS run
- 8 account and site hypotheses commercially enriched

## Main data sources

### OpenStreetMap

Used for:

- scalable candidate discovery
- named-site identification
- broad asset archetype
- candidate geometry
- initial physical enrichment

### Berlin ALKIS WFS

Used for official building-level enrichment including:

- building function
- above-ground storeys
- building and building-part objects
- geometry
- official UUID

### Targeted public-source research

Used only after physical screening for the final eight account hypotheses.

Research fields include:

- owner or operator
- why-now renovation or modernization trigger
- portfolio multiplier
- provisional sales accessibility
- bounded pilot hypothesis
- key unknown
- evidence source

## Important technical learning

### ALKIS outage

At the beginning of the project the Berlin ALKIS WFS returned an HTML maintenance page.

The project therefore continued with an OSM-first pipeline rather than blocking on one unavailable source.

When ALKIS returned, `GetCapabilities` was inspected and the correct feature type was identified:

`alkis_gebaeude:gebaeude`

### TU Berlin multipart geometry

TU Berlin was represented in OSM as a `MultiPolygon` with nine disconnected components.

A naive bounding-box request around the entire relation covered roughly 1.6 km by 7.1 km and returned exactly the configured WFS limit of 5,000 records before local intersection filtering.

The method was corrected to:

1. query each disconnected component separately
2. filter ALKIS features to the actual component
3. clip geometry to the component
4. merge the results
5. deduplicate using official ALKIS UUID

The TU Berlin result increased from 277 to 353 unique intersecting ALKIS objects.

This showed that a technically successful API response was not necessarily a complete retrieval.

## Physical-complexity screen

The implemented physical screen uses four transparent relative signals:

- ALKIS object complexity
- maximum above-ground storeys
- diversity of official ALKIS building functions
- OSM site scale

Each is percentile-ranked within the 30-site screening pool and averaged equally.

The physical index is a prioritisation heuristic only.

It does not represent customer intent or purchase probability.

## Commercial shortlist

Eight strategically varied finalists were researched rather than simply taking the eight highest physical scores.

For each finalist the project records:

- physical suitability
- why-now trigger
- portfolio expansion potential
- sales accessibility
- pilot hypothesis
- key unknown

The final matrix keeps potential value and accessibility separate.

Potential value is represented as:

`physical score + trigger score + portfolio score`

Accessibility remains its own 0 to 5 axis.

## Main commercial insight

Physical complexity and commercial attractiveness are not the same thing.

Examples:

- Charité and TU Berlin appear extremely valuable technically but likely have greater procurement friction.
- Helios combines strong hospital suitability, an active trigger, large portfolio replication potential, and a private buyer environment.
- HGHI / Mall of Berlin has lower physical complexity than major hospitals or universities but rises commercially because of active repositioning, repeated fit-outs, portfolio leverage, and a clearer private commercial structure.
- BIM Berliner Immobilienmanagement may offer very large strategic portfolio value but likely carries significant public-procurement friction.
- Olympiastadion is retained mainly as a lighthouse and reference opportunity.

## Limitations

- OSM site polygons are screening geometries, not cadastral ownership boundaries.
- `osm_area_m2` can represent a campus or facility boundary rather than a building footprint.
- ALKIS object count is not equivalent to ordinary building count because building parts are included.
- ALKIS area sums are supporting measures, not guaranteed canonical asset footprints.
- Physical complexity does not prove demand.
- Public versus private status is only a procurement-accessibility proxy.
- Private organisations can still have highly formal procurement.
- Public organisations can sometimes have straightforward pilot or framework routes.
- Missing open data is treated as unknown, not zero.
- Current BIM maturity, incumbent suppliers, framework agreements, buying authority, and actual purchase intent remain largely unknown.

## Presentation package

See:

`final/`

The main visual is:

`final/figures/value_access_matrix.png`

The main shortlist is:

`final/data/commercial_shortlist.csv`

## Next commercial validation step

A real business-development follow-up would validate:

- incumbent survey and Scan-to-BIM suppliers
- procurement routes and framework contracts
- actual buyer and budget owner
- current renovation packages
- whether a small pilot can be commissioned
- quality of existing BIM and as-built information

The project succeeds if it turns a large Berlin asset universe into a small number of explicit, testable business-development hypotheses.
