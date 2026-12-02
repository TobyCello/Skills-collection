---
name: deal-intake-screening
description: Screens an uploaded M&A deal package as soon as files arrive. First identifies the business line (USON - US Oncology New CSA/MSO, or PRISM), then maps every file to that line's approved data checklist (USON 17 items / PRISM 11 items) and returns a coverage report with status COMPLETE, INCOMPLETE or NEEDS_REVIEW. Use whenever a user uploads acquisition / deal documents, asks "what's missing", or asks which checklist a package belongs to.
---

# Deal Intake Screening (USON / PRISM)

Run this skill **immediately when a user uploads deal files**, before any
template work. It answers two questions in order:

1. **Which business line is this deal?** (USON or PRISM)
2. **Which checklist item does each file satisfy, and what is still missing?**

## Source of truth

| Line | Checklist | Items |
|---|---|---|
| USON | `Copilot Knowledge Vault/USON Data Checklist.xlsx` ("US Oncology - New CSA (MSO) Valuation Data Checklist") | 17 items. Required (Y/N) and Rank (Critical / Ideal / Optional / Due-Dilligence) |
| PRISM | `Copilot Knowledge Vault/PRISM Data Checklist.xlsx` | 11 items. No required flag in the source, so **all 11 are treated as required** |

`references/checklists.json` copies these item names, required flags,
ranks and conditions, and adds keyword heuristics for screening. If either
source checklist changes, update the JSON. A quick way to check for changes:
run `sharepoint_metadata_filter` on the Copilot Knowledge Vault folder and
compare the files' `lastModified` dates.

USON required items (Critical): 1. QoE OR P&L, 2. CIM OR Practice Information,
3. Drug Reporting (*only if the target is not a McKesson customer*),
4. PSA (*only if active PSAs exist*). Items 3 and 4 are conditional, so always ask
the user whether the condition applies before you treat either one as truly missing.

## Workflow

### Step 1: Inventory the upload
- Use the files the user has already uploaded (`/app/uploads/` or the reported tool path). Don't ask for them again.
- If the user has a deal open already, run the screener again on the **whole accumulated package**, not just the newest file.
- Assign or keep a **Deal ID**. Pass it with `--deal-id`.

### Step 2: Run the screener
```bash
python /app/skills/deal-intake-screening/scripts/screen_package.py "<file_or_folder>" ["<more files>" ...] --deal-id "<DEAL_ID>" --out-dir /app/workspace/deal_screening/<DEAL_ID>
```
- The screener accepts files, folders and `.zip` archives. Supported types: xlsx/xlsm/xls, csv, pdf, docx, pptx, txt, md.
- It writes `screening_result.json` and `screening_report.md` and prints the report.
- Add `--line USON` or `--line PRISM` when the user has stated the line, or after the user confirms it.

### Step 3: Business-line decision
The script scores signals found in file names, sheet names, titles/headers and sampled body text:
- **USON signals:** US Oncology, USON, oncology, hematology, chemo, infusion, radiation oncology, CSA, MSO, and weaker ones (QoE, CIM, PSA, drug utilization, wRVU).
- **PRISM signals:** PRISM, retina, ophthalmology, intravitreal, anti-VEGF, Eylea, Lucentis, Avastin, Vabysmo, and weaker ones (injection, insurance collections, EBITDA adjustment, visit data).

How to read the result:
- **high / medium confidence:** State the detected line and the evidence for it. If confidence is medium, ask the user to confirm.
- **undetermined / ambiguous:** Status is `NEEDS_REVIEW`. The report shows a preview mapping for both lines. Ask the user: *"Is this a USON or a PRISM deal?"* Then re-run with `--line`.
- If the user names the line, that overrides detection.

### Step 4: Explain the classification
Show the user the report's two tables:
1. **File classification**: each file, the checklist item(s) it maps to, confidence, and evidence. One file can cover several items. For example, a QoE often contains a balance sheet; that shows as a *secondary* match.
2. **Checklist coverage**: every checklist item with its state:
   - `FOUND`: matched with medium or high confidence
   - `WEAK_MATCH`: low-confidence match. Open the file and confirm it before relying on it.
   - `MISSING`: no file matched

For files marked `WEAK_MATCH` or `UNCLASSIFIED`, open them and inspect the
contents with the matching analyzing-* skill. Then correct the mapping by hand
in your answer. Don't guess.

### Step 5: Status
| Status | Rule |
|---|---|
| COMPLETE | Every required item is FOUND and there are no extraction errors |
| INCOMPLETE | At least one required item is MISSING |
| NEEDS_REVIEW | Business line undetermined, a required item is only a WEAK_MATCH, or a file failed extraction (e.g., scanned PDF) |

COMPLETE means **checklist coverage only**. It does not mean the data has been
validated, and it never means investment approval.

### Step 6: Next actions
- **INCOMPLETE:** List the missing items, grouped (financial / clinical-volume / compensation / legal-HR). For each one, give the description and comments from the checklist so the user knows why it's needed. Don't ask for anything another file already covers. Offer to draft an email to the deal contact. Send it only after the user approves the recipient and the text. Then set the deal status to `AWAITING_INFORMATION`.
- **COMPLETE:** Set the status to `READY_FOR_TRANSFORMATION` and continue with template preparation (financial-data-preparation skill).
- **NEEDS_REVIEW:** Resolve the specific open questions with the user first.

## Response template
```
Deal ID: <id> | Business line: <USON/PRISM> (<confidence>) | Status: <status>
Files screened: <n> (skipped: <n>)
<file classification table>
<checklist coverage table, with required items first>
Missing / to confirm: <grouped list with checklist reasons>
Next step: <email draft offer / confirm line / proceed to template>
```

## Guardrails
- Classify only from the checklists in `references/checklists.json`. Never invent checklist items.
- Report every uploaded file, including skipped or unsupported ones.
- A matched file shows that a document is present. It doesn't validate the content. Don't extract or create financial numbers in this step.
- Keep the same Deal ID across re-screens and all later workflows.
