# Stage 0: Intake, Primary Evidence, and Counterexample Audit

Never draft an outline or prose from a brief alone. A brief is a starting guide, not verified truth.

## 1. Run Deterministic Intake (`scripts/intake.py`)

In a clean working run directory with `input/brief.md` and `input/access.json` (`{"roots": ["..."]}`), or explicit `--brief` and `--roots` flags, run:

```bash
python -B <skill_dir>/scripts/intake.py --base . --overwrite
```

`intake.py` writes `trace/inputs.json`, hashing inputs and inspecting **both `input/` and all authorized read-only `roots`** for:
- Exact row counts, column headers, width mismatches, and first/last keys of every `.csv`/`.tsv` file.
- Entry counts, unique keys, and first/last keys of `.bib` files.
- Image dimensions, color mode, and EXIF orientation of raw `.png`/`.jpg`/`.jpeg`/`.webp` assets.
- Project governance files (`AGENTS.md`, `README.md`, `README.txt`).

Produce a compact, self-contained `trace/intake.md` + `trace/audit_stats.json` recording:
1. Author goal, target deliverable, hard venue/course layout or page constraints, and required disclosures.
2. What is **verified/completed** vs. **unrun/proposal-only** vs. **unknown/missing**.
3. Exact file inventory (full row counts, column names, anomalies such as missing corpus rows or key whitespace, and entry rules).

## 2. Inspect Raw Artifacts Directly & Enforce Evidence Strength

Listing files is not reading them. Inspect primary sources directly:
- **Structured tables (CSV/TSV)**: Recompute every aggregate statistic, pair count, denominator, and best-method ranking via a reproducible audit script. Always join on normalized explicit keys and assert row counts—never merge by row index or copy brief counts from memory.
- **Photographs and CAD renders**: Visually open every image before referencing or compositing it. Verify **what each file actually depicts** (briefs frequently swap filenames), check **physical upright orientation** visually (camera photos often lack EXIF rotation tags and arrive sideways), and check **exposure/brightness** (dark photos need clean brightening and background cropping before print).
- **Code and configurations**: Confirm exact input shapes, preprocessing, channel orders, and model/method names against source files or metadata tables rather than informal shorthand.
- **Literature**: Distinguish paper title, system name, specific evaluated configuration/variant, training regime, and dataset split. Prefer published venue versions over preprints when verified.
- **Claim-Strength & Strong-Negative Preservation (`0.6.5` `evidence-gate.md`)**:
  - Direct evidence permits the full claim; **partial support permits only narrower, explicitly scoped wording**; background context is never proof.
  - **Preserve justified strong negatives**: when evidence shows an incompatibility, impossibility, or failure, state it explicitly rather than softening it into a vague preference.
  - Never invent missing results or imply planned experiments have already run.

## 3. Denominator & Minimal Counterexample Challenge

Stress-test the central claims and metrics before freezing the outline:
- **Denominator & unit check**: Separate study count, configuration count, recording count, segment/instant count, and pair count. Ensure readers can recover every denominator directly from the paper's tables or appendix.
- **Local counterexample & negative-result root-cause mining**: Test whether an aggregate metric (median error, mean gain, whole-corpus F-score across imbalanced subsets, whole-recording permutation score) hides a local failure mode, extra-peak penalty, or reversal. For every negative result, degradation, or underperforming subgroup, systematically inspect per-object/per-condition breakdowns to identify *which* cases fail and *what physical, geometric, or statistical mechanism* drives the failure. Retain the minimal counterexample and explain the scoring unit.
- **Sensitivity / boundary check**: For taxonomies or protocols with an arguable boundary (e.g., local vs. global pipeline stage, or alternative tolerance thresholds), recompute under the alternative boundary to verify whether the headline conclusion still holds.
- **Falsifiability check (for proposals)**: Write two contrasting cases where a reader should reach opposite conclusions; trace both through the proposed metrics/diagnostics. If both yield identical readouts (e.g., a local swap under global permutation, or a constant signal under cyclic shift), state that boundary explicitly or add a discriminating diagnostic.

## Stage 0 Exit Gate
- Every planned statistic traces directly to a raw file or reproducible audit script in `trace/`.
- Every planned image has been visually opened, identified, and checked for upright orientation and lighting.
- Completed evidence, partial support, strong negatives, and unrun proposals are cleanly separated in `trace/intake.md`.
