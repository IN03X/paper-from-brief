# Stage 3: Body Sections, Prose-Led Equations, and Narrative Appendix

Read [qqk-craft-and-exemplars.md](qqk-craft-and-exemplars.md) before drafting. Write every body section in **continuous, cohesive prose** advancing the paper's central question—never chop Survey, System Design, Method, Experiments, or Results into bulleted checklists or sequences of bolded micro-headers (`\textbf{...}.` / `\paragraph{}`). Apply the **Plain Prose Checks** qualitatively:
- **Actor–Action–Object check**: Who does what to which object under what condition?
- **Deletion check**: Cut any clause whose removal leaves meaning, evidence, scope, and logical bridge intact.
- **Natural paragraph flow**: Use `\subsection{}` / `\subsubsection{}` for genuine structural shifts; within a subsection, let each paragraph pick up the conceptual thread of the preceding paragraph naturally (baseline $\to$ limitation; previous tensor $\to$ next module; *"Table X shows..."* $\to$ comparison $\to$ exception $\to$ takeaway). Avoid dangling `Both`, `This`, or `It` openers.
- **Voice & Noise check**: Restrained, matter-of-fact scientific English—zero promotional hype, zero audit meta-disclaimers, zero internal codenames or filenames (`emptyH_*`, `.csv`, `.tsv`), zero internal pipeline/registry jargon (`"evidence rows"`, `"QC-flagged rows"`, `"released common-support inventory"`, `"full unpruned measurement pools"`), zero ungrounded pass-cutoff headers (`"Passing / N"`), and zero apologetic table notes.

---

## 1. Related Work / Survey (`REL1–REL2`)

- **Conceptual synthesis over table recitation**: Organize by **one shared research question per paragraph/subsection** and synthesize mechanistic distinctions, shared assumptions, and failure modes. **Never walk through Table 1 row-by-row in prose** duplicating what readers already see in the table.
- Prior work owns this section: explain what each family does and trades off before noting how your design differs.
- **For a Survey contribution**:
  - Build a **full-traceability master taxonomy table** (1 row = 1 exact runtime configuration; columns = family/axis, configuration + citation, transferred signal/input, concrete receiver action; boundary cases footnoted explicitly).
  - Never merge distinct variants into an ambiguous cell or omit denominator/sensitivity counts.
  - Pair the taxonomy with an evaluation-condition audit (recomputed directly from raw tables) explaining why shared dataset names still hide mismatched splits, rates, sensors, or scoring rules.
- **Exit Tests**: `REL1` adjacent studies are contrasted on the same axis without row-by-row table repetition; `REL2` claims match primary evidence and preserve justified strong negatives (`0.6.5` `evidence-gate.md`).

## 2. System Design / Method / Comparison Framework (`MET1–MET3`, `EQ1–EQ4`)

- Open with the **core decoupling or architectural principle** and end-to-end input-to-output flow paired with the primary architecture figure.
- Describe each component by: **what it receives -> what it transforms or decouples -> what it passes downstream**.
- State explicitly what stays **fixed** vs. what **varies** across prototypes or controlled comparisons. For factorial designs, validate the full configuration grid via `python -B <skill_dir>/scripts/combinations.py choices.json`, and separate parallel/multi-pass paths explicitly to prevent circular dependency.
- Keep the system or signal (not a peripheral UI detail like "the browser") as the grammatical subject.
- **Prose-Led Equations & Formulation Continuity (`0.6.5` `equations.md`)**:
  1. Explain why the quantity or operation is needed in plain words.
  2. Introduce needed symbols, domains, indices, and units naturally before or beside the formula (never introduce an index merely to save a few words, and never overload one symbol for two distinct objects).
  3. Present the equation (never decorative; never isolated).
  4. Interpret its output and state what downstream step or empirical anomaly it explains.
  5. **No unbridged formulation drift**: When two formulas express the same quantity under different conditions (e.g., an approximation vs. full definition, or a change of excitation/variables), state the connecting assumption or transformation explicitly before the second formula; keep intermediate, iterative, and final quantities distinct.
- **Exit Tests**: `MET1` hiding equations still lets a reader trace inputs to outputs; `MET2` every computed quantity is used or interpreted; `EQ1–4` zero undefined material symbols or unbridged formulation changes.

## 3. Experiments and Results (`EXP1–EXP3`)

- **Setup**: State the question each experiment tests, eligible populations/corpora, evaluation unit, fixed vs. varied factors, comparators, and **standard published domain metrics** with uniform tolerances across physical and public benchmarks (never invent ad-hoc `Pass/Fail` cutoffs without a published standard).
- **For Unrun Proposals**: Present controlled configurations, training objectives, inference diagnostics, and falsifiability boundaries cleanly in prospective tense (`we propose / would train / would report`), stopping at concrete decision criteria—zero fabricated results.
- **For Empirical Results (Cohesive Flowing Paragraphs — Zero Over-Bulleting)**:
  1. **Anchor and narrate cleanly**: Open each results paragraph directly with the display or comparison (*"Table 1 shows..."*, *"Figure 4 compares..."*) and carry the comparison, exception, and takeaway in **continuous flowing prose**—do **NOT** chop Results into a sequence of bolded mini-headers (`\textbf{...}.`) or bullet points. Use `\subsection{}` when shifting to a genuinely distinct experiment.
  2. **Whole-picture patterns before individual highlights**: Lead naturally with the main comparison across baselines and proposed/contrasting groups before calling out individual models.
  3. **Candid adverse outcomes & trade-offs**: State weak channels, systematic biases, false-peak penalties, domain collapses, and negative results matter-of-factly alongside their physical or methodological explanation.
  4. **Exact numeric fidelity**: Every number in prose matches the main-body tables and raw audit scripts verbatim with identical denominators and rounding. Never re-expand standard acronyms after defining them once, and never write apologetic meta-notes.
- **Exit Tests**: `EXP1` protocol matches raw data/code; `EXP2` population, unit, denominator, and aggregation order are explicit; `EXP3` whole-table trends precede individual highlights, prose is scannable, and adverse outcomes are explicit.

## 4. Conclusion (`CON1–CON2`)

- **Float Containment**: Always load `\usepackage{placeins}` and place `\FloatBarrier` **before `\section{Conclusion}`**, **before `\begin{thebibliography}` / `\bibliography`**, and **before `\appendix`** so Results figures and tables NEVER drift past Conclusion or onto References.
- Target **1 compact, substantive paragraph (6–10 lines / ~100–160 words)**—not 2–3 rushed lines and not a copy-paste of the Abstract.
- Structure: (1) direct answer to the central question in core glossary terms; (2) principal supported finding and practical implication across all evaluated domains; (3) most concrete physical/methodological limitation and natural next step. Never introduce new results, undefined terms, or a section-by-section chronology.

## 5. Appendix & Required Disclosures (`AP.1–AP.7`)

- **Venue-Precedence Placement**: Place `Appendix` and disclosures **before** a venue-mandated dedicated final `References` page; otherwise place `Appendix` strictly **after** `References`, with `Author Contributions` and `AI Assistance Disclosure` at the **very end** of the document.
- **Curated Narrative Supplement**: Never dump raw engineering logs, internal window counters (`99`, `129`, `4,128`), or ungrounded pass counts into Appendix tables. Use clear proportions, standardized metrics, and concise visual diagnostics.
- **Ordering & Titles**: Order appendix sections by analytical importance or body sequence; keep section titles crisp (**<= 3–4 words**). Every appendix section, table, and figure must be cited from the main body, with model/family names matching main-body tables verbatim.
