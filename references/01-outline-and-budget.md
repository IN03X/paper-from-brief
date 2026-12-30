# Stage 1: Claims-First Outline, Venue Budget, and Layout Binding

Structure determines comprehension. Never inherit an ad-hoc section list from an old draft or cram a paper into a mismatched two-column shell.

## 1. Bind Venue Template, Layout Style, and Page Budget First

Record the layout contract in `trace/plan.json` before drafting prose:
1. **Venue / Course Template Precedence**:
   - **If an explicit venue, conference, or course template is mandated** (e.g., 2-column IEEE/ICASSP `spconf`, NeurIPS, ACM, or a strict `6+1` page ceiling), follow its column format, font, bibliography style, and page limit strictly.
   - **If NO external template is mandated**: Default to the **airy single-column 10 pt Times New Roman layout** in `assets/airy-short-paper.tex` (`2.3 cm` margins, `\linespread{0.98}`, crisp bold-lead-in micro-paragraphs, compact `multicols{2}` References, and a balanced **Page-1 Teaser Figure 1** fitting below the 4-paragraph Introduction on Page 1). Avoid cramped multi-column layouts unless required by a venue.
   - **Ban Layout Crushing**: **Never** set `\linespread` below `0.95` or shrink margins below `2.0 cm` to force oversized tables or prose into a hard page cap. When single-column 10 pt with a strict page ceiling feels tight, **compress redundant prose and table-cell verbosity and size figures cleanly** while keeping airy margins (`>= 2.1 cm`), readable line spacing (`>= 0.97`), and zero cramped `<= 6`-line prose squeezes wedged between back-to-back floats.
2. **Mandatory Main-Body Primary Results Tables**:
   - Primary cross-method, cross-dataset, or cross-prototype quantitative comparison tables—carrying **all core standard metrics** (never truncated subsets)—**MUST sit inside the `Results` section of the main body**.
   - Never exile the full benchmark table to an Appendix while leaving an abbreviated proxy in the main text.
3. **Venue-Precedence Placement of Appendix & Disclosures**:
   - **Case A (Dedicated final References page mandated by venue/course)**: Place any `Appendix` and `AI Assistance` / `Author Contributions` disclosures **before** the dedicated final `References` page.
   - **Case B (Default / no dedicated final References page constraint)**: Place `Appendix` strictly **after** `References`, and place `Author Contributions` and `AI Assistance Disclosure` at the **very end** of the document (never stranded before the last appendix section).
4. **Pagination Hygiene**: Plan space so the final body or bibliography page never collapses into an awkward sparse orphan page (< 30% filled).

## 2. Choose Conventional Genre Structure

Pick the clean conventional skeleton matching what the paper delivers (no invented Results for a proposal; no orphan subsections):

| Paper Deliverable | Main Sections (between `1. Introduction` and `Conclusion`) |
|---|---|
| **Hardware / System + Evaluation** | `Related Work` (or merged into Intro P2 if short report) → `System Design` → `Experiments` → `Results` |
| **Verified New Method** | `Related Work` → `Method` → `Experimental Setup` → `Results` |
| **Survey + Controlled Proposal** | `Survey of Existing Systems` → `Comparison Framework` → `Proposed Experiments` |
| **Pure Survey** | `Survey of Existing Methods` → `Analysis / Discussion` |
| **Dataset / Benchmark** | `Related Work` → `Dataset` → `Evaluation Protocol` → `Baselines and Results` |

- **Related Work Merge Rule**: Keep `Related Work` / `Survey` immediately after `Introduction` by default. For non-survey short papers, if a separate `Related Work` would be thin (< 200 words or shorter than Introduction) and repeat Intro P2, merge it cleanly into a richer Intro P2.
- **Heading Discipline**: Use conventional top-level titles. Keep subsection headings to **1–4 plain concrete words** naming objects or operations (never slide prompts, rhetorical questions, or internal project codenames). Never create an orphan `X.1` without `X.2`.

## 3. Claims-First Map, Glossary, and Figure-Job Matrix

Before writing Section 1, create three compact artifacts in `trace/`:
1. **`trace/glossary.md`**: Freeze one exact name per concept, approved abbreviations, and metric notation across Title, Abstract, prose, figures, and tables.
2. **`trace/plan.md` Claim-to-Evidence Map**:
   `| Claim / Reader Decision | Raw Evidence | Proving Section | Scope / Boundary |`
   Every contribution promised in Intro P4 must land in a proving section; drop or narrow any unsupported claim.
3. **`trace/visual_matrix.md` Figure & Table Job Matrix (2-Second Insight & Anti-Table-Redraw Gate)**:
   `| Display ID | What Reader Grasps in 2s That Prose/Tables Cannot Show | Archetype (from figure-craft-from-top-venues.md) | Target Page / Section |`
   Every planned figure MUST pass the **Figure Necessity Gate** in [figure-craft-from-top-venues.md](figure-craft-from-top-venues.md): reject any figure that merely redraws `<= 10` summary numbers already in a table or draws a generic flowchart repeating equations. Fewer indispensable, high-information figures ALWAYS beat filler charts. Ensure no two displays answer the same question and every display sits within half a page of its primary discussion.

Validate the JSON outline before drafting:
```bash
python -B <skill_dir>/scripts/outline.py trace/plan.json
```

## 4. Author Alignment Gate (Interactive Workflows)

When collaborating interactively with the author, present a concise 1-page summary stating: (1) one-sentence thesis and primary vs. supporting scope, (2) section structure and layout/page budget, and (3) planned figures/tables and the question each answers. Proceed autonomously on routine layout/writing execution once the brief is unambiguous.
