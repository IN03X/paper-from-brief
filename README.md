# paper-from-brief (v0.2.3)

An agentic academic paper-writing and red-teaming skill for developing publication-ready research manuscripts from an author's brief and raw primary evidence.

## Highlights

- **Evidence-First Counterexample Auditing**: Inspects raw tables, BibTeX, code, CAD renders, and photographs directly before drafting; recomputes denominators and surfaces minimal counterexamples instead of smoothing over negative results.
- **Unadorned Flowing Academic Prose**: Qualitative writing craft distilled from published academic manuscripts (`references/qqk-craft-and-exemplars.md`)—continuous paragraphs without over-bulleting, bold lead-in stubs, or AI boilerplate.
- **Top-Venue Figure Craft & Unified Times Typography**:
  - **Figure Necessity Gate**: Forbids low-information table-redraw charts and generic box-and-arrow flowcharts; requires genuine spatial, distributional, dynamical, or mechanistic insight (`references/figure-craft-from-top-venues.md`).
  - **Community-Standard Visuals**: Bans symbol soup, multi-line prose inside diagram boxes, and invented non-standard micro-icons.
  - **Reusable Unified-Times Assets**: `assets/pub_style.py` (Tufte-minimalist Matplotlib, Times New Roman + STIX) and `assets/tikz_pub_preamble.tex` (standalone vector TikZ, Times New Roman + `newtxmath`).
- **Zero-Leading Fresh-Context Blind Review**: Enforces independent dual-reader and figure-level cold reviews on brand-new contexts with zero author hints or edit checklists (`references/04-figures-and-tables.md`, `references/05-review-and-delivery.md`).
- **Mechanical Hygiene & Unit Tests**: Includes deterministic floor-hygiene checks (`scripts/manuscript_check.py`, `scripts/pdf_visual_audit.py`) and an 11-test verification suite (`scripts/test_scripts.py`).

## Package Layout

```text
SKILL.md                                   # Core laws, 5-stage workflow, and routing table
agents/openai.yaml                         # Agent metadata contract
assets/
  airy-short-paper.tex                     # Venue-neutral Times LaTeX template
  pub_style.py                             # Unified-Times Tufte Matplotlib style module
  tikz_pub_preamble.tex                    # Unified-Times standalone TikZ preamble
references/
  00-intake-and-evidence.md                # Stage 0: raw evidence & counterexample intake
  01-outline-and-budget.md                 # Stage 1: thesis, glossary, page & figure budget
  02-intro-and-abstract.md                 # Stage 2: 4-paragraph Intro & standalone Abstract
  03-body-and-equations.md                 # Stage 3: prose-led Method, Results, Conclusion
  04-figures-and-tables.md                 # Stage 4: publication figures & compact tables
  05-review-and-delivery.md                # Stage 5: floor hygiene & zero-leading dual-reader gate
  figure-craft-from-top-venues.md          # Figure necessity, archetypes, & visual conventions
  qqk-craft-and-exemplars.md               # Qualitative academic prose craft & exemplars
scripts/
  intake.py, outline.py, combinations.py,
  manuscript_check.py, pdf_visual_audit.py,
  test_scripts.py
```

## Verification

```bash
python -B scripts/test_scripts.py
```
