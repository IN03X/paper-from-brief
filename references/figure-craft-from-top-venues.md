# Figure Craft & Information Density — Distilled from 32 Top-Venue Papers (2025–2026)

*Empirically distilled by visually inspecting ~130+ real figures across 24 recent top-conference papers (CVPR, NeurIPS, ICLR, ICML, ICASSP, SIGGRAPH, CoRL/RSS) plus 8 published Prof. Qiuqiang Kong (QQK) papers. Use this as your design compass BEFORE drafting any figure.*

---

## 1. The Figure Necessity & Information-to-Ink Gate (Should This Figure Exist?)

Formal cleanliness (aligned labels, nice colors, Times font) is **never enough**. A figure fails if it occupies valuable page space with **low information content** or merely **redraws a small table using a generic chart template**.

### Strictly Forbidden Low-Information Fillers (Observed Even in Top Venues)
1. **Redrawing a small table (`<= 10` scalar numbers)**: e.g., a boxplot encoding just 2 scalar errors (`2607.06896 Fig. 8`), a bar/dumbbell chart repeating 5 rows already printed verbatim in a nearby table, or Excel-style bars with rotated raw percentages stamped above every bar (`2612.35090 Fig. 4`). **Rule**: If a nearby table already states those numbers, **delete the figure** or replace it with a visual revealing **what the table hides** (e.g., per-object, per-channel, per-direction, or distributional structure).
2. **Generic box-and-arrow flowcharts that restate equations or 1 sentence**: e.g., bare Visio boxes (`2607.06896 Fig. 3`), clip-art robot chat diagrams omitting the actual technical mechanism (`2612.32906 Fig. 1`), or full-width 2-branch boxes consuming a tight 4-page paper's entire visual budget (`2611.07562 Fig. 1`).
3. **Zero-Figure Restraint**: When space is tight or raw granular data is unavailable to reveal higher-dimensional structure, **omitting a filler figure is strictly superior to forcing one** (`2610.32202`).

### The 4 Legitimate Jobs That Earn Figure Ink (The 2-Second Insight Test)
Every figure in `trace/visual_matrix.md` MUST pass one of these four jobs—answering in 1 sentence what the reader grasps in 2 seconds that prose and tables cannot easily show:
1. **Spatial / Physical / Geometric Reality**: Hardware anatomy, 3D-to-2D projection collisions vs. spread (`2612.27421 Fig. 1`), commutative symmetry/equivariance (`2611.30531 Fig. 1c`), directional acoustic/spatial fields (`2609.31492`, `2606.19586 Fig. 3`).
2. **Hidden Distribution, Variance, or Failure-Mode Structure**: Weight density shapes (`2610.20120 Fig. 5`), KDE distribution separation (`2612.00656 Fig. 1`), confusion-matrix mode collapse (`2611.23887 Fig. 3`), catastrophic qualitative failure vs. recovery (`2612.36387 Fig. 4`), per-object/per-distance delta breakdowns (`2603.08611 Fig. 5`) that pooled averages hide.
3. **Multi-Variable Trajectories, Pareto Frontiers, or Dynamics**: Step-by-step accuracy+cost Design Roadmaps (`2612.40064 Fig. 2`), 2D Pareto frontiers with uncertainty ellipses or sequential trajectories (`2608.09138 Fig. 4`, `2611.02620 Fig. 4`, `1912.10211 Fig. 5`), convergence curves with zoom-in insets (`2612.36387 Fig. 3b`).
4. **Non-Obvious Mechanism or Mental Model**: Equation-to-diagram color mapping (`2610.20120 Fig. 3`), side-by-side structural diff (`2610.20120 Fig. 2`), concrete-trace state-diff DAG (`2612.24641 Fig. 1`), worked tensor/matrix mechanics (`2611.02620 Fig. 3`), or task-partition grids.

---

## 2. Eight High-Signal Compositional Archetypes

