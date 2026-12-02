# Step 8: Strategy story and deliverables

## 8.1 Map to the client's strategy

- **Use the client's own language.** Use its strategy pillars, program names and vocabulary. Never rename them.
- **One primary pillar per initiative.** Record any other pillar the initiative supports in `pillar_mapping`.
- **Build the lever x pillar grid.**
  - Put the Foundation row first.
  - Each cell shows the number of initiatives and a 2-4 word description.
  - The descriptions must differ by pillar within a row. Examples:

    | Lever row | Pillar 1 | Pillar 2 | Pillar 3 |
    |---|---|---|---|
    | Finance and control | faster close, leaner overhead | demand-driven forecasting | cost to serve by customer |

- **Empty cells.** Handle them with the rules in `06-reconciliation.md` 6.6.

## 8.2 Tell it in two directions

- **Top-down (internal view):** levers → process areas → pillars → value. This is for the CFO and the operating leaders.
- **Bottom-up (customer view):** the customer's journey. For each moment, show:
  - what the customer experiences;
  - what AI does for them;
  - what is new versus today;
  - which pillar the customer feels;
  - the initiatives behind it, and their value.

**Journey templates (adapt the words):**

| Business type | Steps |
|---|---|
| Business-to-business supply and distribution | Sign (contract, pricing, terms, credit) → Source (sourcing allocation, availability, network) → Set up (installation, onboarding, connected assets) → Sustain (replenishment, monitoring, maintenance, billing, service) → Scale (cross-sell, upgrades, tiers, expansion) |
| Considered consumer purchase | Discover → Choose and configure → Buy and finance → Receive or move in → Own and maintain → Renew, refinance or refer |
| Recurring service | Onboard → Use → Support → Renew → Expand |

- **Journey tie-out.** Every initiative maps to exactly one step, or to "behind the scenes". The journey totals tie to the register.
- **Single count.** Add a caption note that each initiative is counted once.

**Customer journey table columns:**

| Step | The customer's moment | What AI does for the customer | New versus today | Pillar the customer feels | Initiatives and value |
|---|---|---|---|---|---|

## 8.3 Brand, mnemonic and key statement

- **Brand:**
  - One to three words that evoke the customer outcome, such as "always on", "hands-free" or "one view".
  - A tagline in the pattern "We run X, so you can run Y".
  - Avoid jargon and acronyms the audience must decode.
- **Mnemonic:** use alliteration or a short sequence (for example five steps that start with the same letter), so the journey is remembered.
- **Key statement block,** placed at the very top, before any detail:

  | Part | Content |
  |---|---|
  | What | One sentence on what the program is and for whom |
  | How | One sentence naming the journey steps or engines, and the signature move |
  | Why it pays | Weighted EBITDA, margin points, one-time cash, capex avoided (each separate), investment, payback |

- **Signature moves:** name 2-3 explicitly. Say why each is new, and how it was verified.

## 8.4 "How to read the numbers" box (mandatory, next to the first figure)

1. **Three separate measures.** Name each: EBITDA per year, one-time cash and capex avoided. Say that they are never added.
2. **Ranges, then evidence weights.** Each initiative has a low-high range. Its midpoint is weighted by evidence: priced 70%, partial 50%, hypothesis 25%.
3. **Overlap haircuts.** Overlapping initiatives are haircut so the same money is not counted twice.
4. **One worked example in plain words.** Use the pattern in `05-sizing.md` 5.9.

## 8.5 Report outline

Use `templates/report_outline.md`.
- Keep chapter 1 short and CEO-level.
- Put detail and method in later chapters and appendices.

## 8.6 Writing rules

- **CEO level, benefits first.**
  - Plain language.
  - One idea per paragraph.
  - Tables for comparisons.
  - Mid-to-high level; push detail to the appendices.
- **No internal names in the narrative.**
  - Initiative IDs appear in tables and appendices only.
  - Never name the author's employer, internal programs, tools, file paths, or other companies the method was learned on.
- **Every number comes from the register or the baseline.** Clear the document scan in step 6.
- **Label the uncertain items.**
  - Frontier and unverified items are labelled.
  - Capability gaps are worded "to confirm with management".
- **Merge rather than add.** When new ideas arrive, merge them into existing sections, engines or bullets before creating new sub-sections.

## 8.7 Deliverable routing

| Deliverable | Route | Contents |
|---|---|---|
| Word report | `docx` skill | Built from the report outline |
| Slides | `pptx` skill | One slide each: key statement, value summary (three measures), lever x pillar grid, customer journey, platform, signature moves, roadmap, governance; appendix slides for the initiative list and method |
| Register workbook | `xlsx` skill | The pattern in `06-reconciliation.md` 6.5 |

## 8.8 Audience failure modes (check before every delivery)

| Symptom an executive reports | Cause | Fix |
|---|---|---|
| "Many concepts are already well known" | Table stakes lead the story; there is no "new versus today" | Novelty classes, signature moves, and "Today / With AI / New because" lines |
| "There is no key point" | Findings are spread across sections | Key statement block at the top: What, How, Why it pays |
| "I am confused by the calculation" | Measures mixed; weights unexplained; rounding drift | "How to read the numbers" box, a worked example, and tie-out with rounding that sums |
| "Hard to remember" | No brand or structure | Brand, tagline and journey mnemonic |
| "Is that true for us?" | An unverified claim about current capability | L1 evidence with dates, and "no public evidence found" wording |
| "The totals do not match" | Headline built from rounded parts, or a stale number | Headlines from `summary.json`; the number map; the document scan |
| "Where is the creativity?" | Only software ideas | Physical-AI and cross-industry signature moves, sized in the appendix if unproven |
| "Too many bullets" | Ideas appended, not merged | Fold them into the platform engines and one row per lever |

## 8.9 Findings-led executive flow

For an executive or board audience, order the deck as a chain: **why now, then how, then impact, then why believe, then why me (when pitching a role)**.
1. **Findings.** The decline and its causes, each with a number: costs versus revenue, segment losses, flagship performance, the gap to the like-for-like peer. Add a margin or returns chart and a "so what" box that sizes AI's share of the decline and names what AI cannot fix (payer mix, rates, a portfolio exit).
2. **Levers ranked by margin impact.** A bar chart plus a lever-by-technology map: ML/DL prediction, GenAI/LLM, agentic AI, optimisation, simulation, computer vision, IoT/physical AI, analytics.
3. **One slide per lever or flow**, ranked by EBITDA:
   - **What is happening:** three facts with numbers.
   - **Imagine:** one scenario paragraph in plain words.
   - **Agent flow:** four to six steps ending in a human approval step.
   - **Impact:** EBITDA, cash, range, the pilot unit's share, lead stakeholders and the KPIs to move.
   - **Technology chips:** used ones filled.
   - **Initiatives:** with values.
   - **Footnote:** what it builds on among the client's existing capabilities.
4. **Impact in the measures the industry reports**, with scenarios and concentration risk.
5. **Why believe:** the evidence buckets after transferability re-grading, stage gates, the first 100 days and the regulatory guardrails.
6. **Plan and method:** roadmap by wave, benchmarks labelled peer, context, stretch or group, the sizing method, and an **estimation-residual disclaimer** whenever baselines are derived (for example "no published unit P&L; pools from segment notes and a national cost mix").

For a functional audience, headline only the owned value (`01-framing-and-baseline.md`, section 1.10).

**Bio or "why me" slide:** a "what this program needs, then what I have done" table drawn only from the resume, plus a 100-day plan.
