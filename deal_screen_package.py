#!/usr/bin/env python3
"""Deal intake screening: detect business line (USON / PRISM) for an uploaded
deal package and classify every file against that line's data checklist.

Usage:
  python screen_package.py <file_or_dir> [more files/dirs ...]
         [--line USON|PRISM] [--checklists PATH] [--out-dir DIR] [--deal-id ID]

Outputs (in --out-dir, default /app/workspace/deal_screening):
  screening_result.json   machine-readable result
  screening_report.md     human-readable report
Also prints the markdown report to stdout.
"""
import argparse
import csv
import json
import os
import re
import sys
import zipfile
from collections import defaultdict
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CHECKLISTS = os.path.join(HERE, "..", "references", "checklists.json")
SUPPORTED = {".xlsx", ".xlsm", ".xls", ".csv", ".txt", ".pdf", ".docx", ".pptx", ".md"}
MAX_BODY_CHARS = 200_000   # cap text read per file
MAX_ROWS_PER_SHEET = 300   # rows sampled per sheet (headers/labels live near the top)

# Weights by where a keyword is found
W_FILENAME, W_STRUCTURE, W_BODY = 6.0, 3.0, 1.0


# --------------------------------------------------------------------------- extraction
def _norm(s):
    s = str(s).lower().replace("_", " ").replace("–", "-")
    return re.sub(r"\s+", " ", s)


def extract(path):
    """Return dict(structure=str, body=str, sheets=[...], error=str|None)."""
    ext = os.path.splitext(path)[1].lower()
    structure, body, sheets, err = [], [], [], None
    try:
        if ext in (".xlsx", ".xlsm"):
            import openpyxl
            wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
            for ws in wb.worksheets:
                sheets.append(ws.title)
                structure.append(ws.title)
                for i, row in enumerate(ws.iter_rows(values_only=True)):
                    if i >= MAX_ROWS_PER_SHEET:
                        break
                    cells = [str(c) for c in row if c is not None and str(c).strip()]
                    if not cells:
                        continue
                    line = " | ".join(cells)
                    (structure if i < 10 else body).append(line)  # top rows ~ titles/headers
            wb.close()
        elif ext == ".xls":
            import pandas as pd
            for name, df in pd.read_excel(path, sheet_name=None, header=None, nrows=MAX_ROWS_PER_SHEET, dtype=str).items():
                sheets.append(name)
                structure.append(name)
                for i, row in enumerate(df.fillna("").values.tolist()):
                    line = " | ".join(c for c in row if str(c).strip())
                    if line:
                        (structure if i < 10 else body).append(line)
        elif ext == ".csv":
            with open(path, newline="", encoding="utf-8", errors="replace") as f:
                for i, row in enumerate(csv.reader(f)):
                    if i >= MAX_ROWS_PER_SHEET:
                        break
                    line = " | ".join(c for c in row if c.strip())
                    if line:
                        (structure if i < 10 else body).append(line)
        elif ext in (".txt", ".md"):
            with open(path, encoding="utf-8", errors="replace") as f:
                txt = f.read(MAX_BODY_CHARS)
            lines = txt.splitlines()
            structure, body = lines[:10], lines[10:]
        elif ext == ".pdf":
            import pdfplumber
            with pdfplumber.open(path) as pdf:
                for i, page in enumerate(pdf.pages[:40]):
                    t = page.extract_text() or ""
                    lines = t.splitlines()
                    if i < 2:
                        structure += lines[:15]
                        body += lines[15:]
                    else:
                        body += lines
            if not "".join(structure + body).strip():
                err = "No extractable text (possibly scanned PDF; OCR needed)"
        elif ext == ".docx":
            import docx
            d = docx.Document(path)
            for p in d.paragraphs:
                if not p.text.strip():
                    continue
                if p.style is not None and p.style.name.lower().startswith(("heading", "title")):
                    structure.append(p.text)
                else:
                    body.append(p.text)
            for t in d.tables:
                for r_i, r in enumerate(t.rows):
                    line = " | ".join(c.text for c in r.cells if c.text.strip())
                    if line:
                        (structure if r_i == 0 else body).append(line)
        elif ext == ".pptx":
            from pptx import Presentation
            prs = Presentation(path)
            for slide in prs.slides:
                for shp in slide.shapes:
                    if not shp.has_text_frame:
                        continue
                    txt = shp.text_frame.text.strip()
                    if not txt:
                        continue
                    is_title = shp == getattr(slide.shapes, "title", None)
                    (structure if is_title else body).append(txt)
        else:
            err = f"Unsupported file type {ext}"
    except Exception as e:  # report, never silently drop
        err = f"{type(e).__name__}: {e}"
    s = _norm("\n".join(structure))[:MAX_BODY_CHARS]
    b = _norm("\n".join(body))[:MAX_BODY_CHARS]
    return {"structure": s, "body": b, "sheets": sheets, "error": err}


