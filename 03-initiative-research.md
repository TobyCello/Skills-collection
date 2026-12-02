# Step 4: Initiative inventory and market scan

Purpose: a register of 20-35 merged initiatives. Each one has a verified current state, a clear AI mechanism, evidence of what the market offers and achieves, and an honest statement of what is new versus today.

This step decides credibility. An executive audience already knows the concepts. It judges the case on three things:
- whether it knows what the company does today;
- whether it knows what the market can actually deliver;
- whether it names what is genuinely new.

## 4.1 Generate the long list (aim for 40-80 raw ideas)

Work through all ten sources; each tends to surface ideas the others miss.

1. **Gap table.** At least one idea for every gap with a money value.
2. **Lever x process grid.** For every cell, ask "which decision here is made by rule of thumb today?"
3. **Value-of-one-point table.** The biggest sensitivities get the most ideas.
4. **Customer journey.** At each moment, ask what the customer waits for, pays for, or gets wrong. Journey templates are in `08-story-and-deliverables.md`.
5. **Management signals.** Published targets, named programs, earnings-call pain points, analyst questions.
6. **Risk factors and the management discussion.** Volatility drivers such as input cost, energy, labour, weather and interest rates become forecasting, hedging or pass-through ideas.
7. **Technology sweep.** For each family in `04-technology-and-solution-catalog.md`, ask where it would change a decision here.
8. **Cross-industry analogues.** See lens L5 below.
9. **Hiring signals.** Data, AI and automation job postings reveal programs already under way, the tools in use and the gaps.
10. **Customer and employee voice.** Reviews, forums and complaints; service failures point to cost to serve and churn.

## 4.2 Frame each idea as a decision

Use this pattern: "Decide <what> for <whom or where>, <how often>, using <signal>, instead of <today's rule>."

Example: "Decide the replenishment quantity for each customer site, daily, using consumption telemetry and a probabilistic forecast, instead of a fixed delivery schedule."

An idea that cannot be phrased as a decision (for example "build a data lake") is an enabler. It belongs in the Foundation row, not in the value initiatives.

## 4.3 Merge to 20-35 initiatives

- **Merge** two ideas when they share the same decision owner and core data, or improve the same KPI on the same pool through the same mechanism.
- **Keep separate** when they need different owners, different evidence, or different delivery waves.
- **Overlap group:** ideas that share a pool but make different decisions (for example routing, order consolidation and delivery fees, all acting on delivery cost). Keep them as separate initiatives in one group; step 5 sizes them with haircuts.
- **Too many or too few:**
  - More than 40 initiatives dilutes attention.
  - Fewer than 15 hides where the value comes from.
- **Name** each initiative by the outcome and the decision, for example "Cost-aware deal pricing", not by the technique ("Gradient boosting model").

## 4.4 The initiative card (one per initiative, feeds the register)

| Field | Content |
|---|---|
| ID, name | Short stable ID (letter for lever plus number) and an outcome name |
| Decision | The decision sentence from 4.2 |
| Problem today | What goes wrong and what it costs, with the baseline pool |
| What AI does | Mechanism in one or two sentences |
| Today | Current maturity (0-6) and practice, with a dated source |
| New because | The specific difference from today |
| Novelty class | Table stakes / catch-up / leading / frontier |
| Technique family and engine | From the catalog and the platform design |
| Lever, process area, pillar, journey step, wave, owner function | One primary value each (secondary tags are separate) |
| Data needed and availability | Internal, telemetry, external; gaps become foundation work |
| Market solution and build/buy/partner | Category, offering type, maturity, indicative cost |
| Evidence | Improvement range with source grade; resulting weight class |
| Feasibility | Five sub-scores and their average |
| Risks and dependencies | Including customer, regulatory and change risks |

## 4.5 Six-lens research protocol (every initiative)

Budget 15-30 minutes per initiative, and more for signature moves. Record every finding in the research log (4.11).

### L1. Company today (current state)

