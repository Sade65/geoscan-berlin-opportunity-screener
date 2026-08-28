# Methodology and Assumptions

## 1. Objective

Build a small, defensible Berlin market-entry screener for Scan-to-BIM opportunities using scalable open geospatial data first, then selective commercial research only for the strongest or most informative candidates.

The objective is not to prove customer intent.

The objective is to produce explicit business-development hypotheses that can be tested.

## 2. Conceptual opportunity framework

**Opportunity attractiveness is approximately driven by:**

**Need × Trigger × Portfolio multiplier × Value of certainty × Sales accessibility**

divided by

**Capture difficulty × Procurement friction**

This informed the project design.

The implemented shortlist measures only a transparent subset because unsupported precision would be less credible than explicit unknowns.

## 3. End-to-end method

### Stage 1: OpenStreetMap discovery

Query Berlin for deliberately selected existing-asset archetypes:

- hospitals
- universities
- stadiums and venues
- shopping centres
- museums and heritage assets

After query tightening:

- 568 raw features
- 543 named assets

### Stage 2: Candidate-universe filtering

- keep named and semantically relevant assets
- reproject to EPSG:25833 for metric calculations
- calculate OSM site area as a rough scale proxy
- classify assets into archetypes
- apply practical scale and relevance filtering

Result:

- 217 candidate assets

### Stage 3: Balanced 30-site pool

Create a manageable working set:

- 8 hospitals and healthcare sites
- 6 university campuses
- 6 stadium and venue sites
- 5 shopping centres
- 5 museum and heritage sites

Initial selection within archetypes used OSM site area as a cheap scale proxy.

Important:

`osm_area_m2` is not automatically a building footprint.

### Stage 4: OSM building enrichment

For the 30 candidates derive signals such as:

- mapped building count
- levels where available
- median and maximum levels
- total mapped building footprint
- coverage ratio
- operator repetition signal

### Stage 5: ALKIS availability and validation

The Berlin ALKIS WFS initially returned an HTML maintenance page.

Decision:

Continue with an OSM-first pipeline rather than block the project.

When ALKIS returned:

1. inspect `GetCapabilities`
2. identify `alkis_gebaeude:gebaeude`
3. retrieve a small sample
4. inspect useful fields
5. test one real candidate
6. scale only after validation

Useful fields included:

- `uuid`
- `aog`
- `bezgfk`
- `bezbat`
- geometry

### Stage 6: TU Berlin multipart correction

TU Berlin exposed an important spatial-query issue.

The OSM relation contains nine disconnected polygon components.

A single bbox around the entire relation covered roughly 1.6 km by 7.1 km and hit the configured WFS limit of 5,000 records.

Because retrieval happens before local intersection filtering, that created a truncation risk.

Correction:

- query each component separately
- filter returned ALKIS objects to the true component geometry
- clip geometry to the component
- merge component results
- deduplicate using official `uuid`

Result:

- initial result: 277 intersecting ALKIS objects
- corrected result: 353 unique intersecting ALKIS objects

### Stage 7: Full ALKIS enrichment

The component-wise approach was generalised to all 30 candidates.

Final run:

- 28 successful candidates
- 2 API/format failures

Failures were treated as unknown/error, not low complexity.

### Stage 8: Physical-complexity screen

Use four transparent within-sample signals:

- ALKIS object count
- max above-ground storeys
- ALKIS function diversity
- OSM site scale

Convert each to a percentile rank within the 30-site sample and average equally.

Purpose:

> identify which sites deserve more expensive commercial research

Not:

> predict which organisation will buy

### Stage 9: Selective commercial enrichment

Choose eight strategically varied finalists rather than simply the top eight physical scores.

Reason:

Different account and procurement structures provide more commercial information than repeatedly researching several sites from the same organisational environment.

For each finalist research:

- owner/operator
- why-now trigger
- portfolio multiplier
- accessibility
- pilot hypothesis
- key unknown
- source

### Stage 10: Value-accessibility matrix

