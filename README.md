# Skills-collection
name: ai-value-case
description: |
  Builds a sized, CEO-ready AI transformation value case for any company from its financial statements: reads the P&L, balance sheet and cash flow, finds value drivers and peer gaps, researches AI techniques and market solutions per lever, sizes initiatives with evidence weights and overlap haircuts, and reconciles every view so all numbers tie. Strongest for price/margin-led and distribution-led businesses. Use for "build an AI value case for <company>", "where can AI improve margin", "size AI initiatives from the annual report", "AI transformation roadmap from the financials", "map our AI initiatives to strategy pillars", "reconcile the AI initiative register". Do NOT use for general AI explainers, building a single model, or restyling an existing deck or document (use pptx or docx).
metadata:
  category: productivity
---

# AI Value Case

Turn a company's financial statements into a sized, defensible and memorable AI transformation case: where the profit pools are, which AI-enabled decisions move them, what is genuinely new versus today, what each move is worth, how sure we are, and how it is delivered. Every number traces to ONE initiative register and ties across every view, table, headline and slide.

## When to Use

- "Build an AI value case / AI transformation case for <company or business unit>"
- "Where can AI or data science improve margin, cost to serve or cash at <company>?"
- "Read the 10-K / annual report and tell me the value drivers and gaps"
- "Size these AI initiatives" / "make the numbers tie" / "reconcile the initiative register"
- "Map our AI portfolio to the strategy pillars" / "build the customer journey view"
- "Transfer this AI strategy roadmap to another industry or company"

## When NOT to Use

- Explaining AI concepts or tools in general: answer directly.
- Building, training or tuning one model (a forecast, a price model): normal data-science work.
- Restyling or reformatting an existing deck or document with no new analysis: use `pptx` or `docx`.
- Investment advice, stock picks or valuation for trading: decline.
- Evaluating or ranking individual employees: decline.

## Inputs

| Input | Required? | Default when missing |
|---|---|---|
| Company or business unit, or its financial statements | Yes | Ask only if no company can be identified |
| Client strategy pillars or program names | No | Use the five standard lever rows; add pillars later |
| Audience | No | CEO and executive committee |
| Internal data (customer/product P&L, cost to serve, transactions) | No | Public data only; dispersion levers marked hypothesis |
| Existing initiative list | No | Generate from steps 3-4 |
| Peer set | No | 2-4 like-for-like listed companies (same archetype, price point and model), each labelled peer, context, stretch or group |
| Announced targets and programs | No | Collected in step 2 and reconciled before sizing |
| Horizon, discount rate | No | 3-year run-rate, 5-year economics, discount rate from filings or 9% |
| Currency and unit | No | Reporting currency, millions |

## Non-negotiable rules

1. **Three measures, never added.** Annual run-rate EBITDA; one-time cash release (working capital); avoided or deferred capex over a stated horizon. Each is reported separately in every table, headline and chart. Payback uses EBITDA only; a cash-inclusive view, if shown, is labelled as such.
2. **Range, midpoint, evidence weight, overlap haircut.** Weights: priced 70%, partial 50%, hypothesis 25%. Show the arithmetic once in plain words.
3. **One register, one truth.** Every figure in any deliverable comes from the register or the sourced baseline. After any change, re-run the tie-out and refresh every place the number appears.
4. **Research before claiming.** Verify what the company already does and what the market offers. Never state that a company lacks a capability; write "no public evidence found as of <month year>; to confirm with management".
5. **State what is new versus today** for every initiative and classify its novelty. The brand and key statement rest on 2-3 verified signature moves, not on table stakes.
6. **Merge, do not proliferate.** One initiative per decision; one platform for all engines; merge similar ideas into one bullet instead of adding sub-bullets.
7. **CEO language, benefits first,** mid-to-high level. No internal codes, tool names or file paths in narrative.
8. **No borrowed names.** Client deliverables never name the author's employer, internal programs, or other companies the method was learned on.
9. **Margin before volume before balance sheet** is the usual order of value, but prove it with this company's value-of-one-point table.
10. **Public information only** unless the user supplies internal data. Label every estimate and every derived baseline.
11. **Like-for-like peers, no manufactured gaps.** Match peers on price point and business model; if the company leads its true peers on a metric, there is no gap there; size against its own pools.
12. **Share of the plan, not an addition; build on, do not duplicate.** Tag every initiative inside / extends / outside management's announced plan and lead with the incremental value. Name the existing capability each initiative builds on and size only the scale-up gap.
13. **Evidence fit before evidence weight.** A benchmark from a different product or decision is directional, never conservative or priced; legally contaminated evidence never anchors a rate.

