"""Validate and render a short-paper section outline JSON (paper-from-brief 0.2.3)."""
import argparse
import json
from pathlib import Path


def unique(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise ValueError(f"Duplicate heading key: {k}")
        out[k] = v
    return out


def clean(s, kind):
    if not isinstance(s, str):
        raise ValueError(f"{kind} must be text")
    t = " ".join(s.split())
    if not t:
        raise ValueError(f"Empty {kind}")
    return t


def render(plan: dict) -> str:
    title = clean(plan.get("title"), "title")
    sec = plan.get("sections")
    if not isinstance(sec, dict) or not sec:
        raise ValueError("Provide a non-empty sections object")
    lines = [f"# {title}", "", "## 1. Introduction"]
    seen = {"introduction", "conclusion"}
    for n, (name, subs) in enumerate(sec.items(), 2):
        h = clean(name, "section")
        if h.casefold() in seen:
            raise ValueError(f"Duplicate or reserved section: {h}")
        seen.add(h.casefold())
        if not isinstance(subs, list):
            raise ValueError(f"Subsections for {h} must be a list")
        if len(subs) == 1:
            raise ValueError(f"Single subsection under {h}: merge into section or add second distinct subsection")
        lines.append(f"## {n}. {h}")
        subseen = set()
        for m, sub in enumerate(subs, 1):
            sh = clean(sub, "subsection")
            if sh.casefold() in subseen:
                raise ValueError(f"Duplicate subsection under {h}: {sh}")
            subseen.add(sh.casefold())
            lines.append(f"### {n}.{m}. {sh}")
    lines.append(f"## {len(sec) + 2}. Conclusion")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Validate and render section outline JSON (paper-from-brief 0.2.3)")
    ap.add_argument("plan", help="Path to outline plan.json")
    args = ap.parse_args()
    plan = json.loads(Path(args.plan).read_text("utf-8-sig"), object_pairs_hook=unique)
    print(render(plan), end="")


if __name__ == "__main__":
    main()
