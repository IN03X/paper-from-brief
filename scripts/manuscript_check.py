"""Mechanical prose, structure, disclaimer, codename, and PDF hygiene gate
for paper-from-brief v0.2.3. Template-agnostic (works on 1-col and 2-col LaTeX).
NOTE: PASS here is a calibrated floor-hygiene signal ONLY, never proof of paper quality."""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path


META_DISCLAIMER_PATTERNS = [
    r"\bwithout having executed\b",
    r"\bstrictly separating completed\b",
    r"\bunrun experimental\b",
    r"\bexplicitly document (?:two|three|four) remaining boundaries\b",
    r"\bScope boundary\s*:",
    r"\bVerification boundary\s*:",
    r"\bExperimental caveat\s*:",
    r"\bfor this report we did not run\b",
    r"\bpassed check thresholds\b",
    r"\bPassing\s*/\s*\d+",
    r"\bPass\s*\(/\d+\)",
    r"\bQC[- ]flagged\s+rows\b",
    r"\bcoded\s+evaluation\s+rows\b",
    r"本文未实测",
]

PIPELINE_JARGON_PATTERNS = [
    r"\bevidence\s+rows\b",
    r"\bevaluation\s+rows\b",
    r"\b\d[\d,]*\s+(?:primary|secondary)?\s*jobs\b",
    r"\b\d{1,3}(?:,\d{3})+\s+rows\b",
    r"\bquality[- ]flagged\b",
    r"\bhard\s+failures?\b",
    r"\bexpected\s+fields?\b",
    r"\buncalibrated\s+playback\s+notes\b",
]

INTERNAL_LEAK_PATTERNS = [
    r"\b[A-Za-z0-9_-]+\.(?:csv|tsv|py|json|jsonl|ps1|sh|bat|cmd)\b",
    r"\bemptyH_[A-Za-z0-9_]+\b",
    r"(?<![A-Za-z\\])[C-Z]:\\(?!\\)[A-Za-z0-9_ .-]+",
]

_MULTI_ARG_CMDS = (
    r"\\(?:setlength|addtolength|renewcommand|newcommand|providecommand|"
    r"definecolor|fontsize|titlespacing\*?|SetSymbolFont|SetMathAlphabet|"
    r"hypersetup|captionsetup|newcolumntype|linespread|vspace\*?|hspace\*?)"
)


def strip_tex(s: str) -> str:
    s = re.sub(r"(?<!\\)%.*", "", s)
    s = re.sub(r"\\makeatletter.*?\\makeatother", " ", s, flags=re.S)
    s = re.sub(r"\\begin\{(?:table|figure)\*?\}.*?\\end\{(?:table|figure)\*?\}", " ", s, flags=re.S)
    s = re.sub(r"\\begin\{(?:equation|align|gather)\*?\}.*?\\end\{(?:equation|align|gather)\*?\}", " EQ ", s, flags=re.S)
    s = re.sub(r"\\begin\{keywords\}.*?\\end\{keywords\}", " ", s, flags=re.S)
    s = re.sub(r"\\cite(?:\[[^\]]*\])?\{[^}]*\}", "", s)
    s = re.sub(r"\\(?:ref|eqref|label|pageref)\{[^}]*\}", "", s)
    s = re.sub(r"\\url\{[^}]*\}", " URL ", s)
    # Strip multi-brace layout/preamble commands (up to 5 brace groups, e.g., \patchcmd)
    s = re.sub(_MULTI_ARG_CMDS + r"(?:\[[^\]]*\])?(?:\{[^{}]*\}){1,5}", " ", s)
    s = re.sub(r"\\patchcmd(?:\{[^{}]*\}){1,5}", " ", s)
    # Unwrap common inline formatting commands
    for _ in range(3):
        s = re.sub(r"\\(?:textbf|textit|emph|texttt|textsc|mathrm|text|mbox|footnote)\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^\]]*\])?(?:\{[^{}]*\})*", " ", s)
    s = re.sub(r"[{}~$]", " ", s)
    s = re.sub(r"---", " — ", s)
    return re.sub(r"\s+", " ", s).strip()


