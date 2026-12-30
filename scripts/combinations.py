"""Expand and validate a factorial experimental design grid (paper-from-brief 0.2.3)."""
import argparse
import itertools
import json
from pathlib import Path

try:
    from outline import unique
except ImportError:
    from scripts.outline import unique


def expand(spec: dict):
    axes = spec.get("axes")
    if not isinstance(axes, dict) or not axes:
        raise ValueError("Provide non-empty axes")
    names = list(axes)
    clean_axes = {}
    for k, vals in axes.items():
        if not isinstance(vals, list) or not vals:
            raise ValueError(f"Empty axis: {k}")
        seen = set()
        out = []
        for v in vals:
            s = " ".join(str(v).split())
            if not s or s.casefold() in seen:
                raise ValueError(f"Invalid or duplicate value in {k}: {v}")
            seen.add(s.casefold())
            out.append(s)
        clean_axes[k] = out
    excl = spec.get("exclude", [])
    kept, dropped = [], []
    for combo in itertools.product(*(clean_axes[n] for n in names)):
        row = dict(zip(names, combo))
        hit = next((e for e in excl if all(row.get(k) == v for k, v in e["when"].items())), None)
        if hit:
            dropped.append((row, hit["reason"]))
        else:
            kept.append(row)
    return names, kept, dropped


def main():
    ap = argparse.ArgumentParser(description="Expand and validate factorial choices JSON (paper-from-brief 0.2.3)")
    ap.add_argument("choices", help="Path to choices.json")
    args = ap.parse_args()
    spec = json.loads(Path(args.choices).read_text("utf-8-sig"), object_pairs_hook=unique)
    names, kept, dropped = expand(spec)
    print(f"Valid configurations: {len(kept)} | Excluded: {len(dropped)}")
    for i, r in enumerate(kept, 1):
        print(f"{i:2d}. " + " | ".join(f"{n}={r[n]}" for n in names))


if __name__ == "__main__":
    main()