## Workflow

Track the ten steps as tasks. Each step has an exit gate; do not start sizing (step 5) before the research gate (step 4) passes.

### Step 0. Frame the business (`references/01-framing-and-baseline.md`)
Classify the archetype mix (price/margin-led, distribution-led, asset- or inventory-heavy, recurring, project-based) weighted by profit contribution; map segments; write the CEO question ("How can AI help <company> move <metric> from X to Y by <year> while <constraint>?"); capture the client's strategy pillars and vocabulary.
**Gate:** archetype weights, CEO question and in-scope segments stated (as assumptions if not confirmed).

### Step 1. Financial baseline (`references/01-framing-and-baseline.md`)
Collect three years of statements plus the latest quarter, segment notes and four quarters of earnings-call remarks. Build the value tree (volume x price x mix to EBITDA, working capital, capex, ROIC, free cash flow), normalise, compute KPIs and the value-of-one-point sensitivity table.
**Gate:** every baseline figure has source, period and access date; derived figures show their formula; estimates are labelled.

### Step 2. Peer and gap diagnosis (`references/02-gaps-and-levers.md`)
Benchmark 2-4 peers on margin, cost, working capital, asset and return metrics; add internal dispersion (best versus median customer, product, branch, route) where data allows; convert each gap to money; estimate the AI-addressable share; record management targets.
**Gate:** gap table in money with an AI-addressable range per lever; comparators labelled by role and on the same quarter and definition basis; announced programs listed with their nesting.

### Step 3. Lever map (`references/02-gaps-and-levers.md`)
Cross the standard lever rows (Foundation: profit visibility first; Price and customer value; Cost to serve; Product cost and sourcing; Cash and capital; optional New revenue models) with the company's process areas, using the archetype lever and KPI library.
**Gate:** every cell has candidate decisions or is marked not applicable.

### Step 4. Initiative inventory and market scan (`references/03-initiative-research.md`, `references/04-technology-and-solution-catalog.md`) - the deepest step
1. Generate 40-80 raw ideas from ten forced sources (gaps, grid cells, sensitivities, journey moments, management signals, risk factors, technology sweep, cross-industry analogues, hiring signals, customer voice).
2. Phrase each as a decision ("Decide what, for whom, how often, using which signal, instead of which rule").
3. Merge to 20-35 initiatives; shared pools become overlap groups.
4. Run the six-lens scan on every initiative: L1 company today (maturity 0-6 with dated source), L2 peers, L3 market solutions and build/buy/partner, L4 technology readiness and data needs, L5 cross-industry analogue, L6 quantified evidence graded A-E.
5. Classify novelty (table stakes, catch-up, leading, frontier) and write "Today / With AI / New because".
6. Select 2-3 signature moves that pass at least two creativity tests and are verified by L1 and L2.
7. Score feasibility (data, process, technology, change, dependency) and record indicative one-time and run cost.
8. Keep physical-AI and frontier ideas in a separately sized appendix unless a pilot exists.
9. Record `builds_on`, `plan_link`, `evidence_fit` and `benchmark_check` for every initiative (`references/03-initiative-research.md`, sections 4.9-4.10).
10. Run the regulatory screen on every signature move (section 4.11).
**Gate:** complete card and research log for every initiative; no blank lens on signature moves; every improvement rate has an evidence grade; no unverified absence claim.

### Step 5. Sizing (`references/05-sizing.md`)
Value range = baseline pool x addressable share x improvement rate (low, high); midpoint; x evidence weight; x (1 - overlap haircut); ramp by wave. Use the lever formula library; size each measure with its own pool. Add one-time and run cost, payback, cumulative cash, NPV and ROI. Run the ten sanity checks.
**Gate:** each initiative's rate sits inside its researched range; sanity checks reported (twelve, like with like); one worked example written; costs built by shared engine (`references/05-sizing.md`, section 5.11); seasonal baselines compared same quarter and a macro sensitivity stated where the market alone could move the metric.

### Step 6. Reconciliation and tie-out (`references/06-reconciliation.md`, `scripts/value_register.py`)
Run the calculator on the register. It computes every derived value, builds every view and cross-tab with rounding that sums, checks headlines, and scans the document text for untraced numbers or mixed measures.
**Gate:** zero FAIL lines; every view ties to the register for every measure; headlines equal rounded register totals; stretch moves listed for disclosure.

