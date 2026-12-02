#!/usr/bin/env python3
"""
value_register.py - compute, view, check and trace an AI value-case initiative register.

One register row per initiative. The script:
  1. computes low / high / midpoint / weighted values for EBITDA, cash and capex
     (pool x addressable share x rate, or entered low/high, checked against each other),
  2. builds every configured view and cross-tab with largest-remainder rounding so
     displayed parts always sum to the displayed total,
  3. computes portfolio economics (in-year ramp, payback, breakeven, NPV, ROI),
  4. runs FAIL / WARN / INFO checks (tie-outs, assignments, sanity bands, overlap caps,
     headline equality, untraced or mixed numbers in the document text).

Usage:
  python value_register.py --register register.csv --config config.json --out tieout/
         [--headlines headlines.json] [--doc-text report.md] [--known-numbers baseline.csv]

Exit code 1 when any FAIL is raised, else 0. Standard library only
(openpyxl is used only when the register is an .xlsx file).
"""
import argparse
import copy
import csv
import json
import math
import os
import re
import sys
from collections import OrderedDict

MEASURES = ["ebitda", "cash", "capex"]
MEASURE_LABEL = {"ebitda": "EBITDA (run-rate/yr)", "cash": "Cash release (one-time)", "capex": "Capex avoided"}

DEFAULT_CONFIG = {
    "units": "$M",
    "evidence_weights": {"priced": 0.70, "partial": 0.50, "hypothesis": 0.25},
    "allowed": {},
    "labels": {},
    "views": ["lever", "process_area", "pillar", "journey_step", "wave", "engine",
              "novelty", "evidence", "owner_function", "plan_link", "evidence_fit", "benchmark_check", "flagship"],
    "required_views": ["lever", "pillar", "journey_step", "wave", "engine"],
    "order": {},
    "crosstabs": [["lever", "pillar"], ["journey_step", "pillar"], ["lever", "process_area"]],
    "complete_grids": [["lever", "pillar"]],
    "ramps": {"1": [0.3, 0.8, 1, 1, 1], "2": [0, 0.4, 0.9, 1, 1], "3": [0, 0.1, 0.5, 0.9, 1],
              "default": [0, 0.4, 0.9, 1, 1]},
    "horizon_years": 5,
    "discount_rate": 0.09,
    "precision": {"table": 0.5, "headline": 1},
    "baseline": {},
    "addressable_gaps": {},
    "foundation_levers": ["foundation"],
    "table_stakes_values": ["table_stakes"],
    "signature_values": ["leading", "frontier"],
    "hypothesis_values": ["hypothesis"],
    "thresholds": {
        "ebitda_share_warn": 0.15, "ebitda_share_fail": 0.25,
        "margin_points_warn": 3.0,
        "cash_share_of_wc_warn": 0.20,
        "capex_share_warn": 0.30,
        "top5_share_warn": 0.60,
        "hypothesis_share_warn": 0.30,
        "table_stakes_share_warn": 0.70,
        "overlap_pool_cap": 0.25,
        "max_rate_warn": 0.50,
        "investment_ratio_low": 0.20, "investment_ratio_high": 1.50,
        "min_signature_moves": 2,
        "builds_on_maturity": 3,
        "stale_pool_rel": 0.03
    },
    "plan_inside_values": ["in_plan", "inside", "inside_plan", "in_cmd"],
    "at_or_below_evidence_values": ["conservative", "within"],
    "tolerance": {"formula_rel": 0.01, "formula_abs": 0.01},
    "known_numbers": []
}


# ----------------------------------------------------------------------------- helpers
class Checks:
    def __init__(self):
        self.items = []

    def add(self, level, code, msg):
        self.items.append((level, code, msg))

    def count(self, level):
        return sum(1 for i in self.items if i[0] == level)


def deep_merge(base, over):
    out = copy.deepcopy(base)
    for k, v in (over or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = deep_merge(out[k], v)
        else:
            out[k] = v
    return out


def norm_key(k):
    return re.sub(r"[^a-z0-9]+", "_", str(k).strip().lower()).strip("_")


def sval(v):
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v).strip()


def parse_num(v):
    """Return float or None. Accepts 1,234.5  $12  (3.5)  15%  -> 0.15. Raises ValueError."""
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip()
    if s == "" or s.lower() in ("na", "n/a", "-", "none", "null"):
        return None
    neg = s.startswith("(") and s.endswith(")")
    s = s.strip("()").replace("$", "").replace(",", "").replace(" ", "")
    pct = s.endswith("%")
    if pct:
        s = s[:-1]
    x = float(s)
    if pct:
        x /= 100.0
    return -x if neg else x


def truthy(v):
    return sval(v).lower() in ("y", "yes", "true", "1", "x")


def lr_round(values, precision):
    """Largest-remainder rounding: rounded parts sum to the rounded total."""
    if not values:
        return [], 0.0
    units = [v / precision for v in values]
    total_units = int(math.floor(sum(units) + 0.5 + 1e-9))
    floors = [math.floor(u + 1e-9) for u in units]
    k = total_units - sum(floors)
    order = sorted(range(len(units)), key=lambda i: (units[i] - floors[i]), reverse=True)
    res = floors[:]
    if k >= 0:
        for i in order[:k]:
            res[i] += 1
    else:  # defensive; mathematically k >= 0
        for i in order[::-1][:(-k)]:
            res[i] -= 1
    return [r * precision for r in res], total_units * precision


def controlled_round(matrix, row_targets, col_targets, precision):
    """Round each cell to an adjacent multiple of precision so that rows and columns sum
    exactly to the given (already rounded) targets. Returns None when no such rounding exists."""
    nr, nc = len(matrix), len(matrix[0]) if matrix else 0
    units = [[matrix[i][j] / precision for j in range(nc)] for i in range(nr)]
    fl = [[math.floor(units[i][j] + 1e-9) for j in range(nc)] for i in range(nr)]
    frac = [[(units[i][j] - fl[i][j]) > 1e-9 for j in range(nc)] for i in range(nr)]
    rd = [int(round(row_targets[i] / precision)) - sum(fl[i]) for i in range(nr)]
    cd = [int(round(col_targets[j] / precision)) - sum(fl[i][j] for i in range(nr)) for j in range(nc)]
    if any(x < 0 for x in rd + cd) or sum(rd) != sum(cd):
        return None
    # bipartite max-flow: source -> rows (rd) -> fractional cells (1) -> cols (cd) -> sink
    flow = [[0] * nc for _ in range(nr)]
    rused, cused = [0] * nr, [0] * nc
    def augment():
        # BFS over residual graph nodes: ('S'), ('r', i), ('c', j), ('T')
        from collections import deque
        prev = {("S",): None}
        q = deque([("S",)])
        while q:
            u = q.popleft()
            if u == ("S",):
                nxt = [("r", i) for i in range(nr) if rused[i] < rd[i]]
            elif u[0] == "r":
                i = u[1]
                nxt = [("c", j) for j in range(nc) if frac[i][j] and flow[i][j] == 0]
            elif u[0] == "c":
                j = u[1]
                nxt = ([("T",)] if cused[j] < cd[j] else []) + [("r", i) for i in range(nr) if flow[i][j] == 1]
            else:
                nxt = []
            for v in nxt:
                if v not in prev:
                    prev[v] = u
                    if v == ("T",):
                        path = [v]
                        while prev[path[-1]] is not None:
                            path.append(prev[path[-1]])
                        path.reverse()
                        for a, b in zip(path, path[1:]):
                            if a == ("S",):
                                rused[b[1]] += 1
                            elif b == ("T",):
                                cused[a[1]] += 1
                            elif a[0] == "r" and b[0] == "c":
                                flow[a[1]][b[1]] = 1
                            elif a[0] == "c" and b[0] == "r":
                                flow[b[1]][a[1]] = 0
                        return True
                    q.append(v)
        return False
    while augment():
        pass
    if sum(rused) != sum(rd):
        return None
    return [[(fl[i][j] + flow[i][j]) * precision for j in range(nc)] for i in range(nr)]