1. **Micro + Macro Hybrid Teaser (`2612.00656 Fig. 1`, `2608.09138 Fig. 1`)**: Pair one unmistakable concrete instance/photo (micro intuition) directly beside or above the dataset-scale distribution or synchronized telemetry curve (macro proof).
2. **Photo + Synchronized Telemetry (`2608.09138 Fig. 5`, `2606.19586 Fig. 5–6`)**: Link real-world keyframes directly to quantitative curves via identical numbered/colored markers (`1–4`) so physical events and metric shifts align effortlessly.
3. **Data + Dynamics + Verdict Composite (`2612.36387 Fig. 3`)**: Combine dataset structure, log-scale dynamics (with a dashed zoom-in inset for late-regime separation), and a compact verdict block into one self-contained empirical proof.
4. **Equation-Synchronized & Typed-Variable Architecture (`2610.20120 Fig. 3`, `2612.38631 Fig. 2–3`)**: Color-link diagram modules directly to terms in the governing equation; visually distinguish trainable, frozen, and fixed variables; embed tiny domain/math micro-plots (waveforms, spectrograms, pole plots, concrete `3×3` matrices) instead of empty rectangles.
5. **Minimalist Structural Diff (`2610.20120 Fig. 2`)**: Place Baseline `(a)` and Proposed `(b)` side-by-side at identical scale with shared blocks aligned so the eye locks onto the single novel component in 1 second.
6. **Zero-Overlap Margin-Aligned Hardware Plate (`2607.15325 Fig. 2–3`)**: Isolate hardware on clean white/neutral space and route orthogonal thin leader lines to an aligned external numbered legend column—zero text over busy photos.
7. **Spotlight Callout & Circular Zoom Loupes (`2607.17754 Fig. 1`, `2612.27421 Fig. 1, 6`)**: Keep surrounding context muted and spotlight the single novel module or failure mechanism via a clean tinted zone or circular zoom loupe naming the exact phenomenon.
8. **Direct-Labeled Pareto / Multi-Variable Roadmap (`2612.40064 Fig. 2`, `2610.37510 Fig. 1`)**: Label key methods directly on points/bars (zero legend-hunting), lock **one warm accent color for "Ours"** against cool/muted baselines across all figures, show uncertainty/variance honestly, and **never truncate bar-chart y-axes** (`2610.20120 Fig. 4`).

---

## 3. Plain-Language Visual Self-Sufficiency & Zero-Collision Layout (Anti-Symbol-Soup Law)

A reader skimming a paper looks at the figures **before** memorizing the paper's notation. A diagram fails if it reads like a wall of unexplained internal acronyms and subscript-heavy equations stuffed into cramped boxes—this simultaneously raises the reader's prior-knowledge barrier AND causes border/arrow collisions.

1. **Plain English in Diagrams, Full Equations in Prose**: Name every module and data flow with **short, self-explanatory everyday/standard English words** (*"Audio encoder"*, *"Text encoder"*, *"2D detector"*, *"Depth estimator"*, *"Overall quality"*, *"Text alignment"*, *"Warp coordinates"*, *"Keep real parts negative"*). **NEVER** dump unexplained paper-internal acronyms (e.g., `OMI`, `TA`, `PTT`, `LRP`, `SPS`, `VFM`, `E_MC`, `b_owl`, `F_owl,bev`) or hyperparameter/implementation footnotes (`10-bit 4:2:0 Y`, `3-layer LeakyReLU`, `margin \alpha=0.2`, `Eqs. 7–8`) directly into diagram boxes—move them to prose or the caption.
2. **Strict Symbol Budget (2–4 Anchor Symbols Max)**: Keep only the **2–4 central mathematical symbols** that directly anchor the paper's core mechanism, and pair every non-standard symbol with a plain-English gloss right beside it. Strip intermediate algebraic derivations (`b=(...)/4, c=(...)/4`) and long subscript tuples (`c_{v,k}, \alpha_{v,k}, s_{v,k}, q_{v,k}`) out of the figure completely.
3. **Zero-Collision Airy Geometry (>= 35% Open Whitespace)**:
   - **Zero arrow-through-text or arrow-through-title crossings**: route skip connections cleanly outside inner sub-zones and header bands, never slicing through a box title (`Decoder Block`), border label, or sibling rail.
   - **Zero text-on-border or container overflow**: every label must sit with >= `4 pt` clearance inside its container; never let a formula spill past a box edge or let a panel title kiss an inner box border.
   - **Community-Standard Visuals Only — Ban Invented Micro-Icons**: Never replace symbol soup with prose soup, AND never replace prose soup with **invented, non-standard clip-art icons** that nobody in the field recognizes!
     - **Use ONLY universally recognized domain visuals**: actual data/domain objects (waveform, spectrogram, image with 2D boxes, 3D point cloud, 3D bounding box, real mathematical plots such as CDF / complex plane / loss curve), standard operators (`+`, `×`, `⊙`, `⊕`), and clean trapezoid Encoders/Decoders when compression/expansion is meaningful.
     - **Prefer clean labeled blocks over made-up pictograms**: If a standard module (`MLP`, `Self-Attention`, `Cross-Attention`, `Video Codec`, `Linear`) does NOT have a universal community pictogram, draw a **clean, well-proportioned labeled block** (1–3 words) rather than inventing ad-hoc doodles (e.g., 3 random vertical bars for "MLP", identical `4×4` checkerboards for both Self- and Cross-Attention, or decorative mini-icons beside every label).
     - **Cap box text to 1–4 words**: Move all multi-sentence explanations to the figure caption, never inside diagram boxes.