# --------------------------------------------------------------------------- matching
_rx_cache = {}


def _rx(kw):
    if kw not in _rx_cache:
        k = re.escape(_norm(kw))
        _rx_cache[kw] = re.compile(r"(?<![a-z0-9])" + k + r"(?![a-z0-9])")
    return _rx_cache[kw]


def score_keywords(keywords, fname, structure, body):
    """Weighted presence score + evidence list."""
    score, hits = 0.0, []
    for kw in keywords:
        rx = _rx(kw)
        if rx.search(fname):
            score += W_FILENAME
            hits.append(f"filename:'{kw}'")
        elif rx.search(structure):
            score += W_STRUCTURE
            hits.append(f"title/header/sheet:'{kw}'")
        else:
            n = len(rx.findall(body))
            if n:
                score += W_BODY * min(n, 3) / 1.5  # diminishing for repeats
                hits.append(f"body:'{kw}' x{n}")
    return round(score, 2), hits


def detect_line(docs, cfg, forced=None):
    lines = cfg["business_lines"]
    if forced:
        return forced, {k: None for k in lines}, "user-specified", []
    totals, evidence = {}, {}
    for key, spec in lines.items():
        t, ev = 0.0, []
        for d in docs:
            s1, h1 = score_keywords(spec["line_signals"]["strong"], d["fname_n"], d["structure"], d["body"])
            s2, h2 = score_keywords(spec["line_signals"]["weak"], d["fname_n"], d["structure"], d["body"])
            t += s1 * 2 + s2 * 0.5
            ev += [f"{d['file']}: {h}" for h in h1[:4]]
        totals[key], evidence[key] = round(t, 2), ev[:8]
    ranked = sorted(totals.items(), key=lambda x: -x[1])
    top, top_s = ranked[0]
    second_s = ranked[1][1] if len(ranked) > 1 else 0.0
    all_ev = [f"[{k}] {e}" for k, v in evidence.items() for e in v]
    if top_s < 6:
        return None, totals, "undetermined (too few business-line signals)", all_ev
    if second_s > 0 and top_s / second_s < 1.5:
        return None, totals, f"ambiguous ({top} {top_s} vs {ranked[1][0]} {second_s})", all_ev
    conf = "high" if (second_s == 0 or top_s / second_s >= 3) and top_s >= 15 else "medium"
    return top, totals, conf, evidence[top]


def classify_file(d, items):
    scored = []
    for it in items:
        s, hits = score_keywords(it["keywords"], d["fname_n"], d["structure"], d["body"])
        if s > 0:
            scored.append((s, it, hits))
    scored.sort(key=lambda x: -x[0])
    out = []
    if not scored:
        return out
    best = scored[0][0]
    for s, it, hits in scored:
        if s < 3:            # a single body mention is not enough
            continue
        if s < best * 0.5 and len(out) >= 1:   # keep secondary matches only if reasonably strong
            continue
        conf = "high" if s >= 9 else "medium" if s >= 5 else "low"
        out.append({"item_id": it["id"], "item": it["name"], "score": s, "confidence": conf,
                    "role": "primary" if not out else "secondary", "evidence": hits[:5]})
    return out[:4]