def round_half_up(x, precision):
    return math.floor(x / precision + 0.5 + 1e-9) * precision


def fmt(v, precision):
    if v is None:
        return ""
    if precision >= 1:
        return "{:,.0f}".format(v)
    if precision >= 0.1:
        return "{:,.1f}".format(v)
    return "{:,.2f}".format(v)


def decimals_of(token):
    token = token.replace(",", "")
    return len(token.split(".")[1]) if "." in token else 0


# ----------------------------------------------------------------------------- reading
def read_register(path):
    if path.lower().endswith((".xlsx", ".xlsm")):
        try:
            import openpyxl
        except ImportError:
            sys.exit("openpyxl is needed to read .xlsx registers; export the Register sheet to CSV instead.")
        wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
        ws = wb["Register"] if "Register" in wb.sheetnames else wb[wb.sheetnames[0]]
        rows = list(ws.iter_rows(values_only=True))
        hdr_idx = None
        for i, r in enumerate(rows):
            if any(norm_key(c) == "id" for c in r if c is not None):
                hdr_idx = i
                break
        if hdr_idx is None:
            sys.exit("No header row with an 'id' column found in the workbook.")
        header = [norm_key(c) if c is not None else "" for c in rows[hdr_idx]]
        out = []
        for r in rows[hdr_idx + 1:]:
            if r is None or all(c is None or str(c).strip() == "" for c in r):
                continue
            out.append({header[j]: r[j] for j in range(min(len(header), len(r))) if header[j]})
        return header, out
    with open(path, newline="", encoding="utf-8-sig") as f:
        rd = csv.DictReader(f)
        header = [norm_key(h) for h in rd.fieldnames]
        out = []
        for r in rd:
            row = {norm_key(k): v for k, v in r.items() if k is not None}
            if all(sval(v) == "" for v in row.values()):
                continue
            out.append(row)
        return header, out


# ----------------------------------------------------------------------------- compute
def compute(header, rows, cfg, chk):
    weights = {k.lower(): float(v) for k, v in cfg["evidence_weights"].items()}
    tol_rel = cfg["tolerance"]["formula_rel"]
    tol_abs = cfg["tolerance"]["formula_abs"]
    H = int(cfg["horizon_years"])
    ramps = {}
    for w, arr in cfg["ramps"].items():
        arr = [float(x) for x in arr]
        if any(arr[i] < arr[i - 1] - 1e-12 for i in range(1, len(arr))) or any(x > 1 + 1e-12 or x < 0 for x in arr):
            chk.add("FAIL", "RAMP", "Ramp for wave '%s' must be non-decreasing and between 0 and 1: %s" % (w, arr))
        arr = (arr + [arr[-1]] * H)[:H] if arr else [1.0] * H
        ramps[str(w)] = arr
    if "default" not in ramps:
        ramps["default"] = [1.0] * H

    seen = set()
    comp = []
    for n, row in enumerate(rows, start=1):
        rid = sval(row.get("id"))
        where = "row %d (%s)" % (n, rid or "no id")
        if not rid:
            chk.add("FAIL", "ID", "%s: blank id" % where)
        elif rid in seen:
            chk.add("FAIL", "ID", "%s: duplicate id" % where)
        seen.add(rid)
        c = OrderedDict((k, sval(row.get(k))) for k in header if k)
        c["id"] = rid
        c["base_case"] = "N" if sval(row.get("base_case")).lower() in ("n", "no", "false", "0") else "Y"

        def num(key):
            try:
                return parse_num(row.get(key))
            except ValueError:
                chk.add("FAIL", "NUMBER", "%s: '%s' is not a number (%s)" % (where, row.get(key), key))
                return None

        haircut = num("overlap_haircut")
        haircut = 0.0 if haircut is None else haircut
        if not (0 <= haircut < 1):
            chk.add("FAIL", "HAIRCUT", "%s: overlap_haircut %.3f must be in [0, 1)" % (where, haircut))
            haircut = 0.0
        has_value = False
        ranges = {}
        for m in MEASURES:
            pool, addr = num(m + "_pool"), num(m + "_addressable")
            rl, rh = num(m + "_rate_low"), num(m + "_rate_high")
            le, he = num(m + "_low_entered"), num(m + "_high_entered")
            if le is None and he is None:
                le, he = num(m + "_low"), num(m + "_high")
            cl = ch = None
            if pool is not None and rl is not None and rh is not None:
                a = 1.0 if addr is None else addr
                if not (0 <= a <= 1):
                    chk.add("FAIL", "RATE", "%s: %s_addressable %.3f must be between 0 and 1" % (where, m, a))
                for nm, r in (("rate_low", rl), ("rate_high", rh)):
                    if abs(r) > 1:
                        chk.add("FAIL", "RATE", "%s: %s_%s %.3f must be a decimal between -1 and 1" % (where, m, nm, r))
                    elif abs(r) > cfg["thresholds"]["max_rate_warn"]:
                        chk.add("WARN", "RATE", "%s: %s_%s %.0f%% is unusually high; confirm against research" % (where, m, nm, r * 100))
                cl, ch = pool * a * rl, pool * a * rh
            elif any(x is not None for x in (pool, rl, rh)):
                chk.add("WARN", "FORMULA", "%s: %s pool/rate inputs incomplete; entered low/high used" % (where, m))
                if not re.search(r"\d.*[x\u00d7*].*\d", sval(row.get("sources", ""))):
                    chk.add("WARN", "FORMULA", "%s: %s low/high are entered values but 'sources' has no written formula (pool x rate); write it out and link the pool to the baseline" % (where, m))
            if le is not None or he is not None:
                if le is None or he is None:
                    chk.add("FAIL", "RANGE", "%s: %s needs both low and high" % (where, m))
                    le = he = le if le is not None else he
                if cl is not None:
                    tol = max(tol_abs, tol_rel * max(abs(cl), abs(ch)))
                    if abs(le - cl) > tol or abs(he - ch) > tol:
                        chk.add("FAIL", "FORMULA", "%s: entered %s low/high %.2f/%.2f differ from pool x addressable x rate %.2f/%.2f"
                                % (where, m, le, he, cl, ch))
                low, high = le, he
            else:
                low, high = cl, ch
            if low is not None and high is not None and low > high:
                chk.add("FAIL", "RANGE", "%s: %s low %.2f is greater than high %.2f" % (where, m, low, high))
            if low is None:
                low = high = 0.0
            if low != 0 or high != 0:
                has_value = True
            ranges[m] = (low, high)

        ev = sval(row.get("evidence")).lower()
        w = weights.get(ev)
        if w is None:
            if has_value:
                chk.add("FAIL", "EVIDENCE", "%s: evidence '%s' not in %s" % (where, ev, sorted(weights)))
            w = 0.0
        wave = sval(row.get("wave"))
        if wave not in ramps:
            if wave:
                chk.add("WARN", "RAMP", "%s: no ramp configured for wave '%s'; default ramp used" % (where, wave))
            ramp = ramps["default"]
        else:
            ramp = ramps[wave]
        for m in MEASURES:
            low, high = ranges[m]
            mid = (low + high) / 2.0
            f = w * (1 - haircut)
            c[m + "_low"] = low
            c[m + "_high"] = high
            c[m + "_mid"] = mid
            c[m + "_low_w"] = low * f
            c[m + "_weighted"] = mid * f
            c[m + "_high_w"] = high * f
        c["weight"] = w
        c["overlap_haircut"] = haircut
        c["one_time_cost"] = num("one_time_cost") or 0.0
        c["annual_run_cost"] = num("annual_run_cost") or 0.0
        c["_ramp"] = ramp
        c["_has_value"] = has_value
        c["_pool_ebitda"] = num("ebitda_pool")
        for t in range(H):
            c["ebitda_y%d" % (t + 1)] = c["ebitda_weighted"] * ramp[t]
        comp.append(c)
    return comp