- **Question:** how is this decision made now: manually, by rules, in software, with analytics, with AI, or automatically?
- **Where to look:**
  - Company product and service pages, customer portals, mobile apps and app-store listings, brochures and spec sheets.
  - Annual report and management discussion, earnings calls, investor days, press releases, sustainability report.
  - Job postings (titles, required skills, named tools), patents, conference talks.
  - Vendor case studies naming the company as a reference customer.
- **Output:** current maturity on the ladder below, with source and access date.
- **Rule:** absence of evidence is not evidence of absence. Write: "No public evidence found (searched <sources>, <month year>); to confirm with management."

**Decision maturity ladder:**

| Level | Name | Description |
|---|---|---|
| 0 | None | Decision not made explicitly |
| 1 | Manual | Experience, spreadsheets |
| 2 | Digitised | System of record, standard reports |
| 3 | Descriptive | Dashboards, segment analytics |
| 4 | Predictive | Forecasts and scores in use |
| 5 | Prescriptive | Optimised recommendations in the workflow, human approval |
| 6 | Autonomous | Closed-loop execution with exception handling |

**Physical maturity ladder** (for decisions about physical assets):

| Level | Practice |
|---|---|
| a | Manual inspection and counting |
| b | Barcode or handheld scanning |
| c | Periodic sensor reads |
| d | Continuous telemetry |
| e | Connected with automatic identification and location (geofenced, contactless custody) |
| f | Robotic or autonomous inspection |
| g | Simulated before change (digital twin) |

### L2. Peers and competitors

- **Question:** what do 2-4 peers do, and what does the best-in-class company in an adjacent sector do? Who leads? What has been announced, piloted or scaled?
- **Output:**
  - Peer maturity per initiative, with sources.
  - The leader identified.
  - The company's position: behind, at par or ahead.

### L3. Market solutions

- **Question:** what can be bought or partnered?
- **Offering types:**
  - enterprise-suite module
  - specialist software
  - platform plus in-house build
  - hardware or connected-device service
  - managed service
  - consulting accelerator
- **Capture for each:**
  - maturity of the solution category
  - typical deployment time
  - pricing model (per user, per site or asset, subscription, share of value)
  - integration points and data requirements
  - lock-in and switching risk
- **Output:**
  - build / buy / partner, with the reason;
  - whether the capability is a commodity or differentiating;
  - an indicative one-time and run cost range.
- Keep vendor long-lists in the research log. Do not name vendors in client deliverables unless the user asks.

### L4. Technology readiness

- **Question:** which technique family and methods, and how proven are they?
- **Readiness scale:**

  | Level | Meaning |
  |---|---|
  | Proven at scale | Multiple production deployments in this industry |
  | Proven elsewhere | In production in other industries |
  | Pilot stage | Pilots exist, no scaled deployments |
  | Emerging | Research or isolated pilots |

- **Also record:**
  - Data needed versus available: transaction history depth, granularity, telemetry coverage, external feeds.
  - Known limitations: cold start, sparse or intermittent demand, explainability for pricing and credit, regulatory limits, connectivity at remote sites.

### L5. Cross-industry analogues

- **Question:** has another industry solved the same decision?
- **Transferable patterns:**

  | From | To |
  |---|---|
  | Airline and hotel revenue management | Capacity, delivery-slot and peak/off-peak service pricing |
  | Utility smart metering | Remote consumption telemetry and automatic replenishment |
  | Ride-hailing dynamic pricing and dispatch | Dynamic delivery windows and route-aware fees |
  | Retail markdown optimisation | Aged or slow-moving inventory pricing |
  | Consumer credit scoring | Business credit limits and payment terms |
  | E-commerce and streaming recommenders | Next best product or service for business accounts |
  | Insurance telematics | Usage-based service tiers and condition-based pricing |
  | Car-rental fleet utilisation | Returnable-asset and rental-fleet utilisation |
  | Aerospace and energy predictive maintenance and digital twins | Customer-site equipment and plants |
  | Real-estate option structures | Asset-light control of land, capacity or inventory |
  | Software land-and-expand and usage tiers | Managed-service tiers and expansion paths |
  | Grocery and e-commerce substitution logic | Product substitution when supply is short |

