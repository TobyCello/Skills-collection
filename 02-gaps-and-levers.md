# Steps 2-3: Peer and gap diagnosis, then the lever map

## 2.1 Peer set

Pick 2-4 peers that are like-for-like on **archetype, price point and business model**, not only on industry and scale. A luxury or move-up builder is not a peer for an entry-level builder; a land-light model is not a peer for a land-owning one; a community hospital or a whole health system is not a peer for an academic flagship. Use each company's own disclosures (average selling price, customer segment, asset model) to place it, and keep builders from other segments only as labelled reference points.

Assign each comparator one role and label it in every table:
- **Peer:** like-for-like; the only role that defines a gap.
- **Context:** explains the market or the parent (for example a national system that owns a local competitor).
- **Stretch:** best-in-class discipline with a different model; shows what is possible on specific ratios, never a gap.
- **Group:** the company's own parent or system, when the case is for a unit.

Match comparators to the level of the case: system against systems, hospital against hospitals, business unit against business units.

Put every peer on the same basis:
- the same calendar quarter or trailing twelve months, never the company's full year against peers' weakest quarter;
- the same margin definition: interest in or out of cost of sales, impairments in or out, segment or consolidated;
- the same denominator for SG&A, pre-tax margin and option or asset ratios.

Write the definition traps found in a note under the table.

**If the company leads its true peers on a metric, there is no gap to close on that metric.** Size those levers against the company's own pools and internal dispersion, and say so; never manufacture a gap from a skewed median.

## 2.2 Gap table

| Metric | Company | Peer median | Best in class | Gap | Money value of the gap |
|---|---|---|---|---|---|
| Gross margin | | | | points | gap points x revenue |
| EBITDA margin | | | | points | gap points x revenue |
| Cost to serve or SG&A % revenue | | | | points | gap points x revenue |
| DSO | | | | days | gap days x revenue / 365 (one-time cash) |
| DIO | | | | days | gap days x cost of goods / 365 (one-time cash) |
| DPO | | | | days | gap days x cost of goods / 365 (one-time cash, flag) |
| Inventory turns, asset turnover | | | | turns | capital released at peer turnover |
| Capex intensity | | | | points | gap points x revenue (annual capex) |
| ROIC, FCF conversion | | | | points | context |
| Organic growth, price/mix contribution | | | | points | context |

## 2.3 Internal dispersion (often larger than peer gaps)

With internal data, measure spread inside the company:
- Margin by customer, product, branch, route, sales rep, contract cohort.
- Price dispersion for the same product and size band, using a pocket-price waterfall: list price, on-invoice discounts, off-invoice items (rebates, freight allowances, payment terms, promotions), cost to serve, pocket margin.
- Cost to serve per customer versus revenue per customer (unprofitable tails).
Dispersion pool = (best-quartile metric - median metric) x volume of the below-median population.
Without internal data, infer from segment and regional spreads and label the pool hypothesis.

## 2.4 Management targets and signals

List published targets, named programs, and recurring pain points from earnings calls (for example pricing pressure, freight inflation, labour shortages, inventory write-downs, collection delays). Each becomes a candidate source in step 4.

## 2.5 AI-addressable share of a gap

Not every gap is AI-addressable: scale, mix, geography and contracts explain part of it. As a planning default, treat 20-50% of a structural gap as addressable through better decisions, and state the share used. In step 5, a lever's sized value above its AI-addressable gap needs an explicit reason.

## 3.1 Standard lever rows (foundation first)

1. **Foundation: profit visibility.** Granular P&L by customer, product, route, site; cost-to-serve model; shared data products. Small direct value, but it gates the value of every other row.
2. **Price and customer value.** Price realisation, discount and leakage, mix, contract terms and renewals, surcharge pass-through, retention, cross-sell and upsell, share of wallet, service tiers.
3. **Cost to serve.** Delivery and routes, warehouse or branch, order handling, customer service, sales coverage, returns, minimum-order and delivery-fee policy.
4. **Product cost and sourcing.** Procurement, sourcing allocation across plants or suppliers, make versus buy, yield, energy, freight-in, supplier terms.
5. **Cash and capital.** Receivables, inventory, payables, deposits, asset utilisation, capex avoidance or deferral, asset-light control (options, leases, consignment, partner capacity).
6. *Optional:* **New revenue models.** Adjacent services sized separately (financing, managed services, subscriptions, data services).

