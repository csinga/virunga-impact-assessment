"""Terrain and habitat in Virunga."""

from collections import Counter, defaultdict
from math import isfinite


def cells(data, *names):
    """Yield row, column and aligned values. Null values are preserved."""
    layers = [data[name] for name in names]
    rows = len(layers[0])
    cols = len(layers[0][0]) if rows else 0
    if not cols or any(len(a) != rows or any(len(r) != cols for r in a) for a in layers):
        raise ValueError("Expected nonempty rectangular grids of equal size")
    for r in range(rows):
        for c in range(cols):
            yield r, c, tuple(a[r][c] for a in layers)


def hectares(data):
    size = data["cell_m"]
    if not isfinite(size) or size <= 0:
        raise ValueError("Provide the positive cell width in metres")
    return size ** 2 / 10000


def analyze(data):
    area = hectares(data)
    counts = Counter()
    records = []
    unknown = outside = 0
    for r,c,(h,s,loss,inside) in cells(data,"habitat","slope_pct","loss","footprint"):
        if inside not in (0,1) or loss not in (0,1,None):
            raise ValueError("Use a binary footprint and loss mask")
        if not inside:
            outside += 1
            continue
        if None in (h,s,loss):
            unknown += 1
            continue
        if s < 0 or not isfinite(s):
            raise ValueError("Invalid slope")
        flags = []
        if h in ("wetland","forest"):
            flags.append("habitat")
        if s >= data["steep_pct"]:
            flags.append("slope")
        if loss:
            flags.append("prior_loss")
        counts.update(flags)
        records.append(dict(row=r,col=c,habitat=h,reasons=flags))
    return dict(assessed_ha=len(records)*area, unknown_ha=area*unknown,
                by_reason_ha={k:n*area for k,n in counts.items()},
                union_ha=area*sum(bool(v["reasons"]) for v in records), cells=records)

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