Use:

- physical suitability: 0 to 5
- trigger: 0 to 5
- portfolio: 0 to 5
- accessibility: 0 to 5

Potential value:

`physical + trigger + portfolio`

Accessibility stays separate.

This preserves the difference between:

- high-value strategic accounts
- potentially easier early opportunities

## 4. Assumptions register

| Assumption or proxy | Why it is used | Evidence basis | Confidence | Limitation |
|---|---|---|---|---|
| Physical complexity can increase Scan-to-BIM relevance | Existing-condition capture becomes more useful where geometry and interfaces are harder to document | Industry logic plus OSM/ALKIS observations | Medium-high | Complexity does not prove demand |
| Active renovation increases relevance | Existing-condition information becomes actionable when physical change is imminent | Public project evidence for finalists | High | Project may already have an incumbent supplier |
| Portfolio scale increases account attractiveness | A successful pilot may replicate across multiple similar assets | B2B account logic plus researched portfolio evidence | High | Procurement may not be centralised |
| Value of certainty can be high in healthcare, labs, and technical estates | Errors can create clashes, rework, delay, or operational disruption | Scan-to-BIM use-case logic | Medium-high | Existing documentation quality is unknown |
| Private ownership may improve accessibility | Some private accounts may have shorter or less formal supplier paths | Commercial proxy | Medium | Private procurement can still be formal |
| Public/institutional status may increase procurement friction | Formal procedures, thresholds, frameworks, and approvals are more likely | German procurement context | Medium-high | Public accounts can still have accessible pilot routes |
| OSM site area is a scale proxy | Cheap and consistent across candidate types | Direct observation | Medium | Site polygon may include open space |
| ALKIS adds more authoritative physical context | Official functions, storeys, geometry, and UUID improve validation | Direct observation | High | Object count includes building parts |
| ALKIS object count indicates articulation, not literal buildings | Official objects can reflect building parts and complex physical structure | Direct observation | Medium | Modelling can differ between assets |
| Missing data is unknown | Absence in open data is not evidence of absence | Methodological principle | High | Requires later validation |
| OSM/ALKIS semantic agreement is reassuring | Independent datasets agreeing on broad asset type reduces some classification risk | Direct observation | Medium-high | One "primary" ALKIS function can mislead for mixed sites |
| High profile can create reference value | Recognisable projects may help future sector sales | Commercial hypothesis | Medium | Reference value was not included in the main value score |

## 5. German-market procurement assumption

The model does not assume:

"private equals easy"

or:

"public equals impossible"

The narrower working assumption is:

> Public-sector and public-institutional opportunities in Germany are more likely to involve formal procurement procedures, framework agreements, thresholds, and multi-stage administrative processes. This can increase expected sales friction compared with some private accounts.

The OECD Economic Survey Germany 2025 identifies administrative burden and public-procurement simplification as relevant areas for improving investment and competition.

Reference:

https://www.oecd.org/en/publications/oecd-economic-surveys-germany-2025_39d62aed-en.html

This is only a provisional accessibility prior.

Real procurement routes must be validated account by account.

## 6. Evidence categories

### Observed

Examples:

- OSM asset type
- OSM geometry
- ALKIS building function
- ALKIS storeys
- official project announcement
- published portfolio size

### Proxy

Examples:

- physical-complexity index
- OSM site area
- accessibility score

### Commercial hypothesis

Examples:

- a Helios pilot could replicate across its clinic portfolio
- recurring fit-outs at a mall may create repeat reality-capture value
- BIM Berlin may be a strategic public-estate account

### Unknown

Examples:

- incumbent supplier
- current BIM completeness
- framework-contract status
- internal buying intent
- exact sales cycle
- willingness to run a pilot

## 7. Why the model stays simple

The project deliberately avoids:

- fake machine-learning prediction
- excessive geometry metrics
- unsupported precision
- automated ownership claims
- treating missing data as zero

The final model is designed to be explainable, auditable, and useful as a first commercial conversation.
