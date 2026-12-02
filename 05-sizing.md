# Step 5: Sizing

## 5.1 The three measures (never added together)

| Measure | Definition | Unit | Typical levers |
|---|---|---|---|
| EBITDA (run-rate) | Recurring annual improvement once fully ramped | money per year | Price, mix, retention, cost to serve, product cost, overhead, leakage, bad debt, energy, maintenance |
| Cash release (one-time) | Permanent reduction in working capital | money, once | Receivables, inventory, payables, deposits, asset-light control |
| Capex avoided or deferred | Capital spending not needed within the stated horizon | money over N years (state N) | Asset utilisation, fleet size, capacity deferral, maintenance life extension |

Rules:
- **Revenue is context, not a measure.** Convert revenue gains to EBITDA at contribution margin. Show revenue only as a supporting figure.
- **Carrying value of released cash** (cash x cost of capital) is a memo line at most. Never add it to EBITDA.
- **Avoid double counting.** Some initiatives create value in two measures (inventory optimisation: cash from fewer days, plus EBITDA from less obsolescence and fewer lost sales). Size each measure with its own pool and rate. Never count the same money twice.
- **Show cost changes in the same measure.** If an initiative raises a cost in one measure (option premiums that lower margin while releasing capital), show the negative value in that measure.

## 5.2 Core formula

```
low  = pool x addressable share x rate_low
high = pool x addressable share x rate_high
midpoint = (low + high) / 2
weighted = midpoint x evidence weight x (1 - overlap haircut)
in-year value (year t) = weighted x ramp(wave, t)
```

- **Pool** is the money the lever acts on: delivery cost, discount money, addressable spend, receivables, asset base. It comes from the Baseline sheet. Revenue is the pool only for price levers acting on all of it.
- **Addressable share** is the part of the pool the initiative can reach: segments, regions, customers with data, product lines. Say what it is in words (for example "contract customers, 60% of revenue").
- **Rates** come from research (lens L6):
  - low = conservative;
  - high = typical, never the best case;
  - adjust for the company's starting maturity.
- **Weighted** is the planning value used in every headline, view and roadmap.

## 5.3 Lever formula library

### EBITDA levers

| Lever | Formula |
|---|---|
| Price realisation | addressable revenue x price change % - addressable revenue x volume loss % x CM% (state the volume assumption and check break-even) |
| Discount or off-invoice leakage | leakage pool x recovery % |
| Cost pass-through | unrecovered cost inflation x recovery % |
| Mix shift | revenue shifted x (margin of new mix - margin of old mix) |
| Retention | revenue x churn rate x churn reduction % x CM% |
| Cross-sell and upsell | revenue of targeted accounts x uplift % x CM% |
| Volume or share | revenue gain x CM%, only where capacity exists (otherwise add the capex) |
| Service tiers and delivery fees | chargeable events x fee x adoption %, or delivery cost x recovery % |
| Procurement | addressable spend x savings % |
| Sourcing allocation | affected landed cost x reduction % |
| Routes and delivery | delivery cost x reduction % (miles, hours, fuel, stops) |
| Warehouse or branch labour | labour cost x productivity % x realisation factor. State whether cost is removed or growth absorbed. |
| Service and order handling (generative AI) | FTE cost x time saved % x realisation factor (default 0.5-0.7) |
| Overhead automation | process cost x effort reduction % x realisation factor |
| Billing errors and disputes | credit notes and dispute cost x reduction % |
| Bad debt | bad-debt expense x reduction % |
| Energy | energy cost x reduction % |
| Maintenance | maintenance cost x reduction %, plus lost margin from downtime x reduction % |
| Inventory carrying and obsolescence | write-downs and carrying cost x reduction % |
| Attach services and new revenue models | customer base x attach-rate uplift x margin per attached service (normally evidence: hypothesis) |

### Cash levers (one-time)

| Lever | Formula |
|---|---|
| DSO | revenue / 365 x days reduced |
| DIO | cost of goods / 365 x days reduced (or inventory x % reduced) |
| DPO | cost of goods / 365 x days extended. Flag supplier-relationship risk; exclude from the base case unless policy supports it. |
| Deposits and prepayments | change in balance from the new policy |
| Asset-light control (own to option, lease or consign) | invested capital moved off the balance sheet. Show any premium or fee as negative EBITDA. |

### Capex levers (over the stated horizon)