# ----------------------------------------------------------------------------- views
def ordered_groups(dim, comp, cfg):
    vals = []
    for c in comp:
        v = c.get(dim, "") or "(unassigned)"
        if v not in vals:
            vals.append(v)
    pref = [str(x) for x in cfg["order"].get(dim, [])]
    out = [p for p in pref if p in vals] + [v for v in vals if v not in pref]
    return out


def label(cfg, dim, v):
    return cfg["labels"].get(dim, {}).get(v, v)


def build_view(dim, comp, cfg, chk, totals):
    groups = ordered_groups(dim, comp, cfg)
    data = []
    for g in groups:
        members = [c for c in comp if (c.get(dim, "") or "(unassigned)") == g]
        d = {"group": g, "label": label(cfg, dim, g), "count": len(members),
             "ids": [c["id"] for c in members]}
        for m in MEASURES:
            d[m] = sum(c[m + "_weighted"] for c in members)
        data.append(d)
    # exact tie-out
    if sum(d["count"] for d in data) != totals["count"]:
        chk.add("FAIL", "TIE", "View '%s': counts %d do not equal %d initiatives" % (dim, sum(d["count"] for d in data), totals["count"]))
    for m in MEASURES:
        s = sum(d[m] for d in data)
        if abs(s - totals[m]) > 1e-6:
            chk.add("FAIL", "TIE", "View '%s': %s sums to %.4f, register total %.4f" % (dim, m, s, totals[m]))
    # rounding that sums
    p = cfg["precision"]["table"]
    disp = {}
    for m in MEASURES:
        parts, tot = lr_round([d[m] for d in data], p)
        disp[m] = (parts, tot)
        if abs(sum(parts) - tot) > 1e-9:
            chk.add("FAIL", "ROUND", "View '%s': rounded %s parts do not sum to rounded total" % (dim, m))
    return data, disp


def view_md(dim, data, disp, cfg, units):
    p = cfg["precision"]["table"]
    lines = ["### By %s" % dim.replace("_", " "), "",
             "| %s | # | EBITDA (%s/yr) | Cash (%s, one-time) | Capex avoided (%s) | Initiatives |" % (dim.replace("_", " ").capitalize(), units, units, units),
             "|---|---:|---:|---:|---:|---|"]
    for i, d in enumerate(data):
        lines.append("| %s | %d | %s | %s | %s | %s |" % (
            d["label"], d["count"], fmt(disp["ebitda"][0][i], p), fmt(disp["cash"][0][i], p),
            fmt(disp["capex"][0][i], p), ", ".join(d["ids"])))
    lines.append("| **Total** | **%d** | **%s** | **%s** | **%s** | |" % (
        sum(d["count"] for d in data), fmt(disp["ebitda"][1], p), fmt(disp["cash"][1], p), fmt(disp["capex"][1], p)))
    lines.append("")
    return lines


def build_crosstab(rdim, cdim, comp, cfg, chk, totals, required_complete):
    rows_ = ordered_groups(rdim, comp, cfg)
    cols_ = ordered_groups(cdim, comp, cfg)
    cells = {}
    for r in rows_:
        for c in cols_:
            mem = [x for x in comp if (x.get(rdim, "") or "(unassigned)") == r and (x.get(cdim, "") or "(unassigned)") == c]
            cells[(r, c)] = {"count": len(mem), "ids": [x["id"] for x in mem]}
            for m in MEASURES:
                cells[(r, c)][m] = sum(x[m + "_weighted"] for x in mem)
    for m in MEASURES:
        s = sum(v[m] for v in cells.values())
        if abs(s - totals[m]) > 1e-6:
            chk.add("FAIL", "TIE", "Cross-tab %s x %s: %s total %.4f differs from register %.4f" % (rdim, cdim, m, s, totals[m]))
    empty = [(r, c) for (r, c), v in cells.items() if v["count"] == 0 and "(unassigned)" not in (r, c)]
    if required_complete and empty:
        chk.add("WARN", "GRID", "Grid %s x %s has %d empty cell(s): %s. Fill only by legitimate re-mapping; flag stretch moves."
                % (rdim, cdim, len(empty), "; ".join("%s / %s" % (label(cfg, rdim, r), label(cfg, cdim, c)) for r, c in empty)))
    return rows_, cols_, cells


