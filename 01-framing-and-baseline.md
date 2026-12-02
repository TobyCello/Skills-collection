# Steps 0-1: Frame the business and build the financial baseline

## 0.1 Business archetypes

Most companies are a mix. Weight each archetype by its share of profit (weights sum to 100%) and scan levers in that order.

| Archetype | Profit is driven by | Telltale signs in the financials | Look first at |
|---|---|---|---|
| Price/margin-led | Pricing power, mix, contract and discount discipline, cost pass-through | Gross margin high or volatile versus peers; price/mix called out in management discussion; many SKUs, customers or contracts | Price realisation, discount and off-invoice leakage, mix, renewals, surcharge pass-through |
| Distribution-led | Network density, routes, inventory placement, cost to serve | Distribution and selling costs a large share of revenue; low-to-mid gross margin; many branches, depots or vehicles; material inventory days | Cost to serve, routing, inventory, branch productivity, customer profitability, delivery fees |
| Asset- or inventory-heavy | Utilisation, capital turnover, production or land/plant cycle | High fixed assets or inventory to revenue; high capex intensity; return-on-capital focus | Utilisation, maintenance, capex avoidance, asset-light control (options, leases, consignment), cycle time, what to build |
| Recurring or subscription | Retention, expansion, cost to service | Deferred revenue, contract assets, churn or renewal disclosures | Churn, expansion, tiering, service cost |
| Project or engineer-to-order | Bid accuracy, overruns, cycle time | Contract assets and liabilities, backlog, percentage-of-completion revenue | Estimating, risk pricing, scheduling |

## 0.2 The CEO question

Write one sentence: "How can AI help <company> move <metric> from X to Y by <year> while <constraint>?" Take X and Y from published targets where they exist (investor day, earnings calls). Record the audience and the client's own strategy pillars and program vocabulary; later steps map to them rather than inventing replacements.

## 0.3 Segment map

| Segment | Revenue | Operating profit | Margin | Growth | Archetype | In scope? |
|---|---|---|---|---|---|---|

Analyse captive financial-services segments (financing, mortgage, insurance, leasing) separately: their balance sheet and regulation work differently.

## 1.1 Sources, in priority order

1. Annual regulatory filing or annual report: income statement, balance sheet, cash-flow statement, segment note, revenue disaggregation, inventory, leases, debt, risk factors, management discussion.
2. Latest quarterly report and results release (to build trailing twelve months).
3. Earnings-call remarks for the last four quarters: priorities, targets, quantified programs, pain points, analyst questions.
4. Investor-day material: medium-term targets and KPIs.
5. Sustainability report: energy, fleet, emissions, waste (often hidden cost pools).
6. Company website, product and service pages, customer portals, brochures (current capability, used again in step 4).
7. Statistics agencies and industry associations: macro, demographic and sector data.

Subsidiaries and private companies: triangulate from the parent's segment disclosure, bond or loan documents, credit-rating reports, press and industry ratios. Label derived baselines "estimate" and cap their evidence at partial.

Record every figure in a Baseline sheet: metric, value, unit, period, source document, section or page, access date, and "reported / derived / estimate".

## 1.2 Value tree

```
Revenue = sum over segments/products/channels/customer tiers of (volume x price x mix)
 - Cost of goods (product/material, freight-in, production, energy)
 = Gross profit
 - Cost to serve (delivery, warehouse or branch, customer service, order handling, selling)
 - Overhead (finance, HR, IT, general and administrative)
 = Adjusted EBITDA  ->  - depreciation and amortisation = EBIT  ->  NOPAT = EBIT x (1 - tax rate)
Capital: working capital (receivables + inventory + contract assets - payables - customer deposits)
       + fixed capital (property, plant, equipment, rental or returnable assets, land, right-of-use)
       = invested capital  ->  ROIC = NOPAT / invested capital
Cash:  operating cash flow - capex (maintenance and growth) = free cash flow; cash conversion = FCF / EBITDA
```

Where cost to serve is not disclosed, estimate it from selling, distribution and administrative lines and peer ratios; label it.

## 1.3 KPI formulas