| Lever | Formula |
|---|---|
| Asset utilisation or fleet size | units no longer needed x replacement cost per unit. Units no longer needed = planned units x (1 - current utilisation / target utilisation). |
| Capacity deferral | growth capex in the plan x share deferred beyond the horizon |
| Life extension | replacement capex in the plan x share deferred |
| Loss reduction (returnable assets) | assets lost per year x reduction % x replacement cost x years in horizon |

## 5.4 Evidence weights

| Class | Criteria | Weight |
|---|---|---|
| Priced | Pool from disclosed or client data, AND rate from grade A or B evidence that is directly comparable (same lever, similar context), or from an internal pilot | 70% |
| Partial | Pool disclosed or estimated with a clear derivation, AND rate from grade C evidence, or grade B evidence from an adjacent context | 50% |
| Hypothesis | Pool or rate is assumption-based; grade D or E evidence; frontier ideas | 25% |

- **Vendor claims alone never exceed partial.**
- **Derived baselines for subsidiaries or private companies cap the weight at partial.**
- **Priced is 70%, not 100%,** because execution, adoption and attribution risks remain.
- **Weights are configurable.** State them once in the document, in the "How to read the numbers" box.
- **Evidence can move up** after a pilot (hypothesis to partial to priced). Re-run the register when it does.

## 5.5 Overlap haircuts

1. **Find overlap groups:** initiatives acting on the same pool. For example:
   - routing, order consolidation and delivery fees all act on delivery cost;
   - price setting, deal guidance and renewal pricing all act on the same revenue.
2. **Combine rates multiplicatively.** For improvements stacked on one pool, the combined rate is 1 - (1 - r1) x (1 - r2) x ... The group haircut is 1 - combined value / sum of individual values. Apply the same haircut to every member unless one initiative is clearly downstream of another.
3. **Default haircuts when the calculation is not possible:**

   | Relationship between the initiatives | Haircut |
   |---|---|
   | Adjacent mechanisms | 10% |
   | Same pool and same KPI | 20-30% |

4. **Cap each group.** A group's weighted total must not exceed a stated share of its pool (default 25%) without an explicit reason.
5. **Record on every member row:** the overlap group and the haircut.

Example: two initiatives act on the same $500M delivery cost, at 8% and 5%.
- Additive: 13%.
- Combined: 1 - 0.92 x 0.95 = 12.6%.
- Group haircut: 1 - 12.6 / 13 = 3%.

The default 10-30% haircuts are deliberately more conservative, because the mechanisms usually overlap more than the arithmetic shows.

## 5.6 Ramp and timing

Default ramp by wave, as the share of run-rate reached in each year:

| Wave | Y1 | Y2 | Y3 | Y4 | Y5 |
|---|---|---|---|---|---|
| 1 Foundation and quick wins | 30% | 80% | 100% | 100% | 100% |
| 2 Scale | 0% | 40% | 90% | 100% | 100% |
| 3 Frontier and new models | 0% | 10% | 50% | 90% | 100% |

- **Headlines use the run-rate.** In-year values feed payback, cumulative cash and NPV.
- **Cash release** is realised as the ramp increases: the year-t release is weighted cash x (ramp t - ramp t-1).
- **Capex avoidance** is timed against the capex plan.

## 5.7 Investment and economics

**Costs:**
- **One-time:**
  - data foundation and platform;
  - software implementation and integration;
  - devices and hardware;
  - data work;
  - change management and training;
  - talent build.
- **Run (annual):**
  - licences and cloud;
  - support;
  - model upkeep;
  - the product team.

**Formulas:**