def count_words(s: str) -> int:
    return len(re.findall(r"[A-Za-z0-9]+(?:[-'][A-Za-z0-9]+)*", s))


def split_sentences(s: str) -> list[str]:
    protected = re.sub(r"\b(e\.g|i\.e|et al|vs|Fig|Figs|Tab|Sec|Eq|Eqs|No|Dr|Prof)\.", r"\1<DOT>", s)
    parts = [p.replace("<DOT>", ".").strip() for p in re.split(r"(?<=[.!?])\s+", protected) if p.strip()]
    return [p for p in parts if count_words(p) >= 3]


def extract_abstract(tex: str) -> str:
    m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", tex, re.S)
    if m:
        return strip_tex(m.group(1))
    m = re.search(r"\\section\*?\{Abstract\}(.*?)(?=\\section\*?\{Introduction\})", tex, re.S)
    if m:
        return strip_tex(m.group(1))
    m = re.search(r"\\textbf\{Abstract[^}]*\}(.*?)(?=\\section\*?\{Introduction\})", tex, re.S)
    if m:
        body = m.group(1)
        body = re.split(r"\\end\{minipage\}", body)[0]
        return strip_tex(body)
    return ""


def extract_intro_paragraphs(tex: str) -> tuple[list[str], list[str]]:
    m = re.search(r"\\section\*?\{Introduction\}(.*?)(?=\\section\*?\{)", tex, re.S)
    if not m:
        return [], []
    raw = m.group(1)
    had_float = bool(re.search(r"\\begin\{(?:table|figure)\*?\}", raw))
    raw = re.sub(r"\\makeatletter.*?\\makeatother", "\n\n", raw, flags=re.S)
    raw = re.sub(r"\\begin\{(?:table|figure)\*?\}.*?\\end\{(?:table|figure)\*?\}", "\n\n", raw, flags=re.S)
    raw = re.split(r"\\fig\[|\\fig\{|\\endgroup", raw)[0]
    raw = re.sub(r"\\label\{[^}]*\}", "", raw)
    raw = re.sub(r"(?<!\\)%.*", "", raw)
    chunks = [c.strip() for c in re.split(r"\n\s*\n", raw.strip()) if c.strip()]
    raw_paras, clean_paras = [], []
    for c in chunks:
        cl = strip_tex(c)
        if count_words(cl) >= 20:
            raw_paras.append(c)
            clean_paras.append(cl)
    # If a 2-col figure* split a trailing 1-sentence roadmap from P4, re-attach it to P4
    if had_float and len(clean_paras) == 5:
        tail = clean_paras[-1]
        if count_words(tail) <= 45 and re.match(
            r"^(?:This\s+(?:paper|report|article|work)\s+is\s+organized|The\s+(?:remainder|rest)\s+of|Sections?\s+\d)",
            tail,
            re.I,
        ):
            raw_paras[3] = raw_paras[3] + " " + raw_paras[4]
            clean_paras[3] = clean_paras[3] + " " + clean_paras[4]
            raw_paras.pop()
            clean_paras.pop()
    return raw_paras, clean_paras


def extract_body_prose(tex: str) -> str:
    m_intro = re.search(r"\\section\*?\{Introduction\}", tex)
    if not m_intro:
        return ""
    after_intro = tex[m_intro.end():]
    m_next = re.search(r"\\section\*?\{", after_intro)
    if not m_next:
        return ""
    body = after_intro[m_next.start():]
    body = re.split(r"\\bibliography\{|\\begin\{thebibliography\}|\\appendix\b", body)[0]
    return strip_tex(body)