## 3.2 Process-area columns

Start from: Sales and account management; Pricing and contracts; Marketing and customer experience; Supply and sourcing; Production and operations; Logistics and distribution; Inventory; Assets and maintenance; Customer service and billing; Finance and control; Workforce; Risk and compliance. Rename to match the company's own operating model.

## 3.3 The grid

Cells are levers x process areas (and in step 8 levers x the client's strategy pillars). Each cell holds the count of initiatives and a 2-4 word description. An empty cell is either a real gap (generate ideas for it in step 4) or not applicable (mark it). For presentation, fill a cell only by a legitimate primary re-mapping; flag weak ones as stretch (see `06-reconciliation.md`).

## 3.4 Lever and KPI library by archetype

### Price/margin-led

| Lever | Typical decision | KPI | Baseline pool | AI pattern |
|---|---|---|---|---|
| Price setting | List and contract price per product, segment, customer | Price realisation %, price index | Addressable revenue | Elasticity and willingness-to-pay models, price optimisation |
| Deal guidance | Discount to approve per deal | Discount % of list, deal-margin variance | Discount money | Win-probability and deal scoring, guardrails in quoting |
| Off-invoice leakage | Rebates, freight allowances, terms, surcharges actually applied | Leakage % of revenue | Off-invoice money | Anomaly detection, contract compliance checks |
| Cost pass-through | Timing and size of surcharges and index-linked changes | Recovery lag (days), recovery % | Unrecovered cost inflation | Index tracking, automated pass-through triggers |
| Mix and assortment | What to offer, promote, stock | Margin mix | Category margin | Assortment optimisation, recommendation |
| Renewals | Renewal price and terms | Renewal uplift, renewal rate | Renewing revenue | Renewal propensity, price-to-value scoring |
| Retention | Which accounts to save and how | Churn rate | Revenue at risk x CM | Churn prediction, next best action |
| Cross-sell and upsell | What to offer next | Share of wallet, attach rate | Wallet gap x CM | Propensity and next best offer |
| Offer and product design | What to build or offer, for whom, where | Margin per unit, sell-through pace | Product P&L | Conjoint and willingness-to-pay, demand models with macro and demographic features |

### Distribution-led

| Lever | Typical decision | KPI | Baseline pool | AI pattern |
|---|---|---|---|---|
| Routes and delivery | Which stops, sequence, vehicle, time window | Cost per stop, miles per delivery, drop size | Delivery cost | Vehicle-routing optimisation, dynamic dispatch, order consolidation |
| Network footprint | Which depot serves which customer; open, close, resize | Cost per unit shipped | Network cost | Network design optimisation, simulation |
| Inventory placement and replenishment | How much, where, when | Fill rate, DIO, stockouts, lost sales | Inventory and lost margin | Probabilistic forecasting, multi-echelon optimisation, vendor-managed replenishment |
| Warehouse or branch productivity | Labour plan, slotting, picking | Lines per hour | Labour cost | Labour forecasting, slotting optimisation, vision |
| Order to cash and service | How orders and questions are handled | Cost per order, digital-order share | Service cost | Generative-AI assistants, self-service, order automation |
| Sales coverage | Which accounts get which coverage model | Selling cost per account | Selling cost | Territory and coverage optimisation, account prioritisation |
| Service tiers and delivery fees | Minimum orders, fees, tiered service | Fee recovery % | Delivery cost | Cost-to-serve-based pricing |
| Returnable assets and fleet | Where assets are, who holds them, when to recover | Asset turns, loss rate, rental days | Asset base | Connected tracking (telemetry, auto-ID, geofencing), utilisation analytics |

### Asset- or inventory-heavy

| Lever | Typical decision | KPI | Baseline pool | AI pattern |
|---|---|---|---|---|
| Utilisation and throughput | What runs where and when | Utilisation, overall equipment effectiveness | Asset base, lost margin | Scheduling optimisation, digital twin |
| Maintenance | When to intervene | Unplanned downtime, maintenance cost | Maintenance cost | Predictive maintenance |
| Energy | Load, set points, procurement timing | Energy per unit | Energy cost | Energy optimisation, price forecasting |
| Capex allocation | Where and when to add capacity | Capex / revenue, ROIC | Capex plan | Demand-driven capacity planning, scenario simulation |
| Asset-light control | Own versus option, lease, consign or partner | Share controlled not owned, invested capital | Invested capital | Option-portfolio optimisation, acquisition timing with market signals |
| Cycle time and work in progress | Sequencing and release | Cycle days, work in progress | Work-in-progress capital | Constraint-based scheduling |
| What to build | Product, size, configuration, location | Margin per unit, absorption pace | Product P&L | Demand, price and macro/demographic models |
| Attach services | Financing, insurance, warranty, maintenance | Attach rate, service margin | Customer base | Propensity, risk pricing, lifetime-relationship models |

### Cross-cutting

| Lever | Typical decision | KPI | Baseline pool | AI pattern |
|---|---|---|---|---|
| Procurement | Which supplier, at what price, when | Spend under management, price variance | Addressable spend | Spend analytics, should-cost, negotiation support |
| Overhead | How work in finance, HR, IT is done | Cost % revenue, cycle times | G&A cost | Automation, generative-AI copilots |
| Credit and collections | Credit limit, terms, who to chase first | DSO, bad debt | Receivables, bad debt | Credit scoring, collections prioritisation |
| Billing accuracy | Is the invoice right before it goes out | Dispute rate, credit notes | Credit notes and disputes | Anomaly detection, document intelligence |

## 3.5 Outputs

1. Gap table in money with AI-addressable ranges.
2. Lever x process grid with candidate decisions per cell.
3. Archetype-weighted lever priority list.

## 2.6 Management plans and targets: share, not addition

When management has announced targets or programs (capital-markets-day targets, cost-out programs, margin-improvement plans, transformation programs), reconcile the AI case to them before sizing:

1. **List the programs and how they nest.** Targets are often restatements of each other (a digital program folded into a cost target, folded into a structural-margin target). Draw the nesting; never add nested targets.
2. **Tag every initiative** `plan_link` = inside_plan (AI is how a published target gets delivered), extends_plan (builds on a named program beyond its scope) or not_in_plan.
3. **Haircut overlap with the company's own programs.** An initiative that acts on a cost the company's cost-out already books carries an extra overlap haircut (25% is a reasonable default, to test at 50%).
4. **Lead the headline with incremental value** (extends plus not in plan) and present inside-plan value as AI's share of the plan target, with a plausibility check (AI's share of a structural target usually sits well below half).

## 2.7 Industry notes

- **Health systems and hospitals.**
  - **Baselines:** CMS cost reports for campus-level baselines; Form 990 for the system, which is one filing entity and includes investment income, so it is not an operating margin.
  - **Levers:** revenue integrity (denials, prior authorization, coding, underpayments, patient pay, receivables), capacity and flow (avoidable days, post-acute placement, transfers), perioperative, workforce (premium labor, sitters), supply and pharmacy (implants, purchased services, drug spend, 340B), and the medical group.
  - **Not an AI lever:** payer mix and uncompensated care are context. Size them out of the case and state that.
- **Homebuilders.**
  - **Peers:** split by entry-level, move-up, luxury and land-light models.
  - **Levers:** incentive efficiency within agency concession caps, starts pacing, lot options and cancellations.
  - **Baselines:** unsold-home counts are seasonal, so compare the same quarter year on year.
- **Distributors.** Cost to serve per order line is the foundation; pricing levers are bounded by pass-through practice and customer contracts.