| KPI | Formula |
|---|---|
| Gross margin | (Revenue - cost of goods) / Revenue |
| Contribution margin (CM) | (Revenue - all variable costs, including variable delivery and commissions) / Revenue |
| EBITDA margin | Adjusted EBITDA / Revenue |
| Cost to serve % | Cost to serve / Revenue (also per order, per delivery, per customer) |
| Days sales outstanding (DSO) | Receivables / Revenue x 365 |
| Days inventory outstanding (DIO) | Inventory / Cost of goods x 365 |
| Days payables outstanding (DPO) | Payables / Cost of goods x 365 |
| Cash conversion cycle | DSO + DIO - DPO |
| Inventory turns | Cost of goods / average inventory |
| Asset turnover | Revenue / total assets; fixed-asset turnover = Revenue / net fixed assets |
| Capex intensity | Capex / Revenue (split maintenance and growth where disclosed) |
| ROIC | NOPAT / (net working capital + net fixed assets [+ goodwill, state choice]) |
| Free-cash-flow conversion | (Operating cash flow - capex) / EBITDA |
| Organic growth | Growth excluding acquisitions, divestitures and currency |

Use averages of opening and closing balances for days and turns when two balance sheets are available.

## 1.4 Normalisation checklist

- Adjusted EBITDA: remove restructuring, impairments, litigation, deal costs; show the bridge to reported.
- Lease accounting: under IFRS, lease cost leaves EBITDA; under US GAAP operating-lease cost stays in operating expense. Compare peers on one basis.
- Inventory method (LIFO/FIFO) effects on cost of goods and margin.
- Acquisitions and divestitures: use organic or pro forma figures.
- Currency: constant-currency growth.
- Fiscal year ends: align to trailing twelve months.
- Segment allocations and unallocated corporate cost.
- One-off price or cost spikes (commodity, energy, freight) that distort a single year: show a three-year view.

## 1.5 Value of one point (sensitivity table)

Compute, do not assume. Rank by money; this sets where research effort goes.

| Driver moved by one point | EBITDA effect (annual) | One-time cash | Formula |
|---|---|---|---|
| +1% price, volume held | High | - | Revenue x 1% x (1 - price-linked variable cost rate, e.g. commissions) |
| +1% volume | Medium | - | Revenue x 1% x CM% |
| -1% cost of goods | High | - | Cost of goods x 1% |
| -1% cost to serve | Medium | - | Cost to serve x 1% |
| -1% overhead | Low-medium | - | Overhead x 1% |
| -1 day DSO | - | Revenue / 365 | Carrying value memo: x cost of capital |
| -1 day DIO | Small (carrying, obsolescence) | Cost of goods / 365 | |
| +1 day DPO | - | Cost of goods / 365 | Flag supplier-relationship risk |
| +1 point asset utilisation | - | Capex avoided ~ asset base x 1% / utilisation | |
| +1 point EBITDA margin | Revenue x 1% | - | Translation for headlines |

Price-volume break-even: with contribution margin c and a price increase p (both as decimals), volume can fall by p / (c + p) before profit falls. For a price cut p, volume must rise by p / (c - p) to break even. Example: c = 0.30, p = 0.02 gives a break-even volume loss of 6.25%.

Margin points = EBITDA change / revenue x 100. Use it to express the portfolio in one number the CEO recognises.

## 1.6 Outputs

1. Archetype weights, segment map and CEO question.
2. Baseline sheet with sources.
3. Value tree with figures.
4. KPI table (three years plus trailing twelve months).
5. Value-of-one-point table, ranked.

## 1.8 Baseline timing: seasonality, cycles and macro scenarios

- **Seasonal metrics** (unsold or finished inventory, specs, census, staffing): compare the same quarter year on year. Record the company's own range over at least two years, and never book a normal seasonal drawdown as AI value.
- **Cyclical peaks and troughs:** say where the baseline sits in the cycle. If the market alone could move the metric (for example a rate cut clearing incentives and inventory), show a macro or rate sensitivity case.
- **Attribution:** commit to measuring against holdout communities, sites or divisions, not against history.

## 1.9 Level of the case: parent, unit or both

When the client is a group with a flagship unit:
- size the unit and the group separately;
- benchmark each against its own kind (see `02-gaps-and-levers.md`, section 2.1);
- scale unit pools to the group by the matching driver (patient days, revenue, operating cost, visits, discharges), never linearly;
- add group-only levers (shared services, physician enterprise, value-based care).

Present the unit as the pilot and the group as the platform.

## 1.10 Ownership view

For a functional audience, re-cut the register by decision rights:
- **Owns:** the audience decides and delivers.
- **Informs:** the audience supplies the signal and another function decides, for example cost-to-serve data feeding pricing set by Sales.
- **Owned elsewhere.**

Headline only the owned value; show informed value on a separate line, credited to its owner and never added.

## 1.11 Two currencies

Run the register in the presentation currency so that ties hold. Convert every money input at one stated average rate, and show the other currency in brackets, with its parts rounded to sum to the converted total.
