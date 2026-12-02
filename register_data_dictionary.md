# Register data dictionary

- One row per initiative.
- Units: the register currency, in millions, unless the config says otherwise.
- Rates, addressable shares and haircuts are decimals (0.05 = 5%). A value written with a % sign is also accepted.
- Every derived value is calculated, never typed in.

## Identity and story

| Column | Required | Allowed or format | Meaning |
|---|---|---|---|
| id | Yes | Unique, short (letter for lever plus number) | Stable key used in every view |
| name | Yes | Outcome-led name | "Cost-aware deal pricing", not a technique name |
| decision | Yes | "Decide what, for whom, how often, using which signal, instead of which rule" | The decision sentence |
| problem | Yes | Text | What goes wrong today and what it costs |
| ai_does | Yes | Text | Mechanism in one or two sentences |
| today_maturity | Yes | 0-6 | Decision maturity ladder (`references/03-initiative-research.md`) |
| today | Yes | Text, with source in the research log | Current practice |
| new_because | Yes | Text | What is new versus today |
| novelty | Yes | table_stakes, catch_up, leading, frontier | Novelty class |
| technique | Yes | Catalog family | Main technique |
| engine | Yes (view) | Platform engine code | Engine it belongs to |

## Primary assignments (exactly one value each; these drive the views)

| Column | Required | Meaning |
|---|---|---|
| lever | Yes | foundation, price_value, cost_to_serve, product_cost, cash_capital, new_revenue |
| process_area | Yes | Company process area code |
| pillar | Yes | Client strategy pillar (primary) |
| pillar_mapping | Recommended | Every pillar the initiative supports, separated by semicolons. Information only, never summed. |
| journey_step | Yes | Customer-journey step, or behind_the_scenes |
| wave | Yes | 1, 2 or 3 (must match a ramp in the config) |
| owner_function | Yes | Accountable business function |
| stretch | No | Y when the primary pillar was moved for presentation with weak support |
| stretch_note | When stretch = Y | Reason, for disclosure |

## Evidence and overlap

| Column | Required | Meaning |
|---|---|---|
| evidence | Yes when there is value | priced, partial or hypothesis (weights set in the config) |
| evidence_grade | Recommended | Best source grade behind the rate, A-E |
| base_case | No | N keeps the row out of base totals (frontier appendix); blank means Y |
| overlap_group | When pools are shared | Group code; at least two members |
| overlap_haircut | When in a group | Decimal, 0 or more and below 1 |

## Value inputs (repeat for each measure: `ebitda_`, `cash_`, `capex_`)

| Column | Meaning |
|---|---|
| `<m>_pool` | Baseline money the lever acts on (from the Baseline sheet) |
| `<m>_addressable` | Share of the pool reachable; blank means 1 |
| `<m>_rate_low`, `<m>_rate_high` | Improvement rates from research |
| `<m>_low`, `<m>_high` | Use instead of pool x rate when the value is not a simple product (for example days of DSO). If both are given, they must equal pool x addressable x rate within 1%. |

Leave a measure blank when the initiative has no value in it.
- **EBITDA** is the annual run-rate.
- **Cash** is one-time.
- **Capex** is the amount avoided over the stated horizon.

## Cost and readiness

| Column | Meaning |
|---|---|
| one_time_cost | One-time investment attributed to the initiative (foundation rows carry the platform cost) |
| annual_run_cost | Annual run cost at full ramp |
| feasibility | Average of the five 1-5 feasibility scores |
| sources | Research-log references, plus any formula note |

## Calculated by `scripts/value_register.py` (never typed in)

| Column | Calculation |
|---|---|
| weight | The evidence weight for the row's evidence class |
| `<m>_low`, `<m>_high` | Entered values, or pool x addressable x rate |
| `<m>_mid` | (low + high) / 2 |
| `<m>_low_w`, `<m>_weighted`, `<m>_high_w` | Value x weight x (1 - overlap_haircut) |
| `ebitda_y1` ... `ebitda_yN` | Weighted EBITDA x the wave's ramp |

## v1.1 fields

| Column | Required | Allowed or format | Meaning |
|---|---|---|---|
| plan_link | When management has announced targets | in_plan, extends_plan, not_in_plan | Position against the company's own announced plan; inside-plan value is a share of the target, never an addition |
| builds_on | When today_maturity is 3 or more | Text with a dated source | The existing capability the initiative extends; size the scale-up gap only |
| stakeholder | Recommended | Role, not a name | Lead stakeholder for the owner function (for example "System CFO; VP Revenue Cycle") |
| evidence_fit | Yes when valued | same, adjacent, different | Transferability of the benchmark to this product and decision |
| benchmark_check | Recommended | conservative, within, directional, none, above, enabler | Position of the estimated move against the published evidence; different-fit evidence can only be directional |
| flagship | No | Flagship or story-flow code | Groups initiatives into the executive story flows |
| <measure>_low_entered, <measure>_high_entered | When value is not pool x rate | Number | Entered range; also accepted as <measure>_low / <measure>_high. Write the formula in `sources` |

