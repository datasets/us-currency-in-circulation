"""Build data/currency-in-circulation.csv from the Federal Reserve tables in archive/.

    python3 scripts/build.py
"""
import csv, decimal, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
A = ROOT / "archive"
DENOMS = ["$1", "$2", "$5", "$10", "$20", "$50", "$100", "$500 and over"]
D = decimal.Decimal


def table(name, head_re, split):
    lines = (A / name).read_text().splitlines()
    heads = [i for i, ln in enumerate(lines) if re.match(head_re, ln.strip())]
    if len(heads) != 1:
        raise SystemExit(f"{name}: header not found")
    out = {}
    for ln in lines[heads[0] + 1:]:
        if not ln.strip():
            if out:
                break
            continue
        year, rest = ln.split(None, 1)
        vals = [D(v.replace(",", "")) for v in split(rest)]
        if len(vals) != 9:
            raise SystemExit(f"{name} {year}: {len(vals)} values")
        if abs(sum(vals[:8]) - vals[8]) > D("0.45")  # eight values each rounded to 0.1:
            raise SystemExit(f"{name} {year}: denominations sum to {sum(vals[:8])}, total {vals[8]}")
        out[int(year)] = vals
    return out


def main():
    # value columns run together ("$123.5$1,988.8"), so split on the dollar signs
    value = table("coin_currcircvalue.txt", r"Year\s+\$1\s+\$2", lambda s: [v for v in s.replace(" ", "").split("$") if v])
    notes = table("coin_currcircvolume.txt", r"Year\s+\$1\s+\$2", str.split)
    if set(value) != set(notes):
        raise SystemExit("value and volume tables cover different years")
    rows = []
    for y in sorted(value):
        total = value[y][8]
        for i, d in enumerate(DENOMS + ["Total"]):
            rows.append({"year": y, "denomination": d, "value_billion_usd": value[y][i], "notes_billion": notes[y][i],
                         "share_of_value_pct": (100 * value[y][i] / total).quantize(D("0.1"), rounding=decimal.ROUND_HALF_UP)})
    with open(ROOT / "data" / "currency-in-circulation.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(len(rows), "rows,", min(value), "to", max(value))


if __name__ == "__main__":
    main()