### Step 7. Platform design (`references/07-platform-design.md`)
Fold all initiatives into one decision platform: purpose, objective metrics, serving functions, shared engines, techniques, data products, decision rights, delivery surfaces, measurement. Place macro and demographic data both as model features and as a visible market monitor. New business models extend the core: attract new customers, retain and deepen the installed base, add capital-light recurring revenue.
**Gate:** every initiative sits under exactly one engine; engine values tie to the register.

### Step 8. Strategy story and deliverables (`references/08-story-and-deliverables.md`, `templates/report_outline.md`)
Map to the client's own pillars (2-4 word description per cell, foundation row first); tell it top-down (levers) and bottom-up (customer journey); give the program a brand, a journey mnemonic and a key statement (What, How, Why it pays); add the "How to read the numbers" box near the first figure.
**Gate:** the failure-mode table in the reference passes; executive decks follow the findings-led flow (`references/08-story-and-deliverables.md`, section 8.9) and carry an estimation-residual disclaimer where baselines are derived.

### Step 9. Roadmap and governance (`references/09-roadmap-governance.md`)
Waves (foundation and quick wins, scale, frontier), delivery cards, KPI trees, baseline lock, attribution method, stage gates with finance sign-off, operating model, risks and responsible-AI controls.
**Gate:** each wave's value ties to the register; every initiative has an owner function and KPI.

Final check: `references/10-quality-gates.md`.

## Number-tie protocol

1. Keep the register as a CSV or a workbook sheet named Register, with the columns in `templates/register_data_dictionary.md` (start from `templates/initiative_register_template.csv`; a worked 14-row example is `templates/example_register.csv`).
2. Copy `templates/register_config.json`, set weights, allowed values, ramps, baseline financials and thresholds.
3. Run:
   `python scripts/value_register.py --register <register.csv|.xlsx> --config <config.json> --out <folder> [--headlines <headlines.json>] [--doc-text <document.md>] [--known-numbers <baseline.csv>]`
   Formats for the optional files: `templates/headlines_example.json`, `templates/known_numbers_example.csv`.
4. Read `check_report.md`. Fix every FAIL in the register, never in the document. Re-run until clean.
5. Take every table and headline in the deliverable from `views.md` and `summary.json`; export the finished document to text and re-run with `--doc-text` until no untraced number remains.
6. In an Excel register, every derived cell is a formula and a Tie-out sheet holds check cells (patterns in `references/06-reconciliation.md`).

## Deliverables

| Deliverable | Route |
|---|---|
| Initiative register and tie-out workbook | `xlsx` skill (formulas, Tie-out sheet, frozen headers) |
| CEO report | `docx` skill, outline in `templates/report_outline.md` |
| Executive slides | `pptx` skill: key statement, value summary, pillar grid, journey, platform, roadmap, governance |
| In-chat answers | Tables for 3+ items; lead with the answer |

## Effort and parallelism

Research is the largest effort. Batch initiatives by lever, 5-8 per batch, and run batches in parallel where sub-agents are available; each batch returns research-log rows in the fixed format of `references/03-initiative-research.md`. Fetch the primary page behind any claim that reaches the deliverable. Summarise sources in your own words; never reproduce vendor or analyst text.

## Guardrails

- Public sources only unless the user provides internal data; never move confidential data to external services.
- Never assert that a company does not have a capability; say what was searched and that no public evidence was found.
- Label every estimate, derived baseline, stretch mapping and frontier figure; keep frontier and physical-AI value outside the base case unless a pilot exists.
- No investment advice, no employee evaluation, no hiring judgements.
- Do not name vendors in client deliverables unless the user asks; keep vendor long-lists in the research log.
- No internal codes, tool names, paths or other companies' names in deliverables.
- If filings cannot be found or read, say which figures are missing and continue with clearly labelled estimates rather than stopping.

## Edge cases and fallbacks