def check_manuscript(tex_path: Path, pdf_path: Path | None, max_pages: int | None, forbid: list[str],
                     skip_intro_balance: bool = False) -> dict:
    tex = tex_path.read_text(encoding="utf-8-sig", errors="replace")
    findings = []

    # 1. Abstract check
    abs_txt = extract_abstract(tex)
    abs_w = count_words(abs_txt)
    abs_sents = split_sentences(abs_txt)
    abs_avg = sum(count_words(s) for s in abs_sents) / len(abs_sents) if abs_sents else 0.0
    if abs_w == 0:
        findings.append(("FAIL", "ABSTRACT", "Could not locate Abstract text in main.tex."))
    elif abs_w > 240:
        findings.append(("FAIL", "ABSTRACT", f"Abstract too long ({abs_w} words; target 120-185w, hard ceiling 240w)."))
    elif abs_w > 205:
        findings.append(("WARN", "ABSTRACT", f"Abstract slightly long ({abs_w} words; target 120-185w)."))
    if abs_avg > 23.0:
        findings.append(("WARN", "PLAIN", f"Abstract avg sentence length is high ({abs_avg:.1f}w; target <= 19w)."))

    # 2. Introduction structure, balance, sentence length, and P2 laundry list
    raw_paras, clean_paras = extract_intro_paragraphs(tex)
    p_words = [count_words(p) for p in clean_paras]
    intro_total = sum(p_words)
    intro_sents = split_sentences(" ".join(clean_paras))
    intro_avg = sum(count_words(s) for s in intro_sents) / len(intro_sents) if intro_sents else 0.0
    long_sents = [(count_words(s), s[:90]) for s in intro_sents if count_words(s) > 38]

    if len(clean_paras) != 4:
        findings.append(("FAIL", "INT0", f"Expected 4 Introduction prose paragraphs, found {len(clean_paras)}."))
    else:
        shares = [100.0 * w / intro_total for w in p_words]
        if not skip_intro_balance:
            if shares[3] > 33.0:
                findings.append(("FAIL", "INT_BAL", f"Intro P4 bloated ({shares[3]:.1f}%, {p_words[3]}w); trim detail so P4 <= 30% (shares: {'/'.join(f'{x:.0f}' for x in shares)}%)."))
            if shares[1] < 20.5:
                findings.append(("WARN", "INT_BAL", f"Intro P2 thin ({shares[1]:.1f}%, {p_words[1]}w); expand prior-work progression (shares: {'/'.join(f'{x:.0f}' for x in shares)}%)."))
        if intro_total > 540:
            findings.append(("WARN", "INT_LEN", f"Introduction is verbose ({intro_total}w; target 340-460w)."))
        p3_first = split_sentences(clean_paras[2])[0] if split_sentences(clean_paras[2]) else ""
        if p3_first.endswith("?"):
            findings.append(("FAIL", "INT2", f"Intro P3 opens with a rhetorical question: '{p3_first[:80]}'"))
        p2_cite_blocks = re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", raw_paras[1])
        huge_cites = [b for b in p2_cite_blocks if len([k for k in b.split(",") if k.strip()]) >= 6]
        if huge_cites:
            findings.append(("WARN", "INT1", f"Intro P2 has dense citation dump(s) (>=6 keys in one \\cite): {huge_cites[0][:60]}"))

    if intro_avg > 23.0:
        findings.append(("FAIL", "PLAIN", f"Intro avg sentence length too high ({intro_avg:.1f}w; target 13-19w, ceiling 23w). Split overloaded clauses."))
    elif intro_avg > 20.5:
        findings.append(("WARN", "PLAIN", f"Intro avg sentence length slightly high ({intro_avg:.1f}w; target 13-19w)."))
    for lw, snip in long_sents[:3]:
        findings.append(("WARN", "PLAIN", f"Overloaded Intro sentence ({lw}w > 38w): '{snip}...'"))

    # 3. Body prose sentence length advisory (WARN only)
    body_txt = extract_body_prose(tex)
    body_sents = split_sentences(body_txt)
    body_avg = sum(count_words(s) for s in body_sents) / len(body_sents) if body_sents else 0.0
    if body_avg > 23.5:
        findings.append(("WARN", "PLAIN_BODY", f"Body avg sentence length is high ({body_avg:.1f}w; target <= 20w)."))

    # 4. Meta-disclaimer / report-voice / tabular & pipeline jargon checks
    tex_nocomments = re.sub(r"(?<!\\)%.*", "", tex)
    for pat in META_DISCLAIMER_PATTERNS:
        hits = re.findall(pat, tex_nocomments, flags=re.I)
        if hits:
            findings.append(("FAIL", "VOICE", f"Internal audit/meta-disclaimer or ungrounded pass tag leaked: '{hits[0]}'"))
    for pat in PIPELINE_JARGON_PATTERNS:
        hits = re.findall(pat, tex_nocomments, flags=re.I)
        if hits:
            findings.append(("WARN", "JARGON", f"Internal tabular/pipeline jargon in manuscript text: '{hits[0]}'"))

    # 5. Internal codenames / file paths / filenames leak check
    prose_only = re.sub(
        r"\\(?:includegraphics|bibliography|bibliographystyle|input|url|href|graphicspath)(?:\[[^\]]*\])?\{[^}]*\}",
        "",
        tex_nocomments,
    )
    for pat in INTERNAL_LEAK_PATTERNS:
        for m in re.finditer(pat, prose_only):
            findings.append(("FAIL", "LEAK", f"Internal filename/path leaked into prose: '{m.group(0)}'"))
    for tok in forbid:
        tok = tok.strip()
        if tok and re.search(rf"\b{re.escape(tok)}\b", prose_only):
            findings.append(("FAIL", "LEAK", f"Forbidden internal codename leaked into prose: '{tok}'"))

    # 6. Raw Markdown backticks & suspicious unescaped % inside prose
    if "`" in re.sub(r"``", "", prose_only):
        bt = re.findall(r"`[A-Za-z0-9_.-]+`", prose_only)
        if bt:
            findings.append(("WARN", "TEX", f"Possible Markdown backticks in LaTeX: {bt[:3]}"))
    for lineno, line in enumerate(tex.splitlines(), 1):
        if re.search(r"\d(?<!\\)%\s*[A-Za-z),.]", line) and not line.lstrip().startswith("%"):
            findings.append(("FAIL", "TEX", f"Likely unescaped '%' truncating prose on line {lineno}: {line.strip()[:80]}"))

    # 7. LaTeX log check (if sibling .log exists)
    log_path = tex_path.with_suffix(".log")
    if not log_path.is_file() and pdf_path is not None:
        cand = pdf_path.with_suffix(".log")
        if cand.is_file():
            log_path = cand
    if log_path.is_file():
        log_txt = log_path.read_text(encoding="utf-8", errors="replace")
        undef_cites = re.findall(r"Citation `([^']+)' on page \d+ undefined", log_txt)
        undef_refs = re.findall(r"Reference `([^']+)' on page \d+ undefined", log_txt)
        overfull = [float(x) for x in re.findall(r"Overfull \\hbox \((\d+(?:\.\d+)?)pt too wide\)", log_txt)]
        bad_overfull = [x for x in overfull if x > 6.0]
        if undef_cites:
            findings.append(("FAIL", "BUILD", f"Undefined citations in LaTeX log: {sorted(set(undef_cites))[:5]}"))
        if undef_refs:
            findings.append(("FAIL", "BUILD", f"Undefined references in LaTeX log: {sorted(set(undef_refs))[:5]}"))
        if bad_overfull:
            findings.append(("WARN", "LAYOUT", f"{len(bad_overfull)} overfull \\hbox > 6pt (max {max(bad_overfull):.1f}pt)."))

    # 8. PDF page count & text layer check
    pdf_pages = None
    if pdf_path is not None:
        if not pdf_path.is_file():
            findings.append(("FAIL", "PDF", f"Compiled PDF missing: {pdf_path}"))
        else:
            try:
                raw_txt = subprocess.check_output(
                    ["pdftotext", "-enc", "UTF-8", str(pdf_path), "-"],
                    stderr=subprocess.DEVNULL,
                ).decode("utf-8", errors="replace")
                pages = raw_txt.split("\f")
                if pages and not pages[-1].strip():
                    pages.pop()
                pdf_pages = len(pages)
                empty_pages = [i + 1 for i, p in enumerate(pages) if not p.strip()]
                if empty_pages:
                    findings.append(("FAIL", "PDF", f"Empty or image-only PDF pages: {empty_pages}"))
                if max_pages is not None and pdf_pages > max_pages:
                    findings.append(("FAIL", "BUDGET", f"PDF has {pdf_pages} pages, exceeding --max-pages {max_pages}."))
            except Exception as e:
                findings.append(("WARN", "PDF", f"Could not inspect PDF via pdftotext: {e}"))

    fails = [f for f in findings if f[0] == "FAIL"]
    warns = [f for f in findings if f[0] == "WARN"]
    return {
        "tex": str(tex_path),
        "pdf": str(pdf_path) if pdf_path else None,
        "metrics": {
            "pdf_pages": pdf_pages,
            "abstract_words": abs_w,
            "abstract_avg_sent_words": round(abs_avg, 1),
            "intro_paragraphs": len(clean_paras),
            "intro_words": intro_total,
            "intro_para_shares_pct": [round(100.0 * w / intro_total, 1) for w in p_words] if intro_total else [],
            "intro_avg_sent_words": round(intro_avg, 1),
            "intro_max_sent_words": max((count_words(s) for s in intro_sents), default=0),
            "body_avg_sent_words": round(body_avg, 1),
        },
        "status": "FAIL" if fails else ("PASS_WITH_WARNINGS" if warns else "PASS"),
        "fail_count": len(fails),
        "warn_count": len(warns),
        "findings": [{"severity": s, "id": cid, "message": msg} for s, cid, msg in findings],
    }