# --------------------------------------------------------------------------- main
def collect(paths):
    files = []
    for p in paths:
        if os.path.isdir(p):
            for root, _, fs in os.walk(p):
                for f in sorted(fs):
                    files.append(os.path.join(root, f))
        elif p.lower().endswith(".zip"):
            dest = os.path.join("/app/workspace/deal_screening/_unzipped", os.path.basename(p)[:-4])
            os.makedirs(dest, exist_ok=True)
            with zipfile.ZipFile(p) as z:
                z.extractall(dest)
            files += collect([dest])
        else:
            files.append(p)
    return files


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--line", choices=["USON", "PRISM"])
    ap.add_argument("--checklists", default=DEFAULT_CHECKLISTS)
    ap.add_argument("--out-dir", default="/app/workspace/deal_screening")
    ap.add_argument("--deal-id", default=None)
    a = ap.parse_args()

    cfg = json.load(open(a.checklists))
    files = collect(a.paths)
    docs, skipped = [], []
    for f in files:
        ext = os.path.splitext(f)[1].lower()
        name = os.path.basename(f)
        if name.startswith("~$") or ext not in SUPPORTED:
            skipped.append({"file": name, "reason": f"unsupported or temp file ({ext or 'no ext'})"})
            continue
        x = extract(f)
        x.update(file=name, path=f, fname_n=_norm(os.path.splitext(name)[0]))
        docs.append(x)
    if not docs:
        print("No supported files found.", file=sys.stderr)
        sys.exit(2)

    line, totals, line_conf, line_ev = detect_line(docs, cfg, a.line)
    result = {
        "deal_id": a.deal_id,
        "screened_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "business_line": line, "business_line_confidence": line_conf,
        "business_line_scores": totals, "business_line_evidence": line_ev,
        "files": [], "checklist": [], "skipped_files": skipped,
        "extraction_errors": [{"file": d["file"], "error": d["error"]} for d in docs if d["error"]],
    }

    if line is None:
        result["status"] = "NEEDS_REVIEW"
        result["status_reasons"] = [f"Business line {line_conf}; confirm USON or PRISM and re-run with --line."]
        for d in docs:
            preview = {}
            for key, spec in cfg["business_lines"].items():
                m = classify_file(d, spec["items"])
                preview[key] = f"{m[0]['item_id']} {m[0]['item']} ({m[0]['confidence']})" if m else "no match"
            result["files"].append({"file": d["file"], "sheets": d["sheets"], "matches": [],
                                    "preview_by_line": preview, "error": d["error"]})
    else:
        items = cfg["business_lines"][line]["items"]
        coverage = defaultdict(list)
        for d in docs:
            m = classify_file(d, items) if not d["error"] or d["structure"] or d["body"] else []
            result["files"].append({"file": d["file"], "sheets": d["sheets"], "matches": m,
                                    "unclassified": not m, "error": d["error"]})
            for mm in m:
                coverage[mm["item_id"]].append({"file": d["file"], "confidence": mm["confidence"], "role": mm["role"]})
        reasons, missing_req, low_req = [], [], []
        for it in items:
            cov = coverage.get(it["id"], [])
            best = max((c["confidence"] for c in cov), key=["low", "medium", "high"].index, default=None)
            state = "MISSING" if not cov else ("FOUND" if best in ("high", "medium") else "WEAK_MATCH")
            result["checklist"].append({"item_id": it["id"], "item": it["name"], "required": it["required"],
                                        "rank": it["rank"], "condition": it.get("condition"),
                                        "state": state, "best_confidence": best, "source_files": cov})
            if it["required"] and state == "MISSING":
                missing_req.append(it)
            if it["required"] and state == "WEAK_MATCH":
                low_req.append(it)
        if missing_req:
            status = "INCOMPLETE"
            reasons += [f"Missing required: {i['name']}" + (f" (conditional: {i['condition']})" if i.get("condition") else "") for i in missing_req]
        elif low_req or result["extraction_errors"]:
            status = "NEEDS_REVIEW"
        else:
            status = "COMPLETE"
        if low_req:
            reasons += [f"Weak/uncertain match for required item: {i['name']}" for i in low_req]
        if result["extraction_errors"]:
            reasons += [f"Extraction error: {e['file']} - {e['error']}" for e in result["extraction_errors"]]
        unc = [f["file"] for f in result["files"] if f.get("unclassified")]
        if unc:
            reasons.append("Unclassified files (review manually): " + ", ".join(unc))
        if line_conf == "medium":
            reasons.append("Business line detected with medium confidence; confirm with user.")
        result["status"], result["status_reasons"] = status, reasons
        result["screening_note"] = ("Keyword screening of file names, sheet names, titles/headers and sampled body text. "
                                    "Presence of a file is not validation of its contents; COMPLETE here means "
                                    "checklist coverage only, not data validation or investment approval.")

    os.makedirs(a.out_dir, exist_ok=True)
    with open(os.path.join(a.out_dir, "screening_result.json"), "w") as f:
        json.dump(result, f, indent=2)
    md = render_md(result, cfg)
    with open(os.path.join(a.out_dir, "screening_report.md"), "w") as f:
        f.write(md)
    print(md)


