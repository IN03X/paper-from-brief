"""Stage 0 Intake: hash inputs and inspect structured data, BibTeX, images, and entry docs
across both input/ and all authorized read-only roots in access.json."""
import argparse
import csv
import hashlib
import json
import re
from pathlib import Path


def unique_pairs(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise ValueError(f"Duplicate JSON key: {k}")
        out[k] = v
    return out


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def inspect_tabular(p: Path) -> dict:
    delim = "\t" if p.suffix.lower() == ".tsv" else ","
    with p.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f, delimiter=delim))
    if not rows:
        return {"fields": [], "rows": 0}
    cols = rows[0]
    data_rows = [r for r in rows[1:] if any(c.strip() for c in r)]
    bad_widths = [i + 2 for i, r in enumerate(data_rows) if len(r) != len(cols)]
    info = {
        "fields": cols,
        "rows": len(data_rows),
        "first_key": data_rows[0][0] if data_rows else None,
        "last_key": data_rows[-1][0] if data_rows else None,
    }
    if bad_widths:
        info["width_mismatch_lines"] = bad_widths[:10]
    return info


def inspect_bib(p: Path) -> dict:
    txt = p.read_text(encoding="utf-8-sig", errors="replace")
    keys = re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", txt)
    return {
        "entries": len(keys),
        "unique_keys": len(set(keys)),
        "first_key": keys[0] if keys else None,
        "last_key": keys[-1] if keys else None,
    }


def inspect_image(p: Path) -> dict:
    info = {"bytes": p.stat().st_size}
    try:
        from PIL import Image, ImageStat
        with Image.open(p) as im:
            w, h = im.size
            exif = im.getexif() if hasattr(im, "getexif") else {}
            orient = exif.get(274) if exif else None
            gray = im.convert("L")
            mean_luma = round(float(ImageStat.Stat(gray).mean[0]), 1)
            info.update(
                width=w,
                height=h,
                mode=im.mode,
                exif_orientation=orient,
                mean_luma=mean_luma,
                dark_exposure_hint=mean_luma < 75.0,
            )
    except Exception:
        pass
    return info


def inspect_file(p: Path) -> dict:
    item = {"sha256": sha256_file(p), "bytes": p.stat().st_size}
    ext = p.suffix.lower()
    if ext in (".csv", ".tsv"):
        item.update(inspect_tabular(p))
    elif ext == ".bib":
        item.update(inspect_bib(p))
    elif ext in (".png", ".jpg", ".jpeg", ".webp"):
        item.update(inspect_image(p))
    return item


def scan_root(root: Path, max_depth: int = 2) -> dict:
    entries = sorted(x.name for x in root.iterdir() if not x.is_symlink())
    entry_docs = [x for x in entries if x.lower() in ("agents.md", "readme.md", "readme.txt")]
    tabular, bib, images = {}, {}, {}

    def walk(d: Path, depth: int):
        for p in sorted(d.iterdir()):
            if p.is_symlink():
                continue
            rel = p.relative_to(root).as_posix()
            if p.is_dir():
                if depth < max_depth:
                    walk(p, depth + 1)
                continue
            ext = p.suffix.lower()
            if ext in (".csv", ".tsv"):
                tabular[rel] = inspect_file(p)
            elif ext == ".bib":
                bib[rel] = inspect_file(p)
            elif ext in (".png", ".jpg", ".jpeg", ".webp"):
                images[rel] = inspect_file(p)

    walk(root, 0)
    return {
        "path": str(root),
        "top_entries": entries,
        "entry_docs": entry_docs,
        "tabular_files": tabular,
        "bib_files": bib,
        "image_files": images,
    }


def run_intake(base: Path, brief_path: Path | None = None, roots_override: list[str] | None = None) -> dict:
    folder = base / "input"
    if brief_path is None:
        brief_path = folder / "brief.md"
    if not brief_path.is_file():
        raise ValueError(f"Missing brief file: {brief_path}")

    report = {"files": {}, "roots": []}
    if folder.is_dir():
        for p in sorted(folder.iterdir()):
            if p.is_symlink() or not p.is_file():
                continue
            report["files"][p.name] = inspect_file(p)
    else:
        report["files"][brief_path.name] = inspect_file(brief_path)

    roots = roots_override
    if roots is None:
        access_file = folder / "access.json"
        if access_file.is_file():
            access = json.loads(access_file.read_text("utf-8-sig"), object_pairs_hook=unique_pairs)
            roots = access.get("roots", [])
        else:
            roots = []

    for r in roots:
        rp = Path(r)
        if not rp.is_absolute() or str(rp).startswith("\\\\") or not rp.is_dir():
            raise ValueError(f"Invalid authorized local root: {r}")
        report["roots"].append(scan_root(rp))

    return report


def main():
    ap = argparse.ArgumentParser(description="Stage 0 Intake inspector for paper-from-brief 0.2.3")
    ap.add_argument("--base", default=".", help="Working run directory (default: cwd)")
    ap.add_argument("--brief", default=None, help="Optional explicit path to brief.md")
    ap.add_argument("--roots", nargs="*", default=None, help="Optional explicit read-only data roots")
    ap.add_argument("--out", default="trace/inputs.json", help="Output JSON path relative to base")
    ap.add_argument("--overwrite", action="store_true", help="Overwrite existing output JSON")
    args = ap.parse_args()

    base = Path(args.base).resolve()
    brief = Path(args.brief).resolve() if args.brief else None
    doc = run_intake(base, brief, args.roots)
    out_path = base / args.out
    out_path.parent.mkdir(parents=True, exist_ok=True)
    mode = "w" if args.overwrite else "x"
    with out_path.open(mode, encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
    print(f"Wrote {out_path} ({len(doc['files'])} input files, {len(doc['roots'])} authorized roots).")
    print("Next: visually inspect every planned image/CSV/entry doc and write trace/intake.md.")


if __name__ == "__main__":
    main()
