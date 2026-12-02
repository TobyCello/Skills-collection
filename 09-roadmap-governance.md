# Step 9: Roadmap, governance and value realisation

## 9.1 Waves

| Wave | Timing | Content |
|---|---|---|
| 1 Foundation and quick wins | 0-6 months, value from year 1 | Profit visibility and the core data products; high-feasibility initiatives with priced evidence; 2-3 lighthouse pilots, including one signature move with a control group |
| 2 Scale | 6-18 months | Roll proven engines across segments and regions; connected-asset rollout; customer-facing tiers |
| 3 Frontier and new models | 18-36 months | Physical AI at scale, autonomous decisions, new revenue models |

**Sequencing rules:**
- Build the foundation before the engines that depend on it.
- Pilot with control groups before scaling.
- Cap the number of concurrent changes per function at what it can absorb.
- Customer-facing pricing changes need a communication plan.

Each wave's value ties to the register; the wave view comes from the calculator.

## 9.2 Delivery card (one per initiative)

- Business owner (function) and product lead.
- KPI, baseline (locked), target and measurement method.
- Milestones: pilot start, pilot readout, scale decision, full run-rate.
- Dependencies: data products, engines, systems, partners.
- Investment: one-time and run cost.
- Risks and mitigations.

## 9.3 KPI tree per lever

Pair each lagging financial metric with leading operating metrics. Examples:

| Lever | Leading KPIs | Lagging KPI |
|---|---|---|
| Price | Price realisation %, discount % of list, win rate | Gross margin |
| Cost to serve | Cost per stop, drop size, on-time-in-full | Cost to serve % of revenue |
| Inventory | Forecast error, fill rate | DIO |
| Collections | Promise-to-pay kept, dispute cycle time | DSO, bad debt |
| Assets | Utilisation, loss rate, unplanned downtime | Capex per unit of output |
| Customer | Churn rate, share of wallet | Revenue retention |

## 9.4 Value realisation

### Lock the baseline

Agree, before work starts:
- the period;
- the definitions;
- normalisation for volume, price, mix, inflation and one-offs.

### Attribution, in order of preference

1. Randomised tests or holdouts (pricing, next best action, routing by depot).
2. Geography or branch tests with difference-in-differences.
3. Synthetic control.
4. Before-and-after comparison with adjustments.

Finance approves the method before the pilot starts.

### Stage gates

Idea → Validated (pilot with a measured effect) → Scaling → Realised (in the P&L, signed off by finance) → Sustained.

- **Evidence class moves with results.** A measured pilot moves an initiative from hypothesis to partial, or from partial to priced.
- **Re-run the register when it does.** Re-run the tie-out and update every deliverable.

### Cadence

- Monthly: program value tracking.
- Quarterly: executive committee review.
- Annually: full re-baseline.

## 9.5 Operating model

| Role | Responsibility |
|---|---|
| Executive sponsor and steering committee | Priorities, funding, decisions across functions |
| Value office (in finance) | Baselines, attribution, value sign-off, the register |
| Central AI and data hub | Platform, engines, model operations, standards, talent |
| Business product owners | Adoption, process change, KPI ownership |
| Model risk and data governance | Validation, monitoring, privacy, access |

## 9.6 Risks and mitigations

| Risk | Mitigation |
|---|---|
| Data quality and granularity | Foundation wave, data-product owners, quality monitors |
| Adoption by sales and operations | Co-design, incentives aligned to the KPIs, explainable recommendations, human approval |
| Customer reaction to pricing or fees | Guardrails, phased tests, value-based communication |
| Regulatory (pricing fairness, credit, privacy) | Legal review, fairness tests, documented logic |
| Model drift | Monitoring, retraining, fallbacks |
| Vendor lock-in | Open data layer, own the models where they differentiate |
| Cyber and operational-technology security for connected assets | Device security standards, network segmentation |
| Talent and capacity | Hub-and-spoke model, partners for commodity capability |

## 9.7 Responsible AI

- Explainability for pricing, credit and customer-impacting decisions.
- Fairness testing where decisions affect customers or employees.
- Human approval for high-impact or customer-facing actions.
- Consent and minimisation for location and telemetry data, including geofencing.
- Clear accountability for automated decisions.

## 9.8 Regulatory risk rows to consider (date-check each)

| Area | Typical rule | Design response |
|---|---|---|
| Algorithmic pricing | Antitrust enforcement and state laws on common pricing algorithms using competitor data | Own and public data only; no shared vendor models trained on rivals' data; human pricing authority; symmetric guardrails |
| Affiliated-lender incentives | Rules on affiliated business arrangements (disclosure, no required use, a true discount) | Disclosure and optional-use checks in the offer flow; counsel review |
| Concession caps | Agency limits on seller or interested-party contributions | Hard limits in the optimiser; note that they cap the optimisable pool |
| Fair lending and housing | Credit and housing anti-discrimination law | Offers keyed to the asset and payment need, not person attributes; outcome testing; recorded reasons |
| Automated decisions | State AI and automated-decision laws | Notices, adverse-outcome disclosure, human review on request, record keeping |
| Health care | Privacy, device-software and payer rules | Privacy review; clinical governance; human sign-off |
| Macro shift | A rate or demand shift moves the metric without AI | Lower-rate or macro scenario; holdout measurement |
