# Step 6: Reconciliation and tie-out

Goal: every number in every deliverable can be traced to one register row or one sourced baseline figure, and every view adds up to the same totals for each of the three measures.

## 6.1 Single-register principle

- **One row per initiative.** Inputs are entered once. Every derived value (low, high, midpoint, weighted, in-year amounts) is calculated, never typed in.
- **One primary value per view dimension.** Each initiative has exactly one primary value in each of these dimensions, and is counted once in each:
  - lever
  - process area
  - strategy pillar
  - journey step
  - wave
  - platform engine
  - novelty class
  - evidence class
  - owner function
- **Secondary tags are information only.** Columns such as `pillar_mapping` and `secondary_*` are never summed.
- **Baselines live in their own sheet.** Baseline financial figures are kept in a separate sheet with their sources, and are the only other source of numbers in a deliverable.

Columns and allowed values are listed in `templates/register_data_dictionary.md`.

## 6.2 The tie-out matrix

For each measure (EBITDA, cash and capex) and each view:
- the sum of the group values equals the register total;
- the sum of the group counts equals the number of initiatives.

For cross-tabs (for example lever x pillar):
- the row totals, the column totals and the grand total all agree;
- the grand total equals the register total.

Tie-out is required at each of four levels:
1. **Full precision:** exact.
2. **Displayed tables:** after largest-remainder rounding, the displayed parts sum to the displayed total. In cross-tabs, cells are rounded so that every row and column total equals the matching single-dimension view exactly. Only when no such rounding exists is flat rounding used, with a note.
3. **Headlines:** equal the rounded register totals.
4. **Narrative:** every money figure in the text traces to the register, the baseline, or a declared known number.

## 6.3 Checks and severities

### FAIL (fix before anything is delivered)

- An ID is blank or duplicated.
- A required view dimension is blank (the row would fall into an "unassigned" group).
- A value is outside its allowed list (when lists are configured).
- An evidence class is not priced, partial or hypothesis (or the configured equivalent).
- Low is greater than high; only one of low or high is given; or a rate or haircut is outside 0-1.
- Entered low or high differs from pool x addressable share x rate by more than the tolerance.
- A view or cross-tab total differs from the register total, for any measure.
- A headline differs from the rounded register total.
- A ramp is not monotonic, or exceeds 100%.
- Uplift is above the hard cap on weighted EBITDA as a share of baseline EBITDA (default 25%).

### WARN (disclose or fix)

- A required grid has empty cells. Fill them only by a legitimate re-mapping (6.6).
- A row is marked as a stretch move; list it for disclosure.
- The primary pillar is not in the documented `pillar_mapping`, and the row is not flagged as stretch.
- An overlap group exceeds its pool cap.
- A sanity check falls outside its typical band (`05-sizing.md` 5.8).
- An initiative has no value in any measure and is not a foundation item.
- A money figure in the document cannot be traced.
- A money figure in the document equals EBITDA plus cash, or plus capex: a possible mixing of measures.
- A wave has no ramp configured (the default ramp is used).
- Double rounding: the table precision and the headline precision show the same total differently (for example 103.5 in tables, 103 in the headline). Use one precision for that figure.
- The same total appears in the document at two precisions (for example $103.5M and $104M).

## 6.4 The calculator (`scripts/value_register.py`)

```
python scripts/value_register.py --register register.csv --config register_config.json --out tieout/ \
       [--headlines headlines.json] [--doc-text report.md] [--known-numbers baseline.csv]
```

- **Inputs:**
  - The register, as a CSV file or an xlsx workbook; a workbook is read from its "Register" sheet, or from the first sheet if there is none.
  - The config, which sets:
    - evidence weights;
    - allowed values;
    - views and grids;
    - ramps;
    - display precision;
    - baseline financials;
    - thresholds;
    - known numbers.
  - The headlines: the figures the document states, in the form `{"ebitda": 198, "cash": 175, "capex": 22.5, "initiatives": 32, "margin_points": 2.35, "one_time_cost": 25}`.
  - The document text: the deliverable exported to text or markdown.
- **Outputs, written to `--out`:**
  - `register_computed.csv`: every input and derived column.
  - `views.md`: every view and cross-tab, with counts, IDs, and rounding that sums.
  - `summary.json`: totals by measure and scenario, economics, sanity values, and rounded headline values.
  - `check_report.md`: FAIL, WARN and INFO lines, plus the list of untraced document numbers.
- **Exit code:** 1 if any FAIL, otherwise 0.

**Loop:**
1. Fix the register (never the document) and re-run until there are zero FAILs.
2. Paste the tables from `views.md` and the figures from `summary.json` into the deliverable.
3. Export the document, run again with `--doc-text`, and clear every untraced number. Either correct it in the document, or add it to the known numbers with its source.

## 6.5 Workbook pattern (when the register is an Excel deliverable)

Build it with the `xlsx` skill. Every derived cell is a formula, and there are no typed totals.

