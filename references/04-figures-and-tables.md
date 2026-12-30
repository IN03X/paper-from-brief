# Stage 4: Publication Graphic Design (Necessity Gate + 5-Step Figure Loop) and Compact Tables

Read [figure-craft-from-top-venues.md](figure-craft-from-top-venues.md) before designing any figure. A figure fails—no matter how tidy—if it has **low information density** (redrawing 4–8 numbers already in a nearby table or stamping a generic box-and-arrow flowchart). Follow the **5-Step Closed-Loop Figure Pipeline** to produce genuinely indispensable, camera-ready vector graphics.

---

## 1. The 5-Step Closed-Loop Figure Workflow (Never Single-Pass!)

1. **Necessity & Archetype Selection (Retrieve & Match)**: First verify the figure passes the **2-Second Insight Gate** (spatial/geometric reality, hidden per-instance/distributional structure, multi-variable Pareto/dynamics, or non-obvious mechanism — **never** redrawing a small table!). Then pick the highest-signal compositional archetype from [figure-craft-from-top-venues.md](figure-craft-from-top-venues.md) and the Decision Table below.
2. **Spatial Planning (Plan Before Code)**: Sketch the exact panel zoning (`left-to-right main spine` + `soft-tinted sub-block callouts`), visual hierarchy, and whitespace budget so the main flow stays uncluttered and reusable internal blocks unpack cleanly below/beside it.
3. **Unified Style Lock (Exact Print-Size Canvas + Desaturated Chrome + Times Mandate)**:
   - **Exact Final-Width Canvas (Zero Post-Rescaling)**: Always construct Matplotlib figures (`figsize=(exact_width_in, height_in)`) and TikZ diagrams at the **exact final LaTeX width** (`6.53 in` / `16.6 cm` for A4 single-column; `3.45 in` / `8.8 cm` or `7.00 in` / `17.8 cm` for IEEE 1-col/2-col) and include them at `\includegraphics[scale=1.0]{...}` so text sizes and stroke weights never collapse or vary across figures.
   - **Use the Shared Publication Assets**:
     - For Matplotlib plots, import **`assets/pub_style.py`** and call `apply_pub_style()` (enforces **Times New Roman + STIX math**, `0.55 pt` desaturated `#4A5568` L-shaped axes, outward ticks, `#CBD5E1` `0.4 pt` hairlines, crisp `1.3 pt` data lines, and borderless legends).
     - For TikZ diagrams/plates, base every `standalone` figure on **`assets/tikz_pub_preamble.tex`** (enforces **Times New Roman + `newtxmath`**, desaturated `0.5 pt` borders, sleek `Latex` arrowheads, `0.45 pt` leader lines, and generous `4.5 pt` inner padding).
   - **Community-Standard Visuals & Zero-Jargon Discipline**: Keep **35%+ open negative space**. Do NOT dump symbol soup, multi-line prose sentences, OR **invented non-standard micro-icons** into diagram boxes! Cap module labels to **1–4 plain-English words** (with at most **2–4 glossed anchor symbols** across the whole diagram). Use **universally recognized domain visuals** (real waveforms, images, 3D boxes, mathematical plots like CDF/complex-plane/loss curves, standard operators `+`/`×`/`⊕`) and **clean labeled blocks** for standard modules (`MLP`, `Self-Attn`, `Cross-Attn`, `Codec`) instead of invented pictograms. Move explanatory prose to the caption. Never trap clean photographs inside heavy colored frames; keep structural chrome muted gray so foreground data pops off the page.
4. **Code-First Vector Rendering (Strict Tool Split)**:
   - **LaTeX/TikZ (`\documentclass[border=2pt]{standalone}` → vector PDF)** for ALL non-chart visuals: system architectures, macro-to-micro pipelines with embedded miniature domain glyphs (waveforms, spectrograms, 3D feature slabs) and inline tensor shapes, photo+CAD composite plates (external titles + ultra-thin `0.45 pt` leader lines), paired worked numeric grids, and color-coded condition matrices.
   - **Tufte-Minimalist Matplotlib (vector PDF)** ONLY for quantitative empirical plots: remove top/right spines, fold units into axis labels (no perched `1e7` scientific offsets), use translucent raw points + bold mean/error overlays or Pareto family trajectories, and share a single x-axis on multi-row time-aligned stacks.