def main():
    ap = argparse.ArgumentParser(description="Calibrated floor-hygiene gate (paper-from-brief 0.2.3)")
    ap.add_argument("--tex", required=True, help="Path to main.tex")
    ap.add_argument("--pdf", default=None, help="Optional path to compiled PDF")
    ap.add_argument("--max-pages", type=int, default=None, help="Hard page ceiling (if applicable)")
    ap.add_argument("--forbid", default="", help="Comma-separated forbidden internal codenames")
    ap.add_argument("--json", action="store_true", help="Output JSON only")
    args = ap.parse_args()

    forbid = [t.strip() for t in args.forbid.split(",") if t.strip()]
    pdf_p = Path(args.pdf) if args.pdf else None
    res = check_manuscript(Path(args.tex), pdf_p, args.max_pages, forbid)

    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        m = res["metrics"]
        print(f"STATUS: {res['status']} (FAIL={res['fail_count']}, WARN={res['warn_count']})")
        print(
            f"METRICS: pages={m['pdf_pages']} | Abs={m['abstract_words']}w (avg {m['abstract_avg_sent_words']}w/s) | "
            f"Intro={m['intro_words']}w ({m['intro_paragraphs']}p: {m['intro_para_shares_pct']}%) | "
            f"IntroSent avg={m['intro_avg_sent_words']}w max={m['intro_max_sent_words']}w | BodySent avg={m['body_avg_sent_words']}w"
        )
        for f in res["findings"]:
            print(f"  [{f['severity']}] {f['id']}: {f['message']}")
    sys.exit(1 if res["fail_count"] > 0 else 0)


if __name__ == "__main__":
    main()