| Sheet | Content |
|---|---|
| README | Purpose, measures, weights, how to update |
| Assumptions | Evidence weights, ramps, precision, thresholds, discount rate, horizon |
| Baseline | Sourced financials (metric, value, period, source, access date, type) |
| Register | Inputs plus formula columns |
| Views | One block per dimension: counts and sums per measure |
| Crosstab | Lever x pillar (counts and EBITDA); lever x process area |
| Tie-out | One check cell per view and measure, plus headline checks |
| Overlap | Groups, pools, members, haircuts, cap test |
| Sources | Research log |
| Change log | Date, ID, field, old value, new value, reason |
| Doc fixes | Number map (where each number appears in the deliverables) and the fixes needed |

**Formula patterns:**

| Column or cell | Formula |
|---|---|
| Low (calculated) | `=IF(COUNT([@pool],[@rate_low])=2,[@pool]*IF([@addressable]="",1,[@addressable])*[@rate_low],[@low_entered])` |
| Midpoint | `=AVERAGE([@low],[@high])` |
| Weight | `=XLOOKUP([@evidence],Assumptions!$A$5:$A$7,Assumptions!$B$5:$B$7)` |
| Weighted | `=[@midpoint]*[@weight]*(1-[@overlap_haircut])` |
| View value | `=SUMIFS(Register[ebitda_weighted],Register[lever],$A5)` |
| View count | `=COUNTIFS(Register[lever],$A5)` |
| Tie check | `=IF(ABS(SUM(Views!C5:C10)-SUM(Register[ebitda_weighted]))<0.001,"OK","CHECK")` |
| Unassigned check | `=IF(COUNTIFS(Register[lever],"")=0,"OK","CHECK")` |
| Headline check | `=IF(ROUND(SUM(Register[ebitda_weighted]),0)=Assumptions!$B$20,"OK","CHECK")` |

**Display rounding.** Keep exact values in the workbook (number format `0.0`). Presentation tables in the document or slides use the calculator's largest-remainder output, so the displayed parts always sum to the displayed totals.

## 6.6 Presentation moves (filling the grid)

When a view must show every cell filled (for example lever x strategy pillar):

1. **Candidates.** Only an initiative whose documented mapping (`pillar_mapping`, or its description) genuinely supports the target cell can move.
2. **Move the primary value.** Change the primary assignment. Never duplicate the initiative's value across cells.
3. **Flag weak moves.** If the support is weak, set `stretch = Y` and give a reason in `stretch_note`. The deliverable notes stretch moves.
4. **Recompute and show the effect.** Re-run the calculator, then show the before and after counts and values for each pillar.
5. **Never invent.** Do not create an initiative just to fill a cell. An empty cell is an honest gap, and an opportunity to name.

## 6.7 Change control and the number map

- **Version and log changes.** Version the register (v1, v2, ...) and log every change.
- **Keep a number map.** List every place a number appears, for example:
  - executive summary, paragraph 2: weighted EBITDA total;
  - table 3: pillar view;
  - slide 4: payback.
- **After any change:**
  1. Re-run the calculator.
  2. Update every location in the number map.
  3. Re-run the document scan.
- **Inconsistency log.** Track and resolve before delivery:
  - label drift (the same initiative named differently);
  - primary values that conflict with documented mappings;
  - initiatives that were merged or split;
  - stale numbers.

## 6.8 Outputs

1. A clean check report (zero FAIL, with the WARN lines dispositioned).
2. Views and cross-tabs with rounding that sums.
3. Headline sheet and number map.
4. A disclosure note listing stretch moves and frontier items outside the base case.

## 6.9 Register hygiene (v1.1)

- **Entered ranges.** Where value is not pool x rate, put the range in `<measure>_low_entered` / `<measure>_high_entered`; the calculator also accepts `<measure>_low` / `<measure>_high`. Write the formula in words and numbers in `sources` (for example "write-offs 80.6 x 10-30% less 6% x cash released"), and link each input to a Baseline cell.
- **Pools link to the Baseline sheet.** Never retype a pool. Pass the baseline as `--known-numbers`: the calculator warns when a pool is within 3% of, but not equal to, a known figure, which is the usual sign of a stale or mis-based input.
- **Independent calculation is regenerated, never hard-coded.** When a workbook carries an independent-calculation column in its Tie-out, recompute it from the register inputs with the script (or a second method) after every change, and only then overwrite the column. A FAIL against stale independent values is the expected signal that it needs regenerating.
- **Headline cells.** Update the stated headline (Assumptions or headlines JSON) in the same change as the register, then re-run.

New calculator checks:
- **PLAN** (`plan_link` split, incremental value);
- **BUILDS_ON** (maturity 3 or more with no named capability);
- **TRANSFER** (different-product evidence classed conservative, within or priced is a FAIL);
- **EVIDENCE** (share at or below evidence);
- **STALE_POOL**;
- **FORMULA** (entered ranges with no written formula).