- **Output:** the analogue, what transfers, what does not, and any adaptation needed.

### L6. Quantified evidence

- **Question:** what results have been published? Capture the % improvement, scale, time to value, and context (industry, size, starting maturity).
- **Source grades:**

  | Grade | Source |
  |---|---|
  | A | The company's own data or pilot results; results disclosed in regulatory filings |
  | B | Peer disclosure with numbers (earnings call, investor day); independent academic or government study |
  | C | Independent analyst or consulting benchmark ranges |
  | D | Vendor case study or marketing claim; treat as an upper bound |
  | E | No quantified evidence; analogy only |

- **Source rules:**
  - Prefer sources less than three years old, and record the date.
  - Any claim that an initiative is leading or frontier needs at least two independent sources.
  - Fetch and read the primary page; never rely on search snippets.
- **Turning evidence into a range for step 5:**
  - Low = conservative quartile.
  - High = typical published result, never the best case.
  - Adjust for the starting maturity: an improvement from level 1 is larger than one from level 3.

## 4.6 Novelty classification and "what is new versus today"

| Class | Definition | Role in the story |
|---|---|---|
| Table stakes | Most peers already operate at or above the target maturity | Closes a gap; lead with the value, not the novelty |
| Catch-up | The leader has it; the company is two or more levels behind | "Catch the leader" |
| Leading | Few peers have it; proven elsewhere | Differentiator |
| Frontier | New to the industry; transferred from another industry or emerging technology (often physical AI) | Signature move; usually outside the base case |

**Wording.** Every initiative carries three short statements:
- **Today:** <maturity and practice>
- **With AI:** <new practice>
- **New because:** <difference>

**Portfolio rule.** The brand and key statement must rest on 2-3 signature moves, each leading or frontier, and each verified by L1 and L2. If more than 70% of the value is table stakes, the story needs sharper signature moves, not bigger numbers.

