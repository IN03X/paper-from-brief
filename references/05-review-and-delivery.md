# Stage 5: Mechanical Hygiene, Heterogeneous Dual-Reader Gate, and Delivery

Automated scripts catch mechanical floor defects only. **Never** certify a manuscript from script PASS or self-confidence alone (`Anti-Self-Certification Law`). Complete all four verification gates before delivery.

---

## Gate 1: Reproducible Build + Calibrated Floor Hygiene (`FAIL=0`)

1. Compile cleanly from source (`xelatex` + `bibtex` + `xelatex` ×2, or venue-required engine):
   - **0 LaTeX errors**, **0 BibTeX errors/warnings**, **0 undefined citations/references (`?`)**, **0 severe overfull `\hbox` (> 6 pt)**.
   - Render every PDF page to PNG at 150 DPI: `pdftoppm -png -r 150 paper.pdf pages/page`.
2. Run both calibrated floor-hygiene scripts:
   ```bash
   python -B <skill_dir>/scripts/manuscript_check.py --tex main.tex --pdf paper.pdf [--max-pages N] [--forbid TOKENS]
   python -B <skill_dir>/scripts/pdf_visual_audit.py --pdf paper.pdf [--pages-dir pages]
   ```
   - `manuscript_check.py` checks Abstract length/sentence average, Intro 4-paragraph structure/balance/sentence length/P2 citation dumps/P3 rhetorical questions, body sentence length advisories, meta-disclaimers, internal codename/filename leaks, unescaped `%`, build log errors, page ceiling, and selectable PDF text.
   - `pdf_visual_audit.py` checks PDF readability, selectable text per page, embedded font hygiene (Type3 warning), image layer presence/resolution advisories, and sparse/orphan trailing page warnings.
3. Resolve every `FAIL` (and any substantive `WARN`) before launching readers. Remember: `FAIL=0` is a floor check, **not** proof of good prose, figures, or layout!

---

## Gate 2: Heterogeneous Fresh-Context Dual-Reader Gate

Never rely on one generic reviewer, and **NEVER let the author coach the reviewer on what specific flaws to look for or what was just edited** (`Zero-Leading Blind Review Rule`). Always execute **two distinct reader lenses** on **brand-new** clean contexts that receive **ONLY** compiled `paper.pdf` (+ all 150-DPI `pages/page-*.png` for Reader B) + raw `brief.md` and raw `data/` — **never** writer planning notes, self-assessments, edit lists, or leading hints:
- **In Orca Multi-Agent Mode**: Launch Reader A and Reader B as two independent brand-new fresh-context subagents (`mode: independent-dual-reader`) with neutral, open-ended prompts; after revisions, spawn fresh reviewers rather than telling a prior reviewer what you fixed.
- **In Single-Session Codex Mode**: If subagents are unavailable, execute Reader A and Reader B sequentially in strict cold-read passes and label the review honestly as `mode: self`.

### Reader A — Technical & Counterexample Auditor
1. **PDF-Only Reconstruction**: Walk end-to-end through one core system path or experimental protocol using ONLY the compiled PDF's figures, tables, and formulas. Quote the exact point where a reader must guess (e.g., missing datum, undefined symbol, unbridged formula change, missing zero-input slot).
2. **Numeric & Denominator Verification**: Spot-check headline numbers, table optima, units, and denominators against raw CSVs/TSVs and BibTeX.
3. **Minimal Counterexample Challenge (`EVIDENCE`, `PROTOCOL`)**: Test whether any summary metric, pooled table, or figure conceals a local reversal, imbalanced denominator, partial-support overclaim, or softened strong negative.