def crosstab_md(rdim, cdim, rows_, cols_, cells, cfg, units, view_out, chk):
    p = cfg["precision"]["table"]
    matrix = [[cells[(r, c)]["ebitda"] for c in cols_] for r in rows_]
    rt = view_out[rdim]["display"]["ebitda"]["parts"] if rdim in view_out else None
    ct = view_out[cdim]["display"]["ebitda"]["parts"] if cdim in view_out else None
    grid = controlled_round(matrix, rt, ct, p) if (rt is not None and ct is not None) else None
    if grid is None:
        keys = [(i, j) for i in range(len(rows_)) for j in range(len(cols_))]
        flat, _ = lr_round([matrix[i][j] for i, j in keys], p)
        grid = [[0.0] * len(cols_) for _ in rows_]
        for (i, j), v in zip(keys, flat):
            grid[i][j] = v
        note = "Cells are rounded so that rows, columns and the grand total add up as displayed; a total here can differ by one rounding step from the single-dimension view."
        chk.add("INFO", "ROUND", "Cross-tab %s x %s: no cell rounding matches both single-dimension views exactly; flat rounding used" % (rdim, cdim))
    else:
        note = "Cells are rounded so that every row and column total equals the single-dimension views exactly."
    grand = sum(sum(r) for r in grid)
    lines = ["### %s x %s (initiative count | weighted EBITDA %s/yr)" % (rdim.replace("_", " ").capitalize(), cdim.replace("_", " "), units), "",
             "| %s | %s | Total |" % (rdim.replace("_", " ").capitalize(), " | ".join(label(cfg, cdim, c) for c in cols_)),
             "|---|" + "---:|" * (len(cols_) + 1)]
    for i, r in enumerate(rows_):
        rc = sum(cells[(r, c)]["count"] for c in cols_)
        cell_txt = ["-" if cells[(r, c)]["count"] == 0 else "%d \\| %s" % (cells[(r, c)]["count"], fmt(grid[i][j], p)) for j, c in enumerate(cols_)]
        lines.append("| %s | %s | %d \\| %s |" % (label(cfg, rdim, r), " | ".join(cell_txt), rc, fmt(sum(grid[i]), p)))
    tot_txt = ["%d \\| %s" % (sum(cells[(r, c)]["count"] for r in rows_), fmt(sum(grid[i][j] for i in range(len(rows_))), p)) for j, c in enumerate(cols_)]
    lines.append("| **Total** | %s | **%d \\| %s** |" % (" | ".join(tot_txt), sum(v["count"] for v in cells.values()), fmt(grand, p)))
    lines += ["", note, ""]
    return lines


# ----------------------------------------------------------------------------- economics
def economics(base, cfg):
    H = int(cfg["horizon_years"])
    r = float(cfg["discount_rate"])
    eb = [0.0] * H
    run = [0.0] * H
    one = [0.0] * H
    cash = [0.0] * H
    capex = [0.0] * H
    for c in base:
        ramp = c["_ramp"]
        first = next((t for t in range(H) if ramp[t] > 0), 0)
        spend_year = max(0, first - 1)
        one[spend_year] += c["one_time_cost"]
        for t in range(H):
            eb[t] += c["ebitda_weighted"] * ramp[t]
            run[t] += c["annual_run_cost"] * ramp[t]
            prev = ramp[t - 1] if t > 0 else 0.0
            cash[t] += c["cash_weighted"] * (ramp[t] - prev)
            capex[t] += c["capex_weighted"] * (ramp[t] - prev)
    net = [eb[t] - run[t] - one[t] for t in range(H)]
    cum, s = [], 0.0
    for x in net:
        s += x
        cum.append(s)
    cum_cash, s2 = [], 0.0
    for t in range(H):
        s2 += net[t] + cash[t]
        cum_cash.append(s2)
    breakeven = next((t + 1 for t in range(H) if cum[t] >= 0), None)
    npv = sum(net[t] / (1 + r) ** (t + 1) for t in range(H))
    one_total = sum(c["one_time_cost"] for c in base)
    run_total = sum(c["annual_run_cost"] for c in base)
    eb_rr = sum(c["ebitda_weighted"] for c in base)
    denom = eb_rr - run_total
    payback_m = (one_total / denom * 12) if denom > 0 and one_total > 0 else None
    roi = ((sum(eb) - sum(run) - one_total) / one_total) if one_total > 0 else None
    return {
        "years": list(range(1, H + 1)),
        "ebitda_in_year": eb, "run_cost_in_year": run, "one_time_spend_in_year": one,
        "net_ebitda_basis": net, "cumulative_ebitda_basis": cum,
        "cash_release_in_year": cash, "capex_avoided_in_year": capex,
        "cumulative_including_one_time_cash": cum_cash,
        "breakeven_year_ebitda_basis": breakeven,
        "npv_ebitda_basis": npv, "roi_horizon_ebitda_basis": roi,
        "one_time_cost": one_total, "annual_run_cost": run_total,
        "simple_payback_months": payback_m,
        "assumptions": "Run cost scales with ramp; one-time cost is spent in the year before a wave's first value year (or year 1); cash and capex realised as ramp increases; discount at year end."
    }


# ----------------------------------------------------------------------------- document scan
RANGE_RE = re.compile(
    r"\$\s?(\d[\d,]*(?:\.\d+)?)\s*(m|mn|million|b|bn|billion|k|thousand)?\s*(?:-|–|—|to)\s*\$?\s?(\d[\d,]*(?:\.\d+)?)\s*(m|mn|million|b|bn|billion|k|thousand)\b",
    re.I)
SINGLE_RE = re.compile(r"\$\s?(\d[\d,]*(?:\.\d+)?)\s*(m|mn|million|b|bn|billion|k|thousand)?\b", re.I)
SCALE = {"m": 1.0, "mn": 1.0, "million": 1.0, "b": 1000.0, "bn": 1000.0, "billion": 1000.0, "k": 0.001, "thousand": 0.001}


def scan_document(text, allowed, mix_targets):
    found, skipped = [], 0
    masked = list(text)

    def ctx(a, b):
        return re.sub(r"\s+", " ", text[max(0, a - 50): min(len(text), b + 50)]).strip()

    for mobj in RANGE_RE.finditer(text):
        unit = (mobj.group(4) or "").lower()
        sc = SCALE.get(unit, 1.0)
        for g in (1, 3):
            tok = mobj.group(g)
            found.append((float(tok.replace(",", "")) * sc, 0.5 * 10 ** (-decimals_of(tok)) * sc, mobj.group(0), ctx(mobj.start(), mobj.end())))
        for i in range(mobj.start(), mobj.end()):
            masked[i] = " "
    mtext = "".join(masked)
    for mobj in SINGLE_RE.finditer(mtext):
        unit = (mobj.group(2) or "").lower()
        if not unit:
            skipped += 1
            continue
        sc = SCALE[unit]
        tok = mobj.group(1)
        found.append((float(tok.replace(",", "")) * sc, 0.5 * 10 ** (-decimals_of(tok)) * sc, mobj.group(0).strip(), ctx(mobj.start(), mobj.end())))
    untraced, mixed = [], []
    for val, tol, raw, context in found:
        t = tol + 1e-9
        if any(abs(val - a) <= t for a in allowed):
            continue
        hit = [name for name, v in mix_targets.items() if abs(val - v) <= t]
        if hit:
            mixed.append((raw, hit, context))
        else:
            untraced.append((raw, context))
    return found, untraced, mixed, skipped