| Metric | Formula |
|---|---|
| Simple payback | one-time cost / (run-rate weighted EBITDA - annual run cost) x 12 months |
| Yearly net (year t) | in-year EBITDA - run cost x ramp(t) - one-time spend in year t (spend is booked in the year before a wave's first value year, or year 1) |
| Cumulative cash and breakeven year | running total of yearly net; breakeven is the first year it turns positive |
| NPV | sum of yearly net / (1 + discount rate)^t over the horizon |
| ROI over the horizon | (sum of in-year EBITDA - sum of run cost - one-time cost) / one-time cost |

- **Headline payback and ROI use EBITDA only.** A view that includes one-time cash release must be labelled "including one-time cash" and shown separately.
- **Investment-to-value sanity:**
  - One-time cost below 0.2x or above 1.5x of run-rate weighted EBITDA needs a sentence of justification.
  - Hardware-led programs sit at the high end of that range.

## 5.8 Sanity checks (report all ten)

| # | Check | Typical band | Action outside the band |
|---|---|---|---|
| 1 | Weighted EBITDA / baseline EBITDA | 3-12% | Over 15%: justify. Over 25%: almost certainly oversized. |
| 2 | Margin points (weighted EBITDA / revenue x 100) | 0.5-3 points | Explain the drivers |
| 3 | Lever total / AI-addressable gap (step 2) | 100% or less | Justify, or haircut |
| 4 | Initiative rate versus researched range | Inside the range | Fix the rate |
| 5 | Overlap group / pool | 25% or less | Haircut |
| 6 | Cash release / related working-capital balance | 20% or less | Justify |
| 7 | Capex avoided / planned capex over the horizon | 30% or less | Justify |
| 8 | Top-5 initiatives' share of value | 60% or less | Run sensitivity on them |
| 9 | Hypothesis share of weighted EBITDA | 30% or less | Strengthen the evidence, or move to the appendix |
| 10 | Table-stakes share of weighted EBITDA | 70% or less | Sharpen the signature moves |

## 5.9 Worked example (use this plain-language pattern once in every deliverable)

> Route optimisation. Delivery costs about $800M a year. Routing software in comparable fleets cuts miles by 5-10%, so the range is $40-80M. We take the midpoint, $60M, and count 70% of it because both the cost base and the improvement are documented: $42M a year. Where routing overlaps with order consolidation, we take a further haircut so the same miles are not counted twice.

## 5.10 Rounding and presentation

- **Compute in full precision; round only for display.**
- **Use one display precision per table.** Defaults:

  | Where | Precision |
  |---|---|
  | Initiative-level tables | $0.5M |
  | Summaries and headlines | $1M |

- **Make displayed parts sum to the displayed total.** Use largest-remainder rounding within each table; the calculator does this.
- **Headline = rounded register total,** never the sum of rounded parts. A headline that differs from its table total by a rounding step is a FAIL.
- **Keep each figure at one precision in the narrative.** Do not show $175.5M on one page and $176M on another. The calculator warns when the same total appears at two precisions, or when table and headline precisions round it differently.
- **Prefer one precision for the whole document.** If headlines use $1M and tables use $0.5M, check that every total rounds the same way at both.

## 5.11 Scenarios

| Scenario | Definition | Use |
|---|---|---|
| Low | low x weight x (1 - haircut) | Downside |
| Base | midpoint x weight x (1 - haircut) | Headline |
| High | high x weight x (1 - haircut) | Upside |
| Gross potential | midpoint, unweighted | Context only; label it clearly |

## 5.12 Outputs

1. Register columns filled for every initiative and measure.
2. Portfolio economics: one-time and run cost, payback, breakeven year, NPV, ROI.
3. Sanity-check table.
4. Worked example paragraph.

## 5.11 Cost by shared engine, not by initiative

Build one-time and run cost from shared blocks, then allocate to initiatives:
- data and platform on what already exists (reuse the client's data program; incremental storage and integration only);
- one product team per engine (about five people for 12-18 months);
- bought commodity modules (routing, spend analytics, trade compliance);
- change and training.

Treat sensors and devices as a per-unit service unless the client buys them outright.

Cross-check:
- **Per initiative:** about 0.75-0.8 million per initiative in the reporting currency on a shared-engine basis is typical. A total far above that usually means stand-alone builds were summed.
- **Investment-to-value:** state it against run-rate EBITDA, and when the audience asked for benefit only, say that costs are excluded.

## 5.12 Sanity checks compare like with like (amends check 3)

Compare a lever only with the gap on the same P&L line. Price and product cost go with gross margin, back-office with SG&A, mortgage or financial-services cost with that segment, and warranty with cost of sales. Where the company leads its true peers on the line, replace the gap check with a check against the evidence band or the company's own pool. Add two checks to the ten:
- **11.** The share of weighted EBITDA at or below published evidence, after transferability re-grading.
- **12.** The share inside management's announced plan, with the incremental value stated.

## 5.13 Rounding after a change

Rounded initiative values use largest-remainder allocation to the rounded total. When the total changes, re-allocate: an untouched initiative can move by one unit. Update every table and sentence that quotes it, and re-run the document scan.
