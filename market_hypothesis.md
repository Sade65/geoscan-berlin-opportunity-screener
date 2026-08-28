# Berlin Scan-to-BIM Opportunity Screener

## 1. Project Question

Which Berlin account–asset combinations appear to offer strong Scan-to-BIM / Digital Twin value while remaining realistically approachable as early GeoScan opportunities?

This is a market-screening exercise, not a sales-prediction model.

The purpose is to narrow a large real-estate market into a manageable set of commercially testable hypotheses.

---

## 2. GeoScan Value Hypothesis

Scan-to-BIM / Digital Twin services are likely to create more value where existing buildings have one or more of the following characteristics:

- complex existing geometry
- significant MEP / HVAC / facility-management requirements
- renovation or refurbishment activity
- costly or disruptive manual surveying
- incomplete or outdated existing-condition documentation
- heritage / preservation constraints
- energy-retrofit requirements
- multiple technical stakeholders
- compliance or inspection requirements
- potential for repeat use across a property portfolio

Not all of these factors can be measured using public data.

---

## 3. Initial Customer asset_archetypes

### asset_archetype 1 — Complex Operational Assets With Identifiable Operators

Examples:
- stadiums and arenas
- exhibition / convention facilities
- commercial campuses
- shopping centres
- industrial facilities
- large healthcare / technical facilities

Hypothesis:

These assets may combine high Scan-to-BIM value with relatively clear ownership/operator structures and the possibility of a bounded pilot project.

---

### asset_archetype 2 — Portfolio Managers With Retrofit / Energy / Lifecycle Obligations

Examples:
- BIM Berliner Immobilienmanagement
- large institutional property managers
- public real-estate portfolios
- universities / hospital portfolios
- large corporate property portfolios

Hypothesis:

Portfolio managers may offer unusually high repeat-business potential because Scan-to-BIM workflows could potentially be reused across many buildings.

However, public procurement and existing supplier relationships may make some of these accounts strategically valuable but difficult to access.

---

### asset_archetype 3 — Heritage / Renovation-Sensitive Assets With an Active Trigger

Examples:
- listed buildings undergoing renovation
- historically significant institutional buildings
- complex older buildings with restoration requirements

Hypothesis:

These assets may have unusually strong documentation and renovation-planning needs, but the market may be fragmented and repeatability may be lower.

---

## 4. Screening Framework

The project will evaluate opportunities along two separate dimensions.

### A. GeoScan Value

Factors:

1. Existing-condition / retrofit need — 30%
2. Operational / technical complexity — 25%
3. Physical survey burden / scale — 20%
4. Portfolio / repeat-business leverage — 15%
5. Compliance / energy / heritage pressure — 10%

Each factor will use a simple ordinal rating:

- 0 = weak / no evidence
- 1 = moderate / uncertain
- 2 = strong evidence

The resulting score represents relative screening priority only.

It does NOT represent purchase probability.

### B. Sales Accessibility

Factors:

1. Procurement simplicity — 35%
2. Buyer / operator identifiability — 25%
3. Current renovation / operational trigger — 25%
4. Pilotability — 15%

Again:

- 0 = weak / difficult
- 1 = moderate / uncertain
- 2 = strong / favourable

---

## 5. Opportunity Matrix

Candidates will ultimately be classified into four categories:

### High Value / High Accessibility
Low-hanging fruit

### High Value / Low Accessibility
Strategic accounts

### Low Value / High Accessibility
Opportunistic

### Low Value / Low Accessibility
Ignore

---

## 6. Evidence Categories

### A. PUBLIC-DATA OBSERVED

Potential variables:

- footprint area
- number of storeys
- approximate scale = footprint × storeys
- building / use type
- heritage status
- district
- location
- site / campus context where useful

### B. MANUALLY RESEARCHED

For shortlisted candidates only:

- asset name
- owner
- operator
- facility manager
- organisation type
- portfolio size / repeat potential
- known refurbishment activity
- energy-retrofit activity
- operational use
- procurement structure
- public evidence source

### C. INFERRED OR UNKNOWN

