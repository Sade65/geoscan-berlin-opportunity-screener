# Technical Notes

## CRS

Metric geometry calculations use EPSG:25833, ETRS89 / UTM zone 33N.

## OSM candidate geometry

Candidate geometry can represent:

- an individual building
- a facility boundary
- a campus
- a multipart site relation

Therefore `osm_area_m2` is interpreted as a site-scale proxy unless geometry semantics confirm a building footprint.

## ALKIS interpretation

Useful official fields include:

- `uuid`
- `aog`
- `bezgfk`
- `bezbat`
- geometry

Important:

ALKIS includes building parts.

Therefore `alkis_object_count` must not be described as a literal count of independent buildings.

## Spatial-query logic

For candidate enrichment:

1. transform candidate geometry to EPSG:25833
2. split MultiPolygon candidates into components
3. retrieve ALKIS objects using each component bbox
4. filter returned objects by actual geometry intersection
5. clip geometry to the component
6. merge component results
7. remove duplicate official objects using `uuid`

## Physical-complexity index

Within-sample percentile ranks are calculated for:

- ALKIS object count
- maximum above-ground storeys
- number of unique ALKIS building functions
- OSM site area

Their equal-weight mean creates the physical screen.

Percentiles make variables with different units comparable without pretending that their raw units are economically equivalent.

## Commercial shortlist

The commercial shortlist converts the physical index to a coarse 0 to 5 band and adds researched 0 to 5 scores for:

- why-now trigger
- portfolio multiplier
- accessibility

Potential value:

`physical + trigger + portfolio`

Accessibility stays separate for the final matrix.

## Technical caveats

- ALKIS WFS can return transient error or non-GeoJSON responses.
- Two candidates failed in the final all-candidate ALKIS run.
- Site geometry is not ownership geometry.
- Area interpretation depends on geometry semantics.
- Open web evidence changes over time.
