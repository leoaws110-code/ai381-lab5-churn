import csv
import math
from collections import Counter
from pathlib import Path
from statistics import mean, pstdev


def parse_num(val):
    if val is None:
        return None
    s = str(val).strip().lstrip("$").replace(",", "")
    if not s or s.lower() in ("na", "n/a", "nan", "null", "none"):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def psi_num(exp_vals, act_vals, bins=10):
    if not exp_vals or not act_vals:
        return 0.0
    lo, hi = min(min(exp_vals), min(act_vals)), max(max(exp_vals), max(act_vals))
    if hi == lo:
        return 0.0
    step = (hi - lo) / bins
    eps = 1e-6
    total = 0.0
    for i in range(bins):
        a = lo + i * step
        b = lo + (i + 1) * step if i < bins - 1 else hi + 1e-9
        ep = max(sum(1 for x in exp_vals if a <= x < b) / len(exp_vals), eps)
        ap = max(sum(1 for x in act_vals if a <= x < b) / len(act_vals), eps)
        total += (ap - ep) * math.log(ap / ep)
    return round(total, 4)


def psi_cat(exp_vals, act_vals):
    if not exp_vals or not act_vals:
        return 0.0
    cats = sorted(set(exp_vals) | set(act_vals))
    ec, ac = Counter(exp_vals), Counter(act_vals)
    eps = 1e-6
    total = 0.0
    for c in cats:
        ep = max(ec[c] / len(exp_vals), eps)
        ap = max(ac[c] / len(act_vals), eps)
        total += (ap - ep) * math.log(ap / ep)
    return round(total, 4)


def get_col(row, candidates):
    for c in candidates:
        if c in row and row[c] is not None:
            return row[c]
    return None


def main():
    r1 = list(csv.DictReader(Path("data/churn_v1.csv").open(newline="", encoding="utf-8")))
    r2 = list(csv.DictReader(Path("data/churn_v2.csv").open(newline="", encoding="utf-8")))
    print(f"v1 rows: {len(r1)} | v2 rows: {len(r2)}")

    md = [
        "# Churn Data Drift Report (v1 vs v2)",
        "",
        f"- Reference (`v1`): `data/churn_v1.csv` ({len(r1)} rows)",
        f"- Current (`v2`): `data/churn_v2.csv` ({len(r2)} rows)",
        "- Schema note: `monthly_charges` in `v1` appears as `monthly_fee` in `v2`.",
        "",
        "## Numerical Features",
        "| Feature (v1 -> v2) | v1 N | v2 N | PSI | Status | v1 Mean (SD) | v2 Mean (SD) |",
        "|---|---:|---:|---:|---|---|---|",
    ]

    num_specs = [
        ("tenure_months", ["tenure_months"]),
        ("monthly_charges -> monthly_fee", ["monthly_charges", "monthly_fee"]),
        ("support_calls", ["support_calls"]),
    ]
    for label, cands in num_specs:
        a = [v for v in (parse_num(get_col(x, cands)) for x in r1) if v is not None]
        b = [v for v in (parse_num(get_col(x, cands)) for x in r2) if v is not None]
        if not a or not b:
            print(f"{label}: skipped (v1={len(a)}, v2={len(b)})")
            md.append(f"| `{label}` | {len(a)} | {len(b)} | N/A | MISSING | - | - |")
            continue
        s = psi_num(a, b)
        tag = "NO_DRIFT" if s < 0.1 else ("MODERATE_DRIFT" if s < 0.25 else "HIGH_DRIFT")
        print(f"{label}: PSI={s:.4f} ({tag}) | v1={mean(a):.2f} | v2={mean(b):.2f}")
        md.append(
            f"| `{label}` | {len(a)} | {len(b)} | {s:.4f} | {tag} | "
            f"{mean(a):.2f} ({pstdev(a):.2f}) | {mean(b):.2f} ({pstdev(b):.2f}) |"
        )

    md.extend(["", "## Categorical Features", "| Feature | PSI | Status |", "|---|---:|---|"])
    for col in ["contract", "internet_service"]:
        a = [str(x[col]).strip() for x in r1 if x.get(col) and str(x[col]).strip()]
        b = [str(x[col]).strip() for x in r2 if x.get(col) and str(x[col]).strip()]
        s = psi_cat(a, b)
        tag = "NO_DRIFT" if s < 0.1 else ("MODERATE_DRIFT" if s < 0.25 else "HIGH_DRIFT")
        print(f"{col}: PSI={s:.4f} ({tag})")
        md.append(f"| `{col}` | {s:.4f} | {tag} |")

    out_path = Path("drift/drift_summary.md")
    out_path.write_text("\n".join(md) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
