"""Calibrated PDF font, selectable-text, image-layer, and page-density audit helper
for paper-from-brief v0.2.3. Emits FAIL only for broken/non-selectable PDFs and WARN
for advisory layout/orphan/font signals (calibrated to FAIL=0, WARN=0 on Gold papers)."""
import argparse
import json
import subprocess
import sys
from pathlib import Path


def audit_pdf(pdf_path: Path, pages_dir: Path | None = None, max_pages: int | None = None) -> dict:
    findings = []
    if not pdf_path.is_file():
        return {
            "pdf": str(pdf_path),
            "status": "FAIL",
            "fail_count": 1,
            "warn_count": 0,
            "metrics": {},
            "findings": [{"severity": "FAIL", "id": "PDF_MISSING", "message": f"Missing PDF: {pdf_path}"}],
        }

    try:
        import pypdf
        reader = pypdf.PdfReader(str(pdf_path))
    except Exception as exc:
        return {
            "pdf": str(pdf_path),
            "status": "FAIL",
            "fail_count": 1,
            "warn_count": 0,
            "metrics": {},
            "findings": [{"severity": "FAIL", "id": "PDF_READ", "message": f"Unreadable PDF: {exc}"}],
        }

    num_pages = len(reader.pages)
    if num_pages == 0:
        findings.append(("FAIL", "PDF_EMPTY", "PDF contains 0 pages."))

    # Extract selectable text per page
    try:
        raw_txt = subprocess.check_output(
            ["pdftotext", "-enc", "UTF-8", str(pdf_path), "-"],
            stderr=subprocess.DEVNULL,
        ).decode("utf-8", errors="replace")
        text_pages = raw_txt.split("\f")
        if text_pages and not text_pages[-1].strip():
            text_pages.pop()
    except Exception as exc:
        text_pages = []
        findings.append(("WARN", "PDFTEXT", f"pdftotext failed: {exc}"))

    words_per_page = [len(p.split()) for p in text_pages] if text_pages else []
    imgs_per_page = []
    type3_pages = []
    tiny_rasters = []

    for i, page in enumerate(reader.pages, 1):
        try:
            imgs = list(page.images)
        except Exception:
            imgs = []
        imgs_per_page.append(len(imgs))
        for im in imgs:
            data = getattr(im, "data", b"") or b""
            # Ignore tiny 1x1 mask/spacer rasters; flag genuinely low-res large assets if inspectable
            if len(data) > 2048:
                try:
                    from PIL import Image
                    import io
                    with Image.open(io.BytesIO(data)) as pil_im:
                        if min(pil_im.size) < 80:
                            tiny_rasters.append((i, pil_im.size))
                except Exception:
                    pass

        res = page.get("/Resources") or {}
        fdict = res.get("/Font") or {}
        if hasattr(fdict, "get_object"):
            fdict = fdict.get_object()
        for _, fref in fdict.items():
            try:
                fo = fref.get_object()
                if str(fo.get("/Subtype")) == "/Type3":
                    type3_pages.append(i)
            except Exception:
                pass

        pg_words = words_per_page[i - 1] if i - 1 < len(words_per_page) else 0
        if pg_words == 0 and len(imgs) == 0:
            findings.append(("FAIL", "EMPTY_PAGE", f"Page {i} has neither selectable text nor images."))
        elif pg_words == 0:
            findings.append(("FAIL", "NO_TEXT", f"Page {i} has 0 selectable words (possible rasterized page)."))
        elif pg_words < 280 and len(imgs) == 0:
            findings.append(("WARN", "SPARSE_PAGE", f"Page {i} is sparse ({pg_words} words, 0 raster images); check for orphan lines or trailing whitespace."))

    if max_pages is not None and num_pages > max_pages:
        findings.append(("FAIL", "BUDGET", f"PDF has {num_pages} pages > --max-pages {max_pages}."))
    if type3_pages:
        findings.append(("WARN", "TYPE3_FONT", f"Type3 bitmap font(s) detected on pages {sorted(set(type3_pages))}."))
    if tiny_rasters:
        findings.append(("WARN", "LOWRES_IMG", f"Very low-resolution raster image(s) detected: {tiny_rasters[:3]}."))

    png_count = None
    if pages_dir is not None:
        if not pages_dir.is_dir():
            findings.append(("WARN", "PAGES_DIR", f"Rendered PNG directory not found: {pages_dir}"))
        else:
            pngs = sorted(pages_dir.glob("*.png"))
            png_count = len(pngs)
            if png_count != num_pages:
                findings.append(("WARN", "PNG_MISMATCH", f"Rendered PNG count ({png_count}) != PDF page count ({num_pages})."))

    fails = [f for f in findings if f[0] == "FAIL"]
    warns = [f for f in findings if f[0] == "WARN"]
    return {
        "pdf": str(pdf_path),
        "status": "FAIL" if fails else ("PASS_WITH_WARNINGS" if warns else "PASS"),
        "fail_count": len(fails),
        "warn_count": len(warns),
        "metrics": {
            "pages": num_pages,
            "words_per_page": words_per_page,
            "images_per_page": imgs_per_page,
            "rendered_pngs": png_count,
        },
        "findings": [{"severity": s, "id": cid, "message": msg} for s, cid, msg in findings],
    }


def main():
    ap = argparse.ArgumentParser(description="Calibrated PDF visual/font/density audit helper (paper-from-brief 0.2.3)")
    ap.add_argument("--pdf", required=True, help="Path to compiled PDF")
    ap.add_argument("--pages-dir", default=None, help="Optional directory containing 150-DPI rendered page PNGs")
    ap.add_argument("--max-pages", type=int, default=None, help="Optional hard page limit")
    ap.add_argument("--json", action="store_true", help="Output JSON only")
    args = ap.parse_args()

    pdir = Path(args.pages_dir) if args.pages_dir else None
    res = audit_pdf(Path(args.pdf), pdir, args.max_pages)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        m = res["metrics"]
        print(f"STATUS: {res['status']} (FAIL={res['fail_count']}, WARN={res['warn_count']})")
        print(f"METRICS: pages={m.get('pages')} | words/pg={m.get('words_per_page')} | imgs/pg={m.get('images_per_page')}")
        for f in res["findings"]:
            print(f"  [{f['severity']}] {f['id']}: {f['message']}")
    sys.exit(1 if res["fail_count"] > 0 else 0)


if __name__ == "__main__":
    main()