Do not pretend we know:

- quality of existing plans
- current BIM maturity
- whether a 3D scan already exists
- existing scanning / BIM supplier
- allocated project budget
- internal buying intent
- willingness to change suppliers
- exact sales cycle

---

## 7. Candidate Funnel

3 asset_archetype hypotheses

→ semantically relevant Berlin assets

→ official geospatial enrichment

→ approximately 20–30 candidate opportunities

→ approximately 8–10 manually researched shortlist opportunities

→ 5–8 organisations worth further investigation

The project will NOT attempt to rank the complete Berlin building stock.

---

## 8. Non-Goals

This v0.1 will NOT include:

- buyer-purchase prediction
- private ownership inference at scale
- full Berlin LoD2 processing
- point-cloud processing
- machine-learning classifiers
- deep learning
- SaaS development
- interactive web application development
- exhaustive Berlin real-estate analysis
- large-scale web scraping
- automated contact enrichment

---

## 9. Success Criterion

The project succeeds if it helps answer:

> Where should GeoScan investigate first, and why?

The objective is commercially useful prioritisation, not technical sophistication.
---

## 10. Implemented v0.1 Approach and Evolved Commercial Framework

The original framework above was intentionally defined before the data work.

During implementation, the project evolved toward a simpler and more defensible structure.

### 10.1 Working commercial opportunity framework

The final conceptual logic is:

**Opportunity attractiveness is approximately driven by:**

**Need × Trigger × Portfolio multiplier × Value of certainty × Sales accessibility**

divided by

**Capture difficulty × Procurement friction**

This is not implemented as a literal mathematical equation.

It is a decision framework that explains which factors should influence business-development priority.

### 10.2 Why the implemented model is simpler than the original planned score

The project did not have labelled data showing who purchases Scan-to-BIM services.

Therefore the final v0.1 deliberately avoids false precision.

The implemented process uses:

1. a transparent physical-complexity screen
2. selective commercial enrichment
3. a value versus accessibility matrix

### 10.3 Implemented physical-complexity screen

The physical screen uses four within-sample percentile signals:

- ALKIS object count
- maximum above-ground storeys
- ALKIS building-function diversity
- OSM site scale

Their equal-weight average is used only to decide which sites deserve more expensive manual research.

### 10.4 Implemented commercial enrichment

For eight strategically varied finalists, the following fields were researched:

- owner or operator
- active renovation or modernization trigger
- portfolio multiplier
- sales accessibility
- bounded pilot hypothesis
- key unknown
- evidence source

The finalists were deliberately not selected as the simple top eight physical scores.

The goal was to test different account and procurement hypotheses while avoiding repetitive research on multiple sites from the same organisational environment.

### 10.5 Final scorecard

The final shortlist uses four visible 0 to 5 dimensions:

- physical suitability
- why-now trigger
- portfolio potential
- accessibility

Potential GeoScan value is represented as:

`physical + trigger + portfolio`

Accessibility remains separate.

This preserves the distinction between:

- high-value strategic accounts
- potentially easier low-hanging-fruit accounts

### 10.6 Public versus private procurement assumption

Public-sector status is treated as a provisional indicator of higher procurement friction, not as a hard rule.

The narrower reasoning is:

- public-sector and public-institutional buying in Germany is more likely to involve formal procurement procedures, frameworks, thresholds, and multi-stage administrative processes
- this can lengthen supplier-entry paths compared with some private accounts
- private ownership does not guarantee easy procurement
- public ownership does not guarantee difficult procurement

The OECD Economic Survey Germany 2025 identifies administrative burden and public-procurement simplification as relevant areas for improving investment and competition.

This assumption remains account-specific and must be validated in real business development.

Reference:

https://www.oecd.org/en/publications/oecd-economic-surveys-germany-2025_39d62aed-en.html

### 10.7 Final interpretation principle

The final model should always distinguish:

**Observed fact**

from

**Proxy**

from

**Commercial hypothesis**

from

**Unknown**

Missing information is never treated as evidence that a factor is absent.