| Situation | What to do |
|---|---|
| Private company or subsidiary with thin disclosure | Triangulate from parent segment notes, debt documents, rating reports and industry ratios; label baselines "estimate"; cap evidence at partial |
| Filings cannot be found or read | Name the missing statements, continue with labelled estimates, and list what management should confirm |
| No obvious peers | Use the closest archetype peers from adjacent sectors plus internal dispersion; say so in the gap table |
| Non-US reporting (IFRS, other currency) | Keep the reporting currency; normalise lease and inventory effects before comparing |
| User supplies internal data | Prefer it for pools and dispersion; keep it out of external tools; upgrade evidence only where it supports a rate |
| User supplies an existing initiative list or register | Map it to the data dictionary, run the calculator first, and report FAILs before adding anything new |
| Conflicting figures between sources | Use the audited filing; log the conflict in the Baseline sheet |
| More than 40 initiatives | Merge by decision, owner and pool before sizing |
| Python is unavailable | Build the register as a workbook with the formula patterns in `references/06-reconciliation.md` and a Tie-out sheet |
| A required view leaves cells empty | Re-map only with documented support, flag stretch moves, never invent initiatives |
| The user asks to name vendors or include frontier value in the base case | Do it only on explicit request, and label it in the deliverable |
| Group with a flagship unit (system and hospital, group and business unit) | Size both; benchmark each against its own kind; scale unit pools by driver; present the unit as the pilot (`references/01-framing-and-baseline.md`, section 1.9) |
| Functional audience (for example an operations lead) | Re-cut by decision rights: headline owned value, show informed value separately (section 1.10) |
| The user asks for benefit only, without costs | Leave costs blank, say so in every deliverable, and do not quote payback |
| The company already has the capability (agents, data platform, planning AI) | Build on it: size the scale-up gap only, never a second version |
| A workbook register carries a hard-coded independent-calculation column | Regenerate it from the inputs after every change before overwriting (`references/06-reconciliation.md`, section 6.9) |
| Seasonal or cyclical metric in the baseline | Same quarter year on year, the company's own range, and a macro sensitivity |

## Quick start

User: "Build an AI value case for <distributor> from its latest annual report."
1. Frame: 60% distribution-led, 40% price/margin-led; CEO question on EBITDA margin.
2. Baseline: value tree and value-of-one-point table (1% price, 1% volume, 1 point of product cost, 1 day of receivables, 1 inventory turn).
3. Gaps: peer table in money; AI-addressable range per lever.
4. Research: 60 ideas, merged to 28 initiatives; six-lens log; 3 signature moves.
5. Size and tie out: register, then the calculator; zero FAIL.
6. Platform, story (brand, key statement, journey), roadmap; report via `docx`, register via `xlsx`.
Reply: the answer first (EBITDA, cash and capex separately, margin points, investment, payback), then the deliverables.

## Reference index

| File | Covers |
|---|---|
| `references/01-framing-and-baseline.md` | Archetypes, CEO question, sources, value tree, KPI formulas, normalisation, value of one point |
| `references/02-gaps-and-levers.md` | Peer and internal gaps, AI-addressable share, lever rows, process columns, lever and KPI library by archetype |
| `references/03-initiative-research.md` | Idea generation, decision framing, merging, six-lens research, maturity ladder, novelty, creativity tests, feasibility, build/buy/partner, research log |
| `references/04-technology-and-solution-catalog.md` | 20 technique families with decisions, methods, data, readiness, market solution categories and planning priors |
| `references/05-sizing.md` | Measures, core formula, lever formula library, evidence weights, overlap haircuts, ramp, economics, sanity checks, rounding, worked example |
| `references/06-reconciliation.md` | Register principle, tie-out matrix, FAIL/WARN checks, calculator, workbook formulas, change control, presentation moves |
| `references/07-platform-design.md` | Platform canvas, standard engines, macro and demographic placement, new business models |
| `references/08-story-and-deliverables.md` | Pillar mapping, journey templates, brand and key statement, writing rules, audience failure modes |
| `references/09-roadmap-governance.md` | Waves, delivery cards, KPI trees, value realisation, operating model, risks, responsible AI |
| `references/10-quality-gates.md` | Step gates and the final pre-delivery checklist |
| `templates/` | Register template, example register, data dictionary, calculator config, report outline |
| `scripts/value_register.py` | Computes, builds views, checks ties and scans documents; v1.1 adds PLAN, BUILDS_ON, TRANSFER, EVIDENCE, STALE_POOL and FORMULA checks and accepts `<measure>_low_entered` columns |

Version 1.1 (December 2026): like-for-like peers and comparator roles, plan reconciliation, builds-on, evidence fit, regulatory screen, baseline timing, shared-engine costing, register hygiene and the findings-led executive flow.
