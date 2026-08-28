# 5 to 7 Minute Presentation Flow

## Slide 1: Business question
Target: 35 to 45 seconds

**Finding Berlin Scan-to-BIM low-hanging fruit**

Say:

"I wanted to test whether scalable public data could reduce Berlin into a small set of commercially meaningful Scan-to-BIM account hypotheses."

"I deliberately did not try to predict who will buy. I first screened for technical relevance, then separately tested commercial plausibility."

## Slide 2: Commercial decision framework
Target: 40 to 50 seconds

Show:

**Opportunity attractiveness is approximately driven by:**

**Need × Trigger × Portfolio multiplier × Value of certainty × Sales accessibility**

divided by

**Capture difficulty × Procurement friction**

Say:

"This is not a literal equation. It is the reasoning framework I used to avoid assuming that the biggest or most complex site is automatically the best customer."

Key point:

**Potential value and sales accessibility remain separate.**

## Slide 3: Data funnel
Target: 60 to 70 seconds

```mermaid
flowchart LR
    A["OSM discovery<br/>568 raw"] --> B["Named assets<br/>543"]
    B --> C["Relevant universe<br/>217"]
    C --> D["Balanced pool<br/>30"]
    D --> E["OSM enrichment"]
    E --> F["ALKIS enrichment"]
    F --> G["Physical screen"]
    G --> H["Commercial research<br/>8 finalists"]
    H --> I["Value vs access matrix"]
```

Say:

"OSM gave me scalable discovery and semantic/site context. ALKIS became the more authoritative building-level enrichment source. Manual commercial research was deliberately postponed until I had only eight candidates."

## Slide 4: Technical challenge and correction
Target: 55 to 65 seconds

Three points:

### ALKIS initially unavailable
The service returned an HTML maintenance page.

Response:
continue with the OSM-first workflow instead of blocking the project.

### WFS recovery
Inspect `GetCapabilities` and identify:

`alkis_gebaeude:gebaeude`

### TU Berlin multipart problem
Nine disconnected components.

One combined bbox covered roughly 1.6 km by 7.1 km and hit the 5,000-record WFS limit.

Correction:
query components separately and deduplicate by UUID.

Result:
277 to 353 unique intersecting ALKIS objects.

Key sentence:

"That was a useful reminder that a successful API request does not automatically mean the retrieval is complete."

## Slide 5: Physical screen
Target: 40 to 50 seconds

Four transparent signals:

- ALKIS object complexity
- max above-ground storeys
- function diversity
- OSM site scale

Strong physical examples included:

- TU Berlin
- Charité
- Vivantes
- Helios

Transition:

"But this is where I stopped treating geometry as the commercial answer."

## Slide 6: Commercial enrichment
Target: 55 to 65 seconds

Research only eight finalists for:

- owner/operator
- why now
- portfolio multiplier
- accessibility
- pilot hypothesis
- key unknown

Examples:

**Helios**
Strong hospital suitability, active project trigger, large clinic portfolio, private commercial environment.

**HGHI / Mall**
Lower physical score, but active repositioning, frequent fit-out change, and clearer private commercial accessibility.

**Charité / TU**
Very high need and strong triggers, but likely greater procurement friction.

Key sentence:

"The commercial layer materially reordered the priorities, which is exactly what I wanted the project to test."

## Slide 7: Opportunity matrix and conclusion
Target: 60 to 80 seconds

Show:

`figures/value_access_matrix.png`

Interpret:

### Low-hanging-fruit hypotheses
- Helios
- HGHI / Mall

### Strong opportunities, access to validate
- Vivantes
- Campus Berlin-Buch

### Strategic accounts
- Charité
- TU Berlin
- BIM Berlin

### Lighthouse/reference
- Olympiastadion

Close:

"My conclusion is not that these organisations will buy. It is that open geospatial data can cheaply reduce the search space, while selective commercial enrichment can distinguish technically attractive assets from accounts that may actually be worth pursuing first."

"The next step would be to validate incumbent suppliers, procurement routes, current project interfaces, and the actual buyer for existing-condition information."

# One-slide methodology flow for PowerPoint

Use nine horizontal boxes:

**Business question**

→ **OSM discovery**

→ **543 named assets**

→ **217 candidates**

→ **30-site pool**

→ **OSM + ALKIS enrichment**

→ **physical screen**

→ **8 commercial deep dives**

→ **value/access matrix**

Small callout below ALKIS:

**Maintenance outage → OSM-first continuation → WFS restored → multipart query correction**

Small callout below commercial research:

**Owner | Trigger | Portfolio | Accessibility | Pilot | Unknown**