### Reader B — Macro Prose & Visual Print Red-Teamer
Inspect **ALL rendered 150-DPI page PNGs** alongside `paper.pdf` and raw `brief.md`, evaluating the `0.6.5` 9-ID checks plus `EXP_TAB`:
- **`TERM`**: One name per concept across Title/Abstract/Intro/Body/Figures/Tables? Every abbreviation/system defined in prose *before* Figure 1 and later uses? Zero dangling `Both`/`This`/`It` openers? **Zero internal tabular/pipeline/registry jargon** (`"evidence rows"`, `"evaluation rows"`, `"coded evaluation rows"`, batch `"jobs"`/`"rows"` counts, `"QC-flagged rows"`, raw `Idx` columns, `emptyH_*` filenames, bare shorthand nouns like `"Corpus: X"`), and **zero ungrounded pass-cutoff headers** (`"Passing / N"`, `"Pass (/N)"`)?
- **`FLOW`**: Accessible everyday P1 -> axis-grouped P2 -> declarative `First/Second` P3 -> aligned P4 (`P4 <= P2`)? Smooth inter-paragraph bridges across body sections?
- **`DISPLAY` (Zero-Flaw Visual Necessity & Graphic Design Gate)**: Treat **any** of the following as a **blocking `P1` repair** (do NOT deliver while ANY flaw remains):
  - **Low-information filler figures**: any bar/dumbbell/box chart redrawing `<= 10` summary scalars already printed in a nearby table, or any generic box-and-arrow flowchart that merely restates equations;
  - **Symbol soup, prose-in-boxes, or invented non-standard icons**: diagrams crammed with undefined internal acronyms/algebra, multi-line explanatory sentences inside rectangles, OR ad-hoc invented pictograms that a field peer cannot recognize without reading the paper (must pass a **fresh-context Cold-Reader Figure Audit** using ONLY the rendered figure + 1-sentence caption);
  - **Font mismatch**: any sans-serif (`DejaVu Sans`) or Computer Modern figure mixed into a **Times New Roman** manuscript;
  - **Rescaled / harsh-chrome plots**: plots scaled down from arbitrary oversized canvases or using harsh black `1 pt` 4-sided borders instead of `assets/pub_style.py` / `assets/tikz_pub_preamble.tex`;
  - PowerPoint-style grey/pastel rectangular header/footer banners, giant white callout boxes or thick dark pill banners stamped over photographs, uncropped messy backgrounds, or boxed matplotlib callouts over curves;
  - Any text-on-curve, text-on-bar, dark-text-on-dark-fill, title-border touch, crowded facet ticks, or crossing arrows;
  - Severe page bloat, 30%+ blank voids, orphan 2–3 line section starts at column/page bottoms, or floats drifting past Conclusion / onto References.
- **`PLAIN` & De-AI Cadence Cold-Read**: Restrained, unadorned, continuous flowing prose matching [qqk-craft-and-exemplars.md](qqk-craft-and-exemplars.md)—flag **over-bulleting** (`\begin{itemize}`/`\begin{enumerate}` in routine prose) or **chopping body sections into sequences of bold lead-in stubs (`\textbf{...}.`)** as a `P1` prose defect. Perform an explicit **De-AI Cadence Pass**: strip metronomic paragraph-closing `therefore` / `thus` summary sentences (let paragraphs end directly on concrete facts/observations), strip unnecessary `\texttt{...}` wrapping on ordinary model/method names, eliminate single-exemplar opening repetition, and remove AI boilerplate, promotional hype, apologetic table meta-notes, and report-voice disclaimers.
- **`BOUNDARY`**: Venue template/page limit honored; honest unrun-proposal boundaries without fabricating data.

### Reconciliation Rule (Self-Diagnose = Self-Fix)
Fix every P0/P1 defect found by Reader A or Reader B, recompile, re-render 150-DPI PNGs, re-run Gate 1 scripts, and verify every fix visually on the updated PNGs before delivery.

---

## Gate 3: Post-Edit Six-Surface Ripple Check

After any substantial revision (new dataset, metric/tolerance change, moved table/figure, or layout shift), verify all six coupled surfaces:
1. **Title & Abstract**: Represents all current datasets/prototypes proportionally.
2. **Intro P4 & Roadmap**: Matches final section numbers and delivered claims.
3. **Metrics & Tolerances**: Uniform tolerances/units across physical and public tests (or explicit justification).
4. **Figure & Table Cross-Refs**: All `\ref{}` links resolve; consistent column order, bold optima, and `---` notation across all tables.
5. **Appendix Order & Titles**: Crisp <= 3–4 word titles; model/family names match main tables verbatim.
6. **Final Placement**: References and Disclosures match venue-precedence rules cleanly.

---

## Gate 4: Reproducible Package Verification

Verify clean compilation from scratch (`xelatex` + `bibtex` + `xelatex` ×2) using only deliverable-local files. Report review mode (`independent-dual-reader` vs. `self`), final page count, verified build command, and any genuine external blockers requiring future measurements.