5. **Iterative Two-Layer Review Loop (Layout Self-Check + Zero-Hint Fresh-Context Reviewer)**:
   - **Pass A — Author Layout & Print-Scale Inspection**: Compile each figure to a high-DPI PNG **at exact manuscript column width** and fix every geometric defect (zero text/border collisions, zero arrow crossings, unified Times fonts, >= 35% whitespace).
   - **Pass B — Mandatory Zero-Hint Fresh-Context Review (NEVER Coach the Reviewer!)**: Hand **ONLY the rendered figure PNG + its caption** (zero `.tex` code, zero paper body, zero author notes, and **NEVER tell the reviewer what specific flaws to look for or what you just fixed!**) to a **brand-new** fresh-context reviewer (`research` subagent in Orca, or strict cold-read pass) with a neutral, open-ended peer-review prompt (*"Read only this figure and its caption as a first-time peer reviewer. State what you understand, what is unclear, questionable, or sub-par, and whether it is publication-ready."*). After any revision, spawn a **new** fresh-context reviewer rather than coaching the prior one.

---

## 2. High-Intuition Visual Idiom Decision Table

| Figure Job | Highest-Intuition Visual Idiom | Recommended Tool |
|---|---|---|
| **System Architecture / Pipeline** | Macro-to-micro progressive disclosure: left-to-right dataflow spine + soft-tinted sub-block callouts + miniature signal/tensor glyphs + inline tensor shapes (single `*Batch dim omitted` note). | `TikZ standalone` (or Matplotlib mini-glyphs embedded in TikZ) |
| **Hardware / Physical Setup** | Tightly cropped, upright, exposure-balanced photos flanked by clean external close-ups or aligned CAD cutaways with thin `0.45 pt` leader lines in whitespace (**zero** boxes stamped over photos). | `TikZ standalone` + PIL-cropped photos |
| **Multi-Condition / Dataset Audit** | Color-coded condition-by-system dot/square matrix (or domain-native bar/co-occurrence heatmap) instead of a cramped 25+ row text table; aggregate long tails rather than cramming 100+ vertical ticks. | `TikZ standalone` or `Tufte-Matplotlib` |
| **Directional / Spatial Acoustic Field** | 3D hemispherical dome / azimuthal-equidistant polar projection with explicit incident markers and wide inter-panel gutters (`0°` / `180°` cleanly separated). | `Tufte-Matplotlib` |
| **Trade-Offs, Ablations & Diagnostics** | Pareto accuracy-vs-compute scatter with direct labels & family trajectories; synchronized `2×N` small-multiple grids with shared legend; beeswarm/stem plots for per-channel spread and angular/elevation bias. | `Tufte-Matplotlib` |
| **Mechanism / Worked Example** | **Paired** worked numeric grids covering *both* transfer directions (e.g., `DIAR→SEP` and `SEP→DIAR`), or time-aligned multi-row signal stacks sharing one x-axis. | `TikZ standalone` (grids) / `Tufte-Matplotlib` (signals) |

---

## 3. Banned Visual Anti-Patterns (Automatic P0/P1 Rejection)

1. **NO PowerPoint-style header/footer banners** or heavy monochrome wireframe stacks with uniform thick black borders.
2. **NO giant white boxes or thick dark pill banners stamped over photographs**, and **NO** uncropped messy desks/racks.
3. **NO boxed matplotlib text callouts sitting over data curves**, **NO** rainbow `jet` colormaps, and **NO** perched `1e7` axis offsets.
4. **NO label, tick, bar, or title collisions**: zero dark text on dark bars, zero `0°`/`180°` polar ticks touching across panels, zero labels crossing dashed reference lines, zero crossing arrows.

---

## 4. Compact, Scannable Main-Body Tables & Page Economy

- Fit 35–40 row primary tables cleanly on **ONE page per table** (compact booktabs with subtle column-group shading, units/direction arrows, bold optima, zero split-table 35–40% blank voids, zero apologetic meta-notes).
- Use `\needspace{4\baselineskip}` before section/subsection headers to prevent 2-line orphan starts, and `\FloatBarrier` before Conclusion, References, and Appendix so floats never drift past Conclusion or onto References.
- Honor venue/course placement rules (e.g., compact Appendix before a venue-mandated final References page).