def render_md(r, cfg):
    L = []
    L.append(f"# Deal Package Screening{' - ' + r['deal_id'] if r['deal_id'] else ''}")
    bl = r["business_line"] or "UNDETERMINED"
    L.append(f"**Business line:** {bl} ({r['business_line_confidence']})  ")
    L.append(f"**Signal scores:** " + ", ".join(f"{k}={v}" for k, v in r["business_line_scores"].items()) + "  ")
    L.append(f"**Status:** {r['status']}\n")
    if r["business_line_evidence"]:
        L.append("Line evidence: " + "; ".join(r["business_line_evidence"][:6]) + "\n")
    L.append("## File classification")
    L.append("| File | Mapped checklist item(s) | Confidence | Evidence |")
    L.append("|---|---|---|---|")
    for f in r["files"]:
        if f.get("matches"):
            items = "; ".join(f"{m['item_id']} {m['item']}" + (" (secondary)" if m["role"] == "secondary" else "") for m in f["matches"])
            conf = "; ".join(m["confidence"] for m in f["matches"])
            ev = "; ".join(f["matches"][0]["evidence"][:3])
        elif f.get("preview_by_line"):
            items = "Pending line confirmation - " + "; ".join(f"if {k}: {v}" for k, v in f["preview_by_line"].items())
            conf, ev = "-", (f.get("error") or "")
        else:
            items, conf, ev = ("UNCLASSIFIED" if r["business_line"] else "-"), "-", (f.get("error") or "")
        L.append(f"| {f['file']} | {items} | {conf} | {ev} |")
    if r["checklist"]:
        L.append(f"\n## {r['business_line']} checklist coverage")
        L.append("| ID | Item | Required | Rank | State | Source file(s) |")
        L.append("|---|---|---|---|---|---|")
        for c in r["checklist"]:
            src = ", ".join(sorted({s["file"] for s in c["source_files"]})) or "-"
            req = "Yes" if c["required"] else "No"
            L.append(f"| {c['item_id']} | {c['item']} | {req} | {c['rank']} | {c['state']} | {src} |")
    if r["status_reasons"]:
        L.append("\n## Reasons / follow-ups")
        L += [f"- {x}" for x in r["status_reasons"]]
    if r["skipped_files"]:
        L.append("\n## Skipped files")
        L += [f"- {s['file']}: {s['reason']}" for s in r["skipped_files"]]
    if r.get("screening_note"):
        L.append(f"\n_{r['screening_note']}_")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