**Creativity tests.** A signature move passes at least two:
1. It changes who does the work (the supplier manages the customer's inventory; the customer self-serves).
2. It changes the unit of decision, from averages to each customer, route, asset or day.
3. It moves the decision from reactive to anticipatory (forecast, or simulation before a physical change).
4. It adds a physical sensing or actuation layer (telemetry, automatic identification, geofencing, robots, drones, digital twins).
5. It creates a data asset competitors cannot copy (installed-base telemetry, network-wide demand signal).
6. It changes the business model (service tier, subscription, outcome-based pricing, asset-light control).
7. It transfers a proven pattern from another industry.

## 4.7 Feasibility and readiness (score 1-5 each)

| Dimension | 1 | 5 |
|---|---|---|
| Data readiness | Data not captured | Clean, granular history available |
| Process and owner readiness | No owner; process undefined | Clear owner; process ready to change |
| Technology maturity (L4) | Emerging | Proven at scale |
| Change effort (inverse) | Customer- and field-wide behaviour change | Back-office only |
| Dependency | Needs several foundation items first | Standalone |

Feasibility is the average of the five scores. Plot value (weighted EBITDA) against feasibility:

| Quadrant | Value | Feasibility | Wave |
|---|---|---|---|
| Quick wins | High | High | Wave 1 |
| Big bets | High | Low | Pilot early, scale in wave 2 |
| Fillers | Low | High | Bundle into engines |
| Deprioritise | Low | Low | Drop or park |

## 4.8 Build, buy or partner

| Choice | When to use |
|---|---|
| Buy | A commodity capability in a mature market with standard processes (routing engine, invoice automation, demand-planning suite) |
| Build | The decision depends on proprietary data or is the differentiator (customer-level elasticity on own transactions, cost to serve on own network) |
| Partner | Hardware and service ecosystems (connected devices, robotics, drones), or capacity the company should not own |
| Hybrid | Buy the platform, build the models and decision logic |

Record one-time cost (software, integration, hardware, data work, change management, talent) and annual run cost (licences, cloud, support, model upkeep, team). Both feed step 5.

## 4.9 Physical AI and frontier ideas

Connected assets, contactless custody (geofencing and automatic identification), autonomous inspection and physics-informed digital twins often carry high upside but thin evidence.
- Size them separately in an appendix, with capex shown on its own line.
- Keep them out of the base case unless a pilot exists.
- Still use them as signature moves in the story when L1 and L2 confirm they are new.

## 4.10 Research execution

**Query patterns** (adapt the words):
- `<company> <capability>`; `<company> <capability> site:<company domain>`
- `<company> earnings call <topic>`; `<company> investor day targets`
- `<company> careers data scientist <topic>`
- `<industry> <use case> AI case study percent reduction`
- `<use case> software market guide`; `<use case> solution providers comparison`
- `<technique> <industry> pilot results`
- `<peer> <capability> launched`

**Batching:**
- Research in batches of 5-8 initiatives, grouped by lever.
- Run batches in parallel where possible.
- Every batch returns log rows in the fixed format below.
- Remove duplicate sources across batches.

**Verification:** any statement that reaches the deliverable must rest on a fetched primary page, a filing or a transcript.

**Copyright:** summarise in your own words; quote at most a short phrase, with attribution.

## 4.11 Outputs

1. **Register rows** (`templates/initiative_register_template.csv`).
2. **Research log,** one row per lens per initiative, with columns: `id, lens, finding, source_title, source_type, url, published_date, access_date, evidence_grade`.
3. **Market solution map:**

   | Solution category | Offering types | Maturity | Build/buy/partner | Indicative one-time cost | Indicative run cost | Initiatives |
   |---|---|---|---|---|---|---|

4. **Novelty summary:** count and value by class; list of signature moves with their creativity tests.
5. **Feasibility map and wave proposal.**

**Gate:**
- No blank lens on any signature move.
- Every improvement rate has a source grade.
- No absence claim without the "no public evidence" wording.
- Every initiative has exactly one primary value for each view dimension.

## 4.9 Builds on, not a second version

For every initiative at maturity 3 or more, name in `builds_on` the existing capability it extends: platform, partner, pilot or program, with a dated source. Then:
- **size only the scale-up gap:** units, channels or decisions not yet covered;
- **never re-propose a capability already deployed:** a second chatbot, a second data platform or a second planning tool;
- **flag rewording:** where public evidence of an existing capability is found after sizing, re-classify the initiative's novelty and wording rather than its value.

## 4.10 Evidence transferability (grade it separately from source quality)

Record `evidence_fit` for every valued initiative:
- **same:** same product and same decision;
- **adjacent:** same decision in a related product, or the same product with a related decision;
- **different:** a different product or decision.

Rules:
- A benchmark from a different product or decision is **directional** in the benchmark check, never conservative or within, and cannot support priced evidence.
- **Legally contaminated evidence** cannot anchor a rate, for example uplift from pooled competitor data now barred by a court or a statute. Cite it only as a risk.
- Where no published benchmark exists for the decision, say so in those words. If an analyst band is used instead (for example "up to 0.5% of revenue conservative, 0.5-1.5% pilot-dependent"), label it as judgment.
- The headline share "at or below published evidence" counts only conservative and within, after this re-grading.

## 4.11 Regulatory screen per lever (gate for signature moves)

Before a signature move is final, check the rules that can block it or cap its pool:
- **Pricing:** antitrust and algorithmic-pricing rules (no shared tools fed with competitor data; human pricing authority).
- **Consumer credit and incentives:** fair lending and fair housing, rules on affiliated businesses and required use, and agency concession caps (which also cap the pool any optimiser can work on).
- **Automated-decision laws:** state AI and automated-decision laws (notices, adverse-outcome disclosure, human review).
- **Health care:** privacy, software-as-a-medical-device and payer rules.
- **Employment:** algorithmic hiring and scheduling rules.

Record the rule, its effective date and the design response in the risk table; date-check every law at time of writing.