# ----------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--register", required=True)
    ap.add_argument("--config")
    ap.add_argument("--out", default="tieout")
    ap.add_argument("--headlines")
    ap.add_argument("--doc-text")
    ap.add_argument("--known-numbers", help="CSV with a 'value' column (in register units) and optional 'label'")
    a = ap.parse_args()

    cfg = DEFAULT_CONFIG
    if a.config:
        with open(a.config, encoding="utf-8") as f:
            cfg = deep_merge(DEFAULT_CONFIG, json.load(f))
    units = cfg["units"]
    th = cfg["thresholds"]
    chk = Checks()
    os.makedirs(a.out, exist_ok=True)

    header, rows = read_register(a.register)
    if not rows:
        sys.exit("Register has no rows.")
    comp = compute(header, rows, cfg, chk)
    base = [c for c in comp if c["base_case"] == "Y"]
    appendix = [c for c in comp if c["base_case"] == "N"]

    # assignments and allowed values
    present = set(header)
    for dim in cfg["views"]:
        if dim not in present:
            chk.add("INFO", "VIEW", "Column '%s' not in register; view skipped" % dim)
            continue
        allowed = [str(x).lower() for x in cfg["allowed"].get(dim, [])]
        for c in comp:
            v = c.get(dim, "")
            if not v:
                lvl = "FAIL" if dim in cfg["required_views"] else "WARN"
                chk.add(lvl, "ASSIGN", "%s: no primary '%s'" % (c["id"], dim))
            elif allowed and v.lower() not in allowed and dim != "evidence":
                chk.add("FAIL", "ALLOWED", "%s: %s '%s' not in allowed list %s" % (c["id"], dim, v, cfg["allowed"][dim]))
    for dim in cfg["required_views"]:
        if dim not in present:
            chk.add("FAIL", "VIEW", "Required view column '%s' missing from register" % dim)

    totals = {"count": len(base)}
    for m in MEASURES:
        totals[m] = sum(c[m + "_weighted"] for c in base)

    # views
    md = ["# Value register views", "",
          "Base case: %d initiatives. Values are weighted (midpoint x evidence weight x (1 - overlap haircut)), in %s. "
          "EBITDA, cash and capex are separate measures and are never added. Displayed parts are rounded to %s and sum to the displayed totals."
          % (len(base), units, cfg["precision"]["table"]), ""]
    view_out = {}
    for dim in cfg["views"]:
        if dim not in present:
            continue
        data, disp = build_view(dim, base, cfg, chk, totals)
        view_out[dim] = {"groups": data, "display": {m: {"parts": disp[m][0], "total": disp[m][1]} for m in MEASURES}}
        md += view_md(dim, data, disp, cfg, units)
    for pair in cfg["crosstabs"]:
        rdim, cdim = pair
        if rdim not in present or cdim not in present:
            continue
        need = [rdim, cdim] in [list(x) for x in cfg["complete_grids"]]
        rows_, cols_, cells = build_crosstab(rdim, cdim, base, cfg, chk, totals, need)
        md += crosstab_md(rdim, cdim, rows_, cols_, cells, cfg, units, view_out, chk)
    if appendix:
        md += ["### Outside the base case (appendix)", "",
               "| ID | Name | EBITDA low-high | EBITDA weighted | Cash weighted | Capex weighted |", "|---|---|---:|---:|---:|---:|"]
        p = cfg["precision"]["table"]
        for c in appendix:
            md.append("| %s | %s | %s-%s | %s | %s | %s |" % (c["id"], c.get("name", ""), fmt(c["ebitda_low"], p), fmt(c["ebitda_high"], p),
                                                         fmt(c["ebitda_weighted"], p), fmt(c["cash_weighted"], p), fmt(c["capex_weighted"], p)))
        md.append("")

    # economics and sanity
    eco = economics(base, cfg)
    bl = {k: float(v) for k, v in cfg["baseline"].items() if isinstance(v, (int, float))}
    sanity = {}
    if bl.get("ebitda"):
        share = totals["ebitda"] / bl["ebitda"]
        sanity["ebitda_share_of_baseline"] = share
        lvl = "FAIL" if share > th["ebitda_share_fail"] else ("WARN" if share > th["ebitda_share_warn"] else "INFO")
        chk.add(lvl, "SANITY", "Weighted EBITDA is %.1f%% of baseline EBITDA (typical 3-12%%; warn > %.0f%%, fail > %.0f%%)"
                % (share * 100, th["ebitda_share_warn"] * 100, th["ebitda_share_fail"] * 100))
    if bl.get("revenue"):
        mp = totals["ebitda"] / bl["revenue"] * 100
        sanity["margin_points"] = mp
        chk.add("WARN" if mp > th["margin_points_warn"] else "INFO", "SANITY", "Margin uplift %.2f points of revenue" % mp)
    wc = bl.get("receivables", 0) + bl.get("inventory", 0)
    if wc:
        cs = totals["cash"] / wc
        sanity["cash_share_of_receivables_plus_inventory"] = cs
        chk.add("WARN" if cs > th["cash_share_of_wc_warn"] else "INFO", "SANITY", "Cash release is %.1f%% of receivables plus inventory" % (cs * 100))
    if bl.get("planned_capex_horizon"):
        xs = totals["capex"] / bl["planned_capex_horizon"]
        sanity["capex_share_of_plan"] = xs
        chk.add("WARN" if xs > th["capex_share_warn"] else "INFO", "SANITY", "Capex avoided is %.1f%% of planned capex over the horizon" % (xs * 100))
    if totals["ebitda"] > 0:
        top = sorted((c["ebitda_weighted"] for c in base), reverse=True)[:5]
        t5 = sum(top) / totals["ebitda"]
        sanity["top5_share"] = t5
        chk.add("WARN" if t5 > th["top5_share_warn"] else "INFO", "SANITY", "Top 5 initiatives carry %.0f%% of weighted EBITDA" % (t5 * 100))
        hyp = sum(c["ebitda_weighted"] for c in base if c.get("evidence", "").lower() in cfg["hypothesis_values"]) / totals["ebitda"]
        sanity["hypothesis_share"] = hyp
        chk.add("WARN" if hyp > th["hypothesis_share_warn"] else "INFO", "SANITY", "Hypothesis evidence carries %.0f%% of weighted EBITDA" % (hyp * 100))
        if "novelty" in present:
            ts = sum(c["ebitda_weighted"] for c in base if c.get("novelty", "").lower() in cfg["table_stakes_values"]) / totals["ebitda"]
            sanity["table_stakes_share"] = ts
            chk.add("WARN" if ts > th["table_stakes_share_warn"] else "INFO", "SANITY", "Table-stakes initiatives carry %.0f%% of weighted EBITDA" % (ts * 100))
        ir = eco["one_time_cost"] / totals["ebitda"]
        sanity["investment_ratio"] = ir
        if eco["one_time_cost"] == 0:
            chk.add("WARN", "COST", "No one-time investment entered; payback cannot be computed")
        elif ir < th["investment_ratio_low"] or ir > th["investment_ratio_high"]:
            chk.add("WARN", "SANITY", "One-time investment is %.2fx run-rate weighted EBITDA (typical %.1f-%.1fx); justify"
                    % (ir, th["investment_ratio_low"], th["investment_ratio_high"]))
    if "novelty" in present:
        sig = [c["id"] for c in comp if c.get("novelty", "").lower() in cfg["signature_values"]]
        if len(sig) < th["min_signature_moves"]:
            chk.add("WARN", "NOVELTY", "Only %d leading/frontier initiative(s); the story needs at least %d verified signature moves"
                    % (len(sig), th["min_signature_moves"]))
    for lev, gap in cfg["addressable_gaps"].items():
        lv = sum(c["ebitda_weighted"] for c in base if c.get("lever", "") == lev)
        if lv > float(gap):
            chk.add("WARN", "SANITY", "Lever '%s' weighted EBITDA %.1f exceeds its AI-addressable gap %.1f" % (lev, lv, float(gap)))
    # overlap groups
    groups = OrderedDict()
    for c in base:
        g = c.get("overlap_group", "")
        if g:
            groups.setdefault(g, []).append(c)
    for g, mem in groups.items():
        if len(mem) < 2:
            chk.add("WARN", "OVERLAP", "Overlap group '%s' has only one member (%s)" % (g, mem[0]["id"]))
        if any(c["overlap_haircut"] == 0 for c in mem) and len(mem) > 1:
            chk.add("WARN", "OVERLAP", "Overlap group '%s': member(s) with no haircut: %s" % (g, ", ".join(c["id"] for c in mem if c["overlap_haircut"] == 0)))
        pools = [c["_pool_ebitda"] for c in mem if c["_pool_ebitda"]]
        if pools:
            share = sum(c["ebitda_weighted"] for c in mem) / max(pools)
            if share > th["overlap_pool_cap"]:
                chk.add("WARN", "OVERLAP", "Overlap group '%s' captures %.0f%% of its pool (cap %.0f%%)" % (g, share * 100, th["overlap_pool_cap"] * 100))
    for c in comp:
        if not c["_has_value"] and c.get("lever", "").lower() not in [x.lower() for x in cfg["foundation_levers"]]:
            chk.add("WARN", "VALUE", "%s has no value in any measure and is not a foundation item" % c["id"])
        if truthy(c.get("stretch")):
            chk.add("WARN", "STRETCH", "%s primary '%s' is a stretch mapping (disclose): %s" % (c["id"], c.get("pillar", ""), c.get("stretch_note", "") or "no note"))
        pm = [x.strip().lower() for x in re.split(r"[;|,]", c.get("pillar_mapping", "")) if x.strip()]
        if pm and c.get("pillar", "") and c.get("pillar", "").lower() not in pm and not truthy(c.get("stretch")):
            chk.add("WARN", "MAPPING", "%s primary pillar '%s' is not in its documented mapping (%s) and is not flagged stretch"
                    % (c["id"], c.get("pillar", ""), c.get("pillar_mapping", "")))

    # plan link: value inside management's announced plan is a share of it, never an addition
    plan_col = "plan_link" if "plan_link" in present else None
    if plan_col is None and "cmd_link" in present:
        vals = set(sval(c.get("cmd_link")).lower() for c in base)
        if any(("plan" in v) or ("cmd" in v) for v in vals):
            plan_col = "cmd_link"
    plan_split = OrderedDict()
    if plan_col:
        inside_vals = [x.lower() for x in cfg["plan_inside_values"]]
        for c in base:
            k = (c.get(plan_col, "") or "unassigned").lower()
            plan_split.setdefault(k, {m: 0.0 for m in MEASURES})
            for m in MEASURES:
                plan_split[k][m] += c[m + "_weighted"]
            if not c.get(plan_col, ""):
                chk.add("WARN", "PLAN", "%s: no %s; tag inside / extends / outside management's announced plan" % (c["id"], plan_col))
        inside = sum(v["ebitda"] for k, v in plan_split.items() if k in inside_vals)
        if totals["ebitda"]:
            chk.add("INFO", "PLAN", "%.0f%% of weighted EBITDA (%.1f) sits inside management's announced plan; present it as a share of the plan target, never an addition, and lead with the incremental %.1f"
                    % (inside / totals["ebitda"] * 100, inside, totals["ebitda"] - inside))
    else:
        chk.add("INFO", "PLAN", "No plan_link column: if management has announced targets or programs, tag each initiative inside / extends / outside them (references/02-gaps-and-levers.md, section 2.4)")
    # builds on: an existing capability is scaled, not re-proposed
    if "builds_on" in present:
        for c in base:
            try:
                mat = float(sval(c.get("today_maturity")) or 0)
            except ValueError:
                mat = 0
            if mat >= th["builds_on_maturity"] and not sval(c.get("builds_on")):
                chk.add("WARN", "BUILDS_ON", "%s: today maturity %g but no builds_on capability named; size only the scale-up gap over what exists" % (c["id"], mat))
    # evidence transferability: a benchmark from a different product or decision cannot be 'conservative' or 'priced'
    at_below = [x.lower() for x in cfg["at_or_below_evidence_values"]]
    if "evidence_fit" in present:
        for c in base:
            fit = sval(c.get("evidence_fit")).lower()
            bc = sval(c.get("benchmark_check")).lower()
            if fit == "different" and bc in at_below:
                chk.add("FAIL", "TRANSFER", "%s: benchmark measures a different product or decision but is classed '%s'; classify it 'directional'" % (c["id"], bc))
            if fit == "different" and sval(c.get("evidence")).lower() == "priced":
                chk.add("FAIL", "TRANSFER", "%s: 'priced' evidence needs a same-decision benchmark; use partial or hypothesis" % c["id"])
            if not fit and c["_has_value"]:
                chk.add("WARN", "TRANSFER", "%s: no evidence_fit (same / adjacent / different)" % c["id"])
    evidence_share = None
    if "benchmark_check" in present and totals["ebitda"]:
        ok = sum(c["ebitda_weighted"] for c in base if sval(c.get("benchmark_check")).lower() in at_below)
        okc = sum(c["cash_weighted"] for c in base if sval(c.get("benchmark_check")).lower() in at_below)
        evidence_share = ok / totals["ebitda"]
        chk.add("INFO", "EVIDENCE", "%.0f%% of weighted EBITDA (%.1f) and %.1f of cash sit at or below published evidence; quote this share, not a larger one"
                % (evidence_share * 100, ok, okc))
    # stale pools: a pool close to, but not equal to, a known baseline figure is usually a stale or mis-based input
    known = []
    for kn in cfg["known_numbers"]:
        if isinstance(kn, dict) and isinstance(kn.get("value"), (int, float)):
            known.append((float(kn["value"]), str(kn.get("label", ""))))
    if a.known_numbers:
        with open(a.known_numbers, newline="", encoding="utf-8-sig") as f:
            for r in csv.DictReader(f):
                try:
                    v = parse_num(r.get("value"))
                except ValueError:
                    v = None
                if v:
                    known.append((v, r.get("label", "")))
    for c in comp:
        for m in MEASURES:
            try:
                pool = parse_num(c.get(m + "_pool"))
            except ValueError:
                pool = None
            if not pool:
                continue
            exact = any(abs(pool - kv) / abs(kv) <= 0.002 for kv, _ in known)
            near = [(kv, lb) for kv, lb in known if 0.002 < abs(pool - kv) / abs(kv) <= th["stale_pool_rel"]]
            if near and not exact:
                kv, lb = near[0]
                chk.add("WARN", "STALE_POOL", "%s: %s_pool %.1f is within %.0f%% of known figure %.1f (%s) but not equal; confirm the basis or link it"
                        % (c["id"], m, pool, th["stale_pool_rel"] * 100, kv, lb or "baseline"))

    # summary
    hp = cfg["precision"]["headline"]
    summary = {
        "units": units,
        "initiatives_base": len(base), "initiatives_appendix": len(appendix), "initiatives_total": len(comp),
        "weights": cfg["evidence_weights"],
        "base_case": {m: {"low_w": sum(c[m + "_low_w"] for c in base), "weighted": totals[m],
                          "high_w": sum(c[m + "_high_w"] for c in base),
                          "gross_mid_unweighted": sum(c[m + "_mid"] for c in base),
                          "range_low_unweighted": sum(c[m + "_low"] for c in base),
                          "range_high_unweighted": sum(c[m + "_high"] for c in base)} for m in MEASURES},
        "appendix": {m: {"weighted": sum(c[m + "_weighted"] for c in appendix),
                         "range_low_unweighted": sum(c[m + "_low"] for c in appendix),
                         "range_high_unweighted": sum(c[m + "_high"] for c in appendix)} for m in MEASURES},
        "headline_rounded": {"ebitda": round_half_up(totals["ebitda"], hp), "cash": round_half_up(totals["cash"], hp),
                             "capex": round_half_up(totals["capex"], hp), "initiatives": len(base)},
        "table_total_rounded": {m: round_half_up(totals[m], cfg["precision"]["table"]) for m in MEASURES},
        "economics": eco,
        "sanity": sanity,
        "plan_link": plan_split,
        "at_or_below_evidence_share_ebitda": evidence_share,
        "note": "EBITDA (annual run-rate), cash (one-time) and capex avoided (over the horizon) are separate measures; never add them."
    }
    if bl.get("revenue"):
        summary["headline_rounded"]["margin_points"] = round(totals["ebitda"] / bl["revenue"] * 100, 2)
    summary["headline_rounded"]["one_time_cost"] = round_half_up(eco["one_time_cost"], hp)
    tp = cfg["precision"]["table"]
    if abs(hp - tp) > 1e-12:
        for m in MEASURES:
            shown = round_half_up(totals[m], tp)
            if abs(round_half_up(shown, hp) - round_half_up(totals[m], hp)) > 1e-9:
                chk.add("WARN", "ROUND", "Double rounding on %s: tables show %s but the headline rounds to %s; use one precision for this figure"
                        % (m, fmt(shown, tp), fmt(round_half_up(totals[m], hp), hp)))
    if eco["simple_payback_months"] is not None:
        summary["headline_rounded"]["payback_months"] = round(eco["simple_payback_months"])

    # headline check
    if a.headlines:
        with open(a.headlines, encoding="utf-8") as f:
            heads = json.load(f)
        actual = {
            "ebitda": totals["ebitda"], "cash": totals["cash"], "capex": totals["capex"],
            "initiatives": len(base), "initiatives_total": len(comp),
            "one_time_cost": eco["one_time_cost"], "annual_run_cost": eco["annual_run_cost"],
            "payback_months": eco["simple_payback_months"], "npv": eco["npv_ebitda_basis"],
            "appendix_ebitda": summary["appendix"]["ebitda"]["weighted"],
            "appendix_capex": summary["appendix"]["capex"]["weighted"],
            "gross_ebitda": summary["base_case"]["ebitda"]["gross_mid_unweighted"],
        }
        if bl.get("revenue"):
            actual["margin_points"] = totals["ebitda"] / bl["revenue"] * 100
        for k, v in heads.items():
            if k not in actual:
                chk.add("WARN", "HEADLINE", "Headline key '%s' is not a known register figure" % k)
                continue
            if actual[k] is None:
                chk.add("FAIL", "HEADLINE", "Headline '%s' = %s but the register cannot compute it" % (k, v))
                continue
            tok = str(v)
            tol = 0.5 * 10 ** (-decimals_of(tok)) + 1e-9
            if k in ("initiatives", "initiatives_total"):
                ok = int(v) == int(actual[k])
            else:
                ok = abs(float(v) - actual[k]) <= tol
            chk.add("INFO" if ok else "FAIL", "HEADLINE", "Headline %s: stated %s, register %.3f -> %s" % (k, v, actual[k], "matches" if ok else "DOES NOT MATCH at the stated precision"))

    # document scan
    scan_note = []
    if a.doc_text:
        with open(a.doc_text, encoding="utf-8", errors="ignore") as f:
            text = f.read()
        allowed = set()

        def add(x):
            if isinstance(x, (int, float)) and not (isinstance(x, float) and math.isnan(x)):
                allowed.add(float(x))
        for c in comp:
            for m in MEASURES:
                for suf in ("_low", "_high", "_mid", "_low_w", "_weighted", "_high_w"):
                    add(c[m + suf])
            add(c["one_time_cost"]); add(c["annual_run_cost"])
            if c["_pool_ebitda"]:
                add(c["_pool_ebitda"])
            for m in MEASURES:
                try:
                    add(parse_num(c.get(m + "_pool")))
                except ValueError:
                    pass
        for blk in (summary["base_case"], summary["appendix"]):
            for m in MEASURES:
                for v in blk[m].values():
                    add(v)
        for dim, vo in view_out.items():
            for g in vo["groups"]:
                for m in MEASURES:
                    add(g[m])
            for m in MEASURES:
                for x in vo["display"][m]["parts"]:
                    add(x)
                add(vo["display"][m]["total"])
        for k in ("ebitda_in_year", "run_cost_in_year", "one_time_spend_in_year", "cash_release_in_year", "capex_avoided_in_year",
                  "cumulative_ebitda_basis", "cumulative_including_one_time_cash", "net_ebitda_basis"):
            for x in eco[k]:
                add(x)
        for k in ("one_time_cost", "annual_run_cost", "npv_ebitda_basis"):
            add(eco[k])
        for v in cfg["baseline"].values():
            add(v)
        for kn in cfg["known_numbers"]:
            add(kn.get("value") if isinstance(kn, dict) else kn)
        if a.known_numbers:
            with open(a.known_numbers, newline="", encoding="utf-8-sig") as f:
                for r in csv.DictReader(f):
                    try:
                        add(parse_num(r.get("value")))
                    except ValueError:
                        pass
        e, ca, cx = totals["ebitda"], totals["cash"], totals["capex"]
        mix_targets = {"EBITDA + cash": e + ca, "EBITDA + capex": e + cx, "EBITDA + cash + capex": e + ca + cx, "cash + capex": ca + cx}
        found, untraced, mixed, skipped = scan_document(text, allowed, mix_targets)
        key_totals = {"weighted EBITDA total": e, "cash total": ca, "capex total": cx}
        for m in MEASURES:
            key_totals["appendix %s" % m] = summary["appendix"][m]["weighted"]
        key_totals["one-time investment"] = eco["one_time_cost"]
        for name, tv in key_totals.items():
            if abs(tv) < 1e-9:
                continue
            tpp = cfg["precision"]["table"] / 2.0
            shown = sorted({round(val, 6) for val, tol, raw, ctx in found if abs(val - tv) <= max(tol, tpp) + 1e-9})
            if len(shown) > 1:
                chk.add("WARN", "PRECISION", "The %s (%.2f) appears in the document as %s; show it at one precision everywhere"
                        % (name, tv, " and ".join(fmt(x, 0.01) for x in shown)))
        for raw, hit, ctx in mixed:
            chk.add("WARN", "MIXING", "Document figure %s equals %s - measures may have been added: \"...%s...\"" % (raw, " or ".join(hit), ctx))
        for raw, ctx in untraced:
            chk.add("WARN", "UNTRACED", "Document figure %s not found in the register, baseline or known numbers: \"...%s...\"" % (raw, ctx))
        scan_note = ["Document scan: %d money figures read, %d untraced, %d possible mixing, %d skipped (no unit)."
                     % (len(found), len(untraced), len(mixed), skipped)]
        summary["document_scan"] = {"figures": len(found), "untraced": len(untraced), "mixing": len(mixed), "skipped_no_unit": skipped}

    # write outputs
    comp_cols = [k for k in comp[0].keys() if not k.startswith("_")]
    with open(os.path.join(a.out, "register_computed.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(comp_cols)
        for c in comp:
            w.writerow([("%.6g" % c[k]) if isinstance(c[k], float) else c[k] for k in comp_cols])
    p = cfg["precision"]["table"]
    md_top = ["## Totals (base case, weighted, %s)" % units, "",
              "| Measure | Low | Base (headline) | High | Gross potential (unweighted midpoint) |", "|---|---:|---:|---:|---:|"]
    for m in MEASURES:
        b = summary["base_case"][m]
        md_top.append("| %s | %s | %s | %s | %s |" % (MEASURE_LABEL[m], fmt(round_half_up(b["low_w"], p), p), fmt(round_half_up(b["weighted"], p), p),
                                                      fmt(round_half_up(b["high_w"], p), p), fmt(round_half_up(b["gross_mid_unweighted"], p), p)))
    md_top += ["", "Headlines (rounded to %s): EBITDA %s/yr; cash %s one-time; capex avoided %s; %d initiatives."
               % (hp, fmt(summary["headline_rounded"]["ebitda"], hp), fmt(summary["headline_rounded"]["cash"], hp),
                  fmt(summary["headline_rounded"]["capex"], hp), len(base)), ""]
    yrs = eco["years"]
    md_top += ["## Economics (EBITDA basis)", "", "| Year | " + " | ".join(str(y) for y in yrs) + " |", "|---|" + "---:|" * len(yrs)]
    for key, lab in (("ebitda_in_year", "EBITDA in year"), ("run_cost_in_year", "Run cost"), ("one_time_spend_in_year", "One-time spend"),
                     ("net_ebitda_basis", "Net"), ("cumulative_ebitda_basis", "Cumulative"),
                     ("cash_release_in_year", "Memo: cash release"), ("capex_avoided_in_year", "Memo: capex avoided"),
                     ("cumulative_including_one_time_cash", "Cumulative including one-time cash")):
        md_top.append("| %s | %s |" % (lab, " | ".join(fmt(x, p) for x in eco[key])))
    md_top += ["", "One-time cost %s; annual run cost %s; simple payback %s months; breakeven year %s; NPV %s; ROI over horizon %s."
               % (fmt(eco["one_time_cost"], p), fmt(eco["annual_run_cost"], p),
                  "n/a" if eco["simple_payback_months"] is None else "%.0f" % eco["simple_payback_months"],
                  eco["breakeven_year_ebitda_basis"] or "beyond horizon", fmt(eco["npv_ebitda_basis"], p),
                  "n/a" if eco["roi_horizon_ebitda_basis"] is None else "%.1fx" % eco["roi_horizon_ebitda_basis"]),
               "", eco["assumptions"], ""]
    with open(os.path.join(a.out, "views.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md[:4] + md_top + md[4:]))
    with open(os.path.join(a.out, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, default=float)
    nf, nw = chk.count("FAIL"), chk.count("WARN")
    rep = ["# Tie-out check report", "", "Result: **%s** - %d FAIL, %d WARN, %d INFO." % ("PASS" if nf == 0 else "FAIL", nf, nw, chk.count("INFO")), ""]
    rep += scan_note + ([""] if scan_note else [])
    for lvl in ("FAIL", "WARN", "INFO"):
        its = [i for i in chk.items if i[0] == lvl]
        if its:
            rep += ["## %s" % lvl, ""] + ["- [%s] %s" % (code, msg) for _, code, msg in its] + [""]
    with open(os.path.join(a.out, "check_report.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(rep))
    print("%s: %d FAIL, %d WARN. Base case %d initiatives; weighted EBITDA %.2f, cash %.2f, capex %.2f (%s). Outputs in %s"
          % ("PASS" if nf == 0 else "FAIL", nf, nw, len(base), totals["ebitda"], totals["cash"], totals["capex"], units, a.out))
    sys.exit(1 if nf else 0)


if __name__ == "__main__":
    main()
