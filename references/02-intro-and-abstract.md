# Stage 2: Natural Introduction & Standalone Abstract

Read [qqk-craft-and-exemplars.md](qqk-craft-and-exemplars.md) before drafting. Aim for clear, unadorned, continuous prose—never optimize against mechanical word-count quotas or stiff templates.

---

## Part A: Natural Four-Paragraph Introduction (`INT0–INT3`)

Write in **continuous prose paragraphs** (zero subheadings, zero bullet lists, zero bold lead-in stubs inside Introduction) following four clear narrative moves:
- **Opening**: Ground the task immediately in a concrete, real-world physical or human situation; explain the core mechanism in plain English and name the problem cleanly.
- **Prior Work**: Trace prior methods chronologically or conceptually by mechanism, weaving citations naturally into sentences (avoid parenthetical citation dumps).
- **Gap / Limitations**: Pivot cleanly (*"However, ..."* or *"X presents two/three challenges."*) and state specific, sourced limitations inline (`First, ... Second, ...`).
- **This Work & Roadmap**: State what the paper delivers in plain pipeline order, express concrete contributions inline, and close with a crisp 1-sentence section roadmap.

### Paragraph-by-Paragraph Recipe (Domain-Agnostic)

#### P1 — Accessible Opening (`I-O1` to `I-O4`)
1. Open Sentence 1 with an **everyday, non-jargon physical or human situation** that any technical reader immediately pictures (e.g., a camera tracking a speaker in a call; a meeting participant checking who proposed a deadline; a sensor adapting to changing room acoustics). **Never** open Sentence 1 with acronyms or subfield labels.
2. Explain the physical or operational mechanism in plain English, **then** introduce and name the core concept.
3. State what each needed element contributes or what breaks if one element is missing.
4. Close with the concrete requirement that motivates surveying prior approaches. Do **not** preview your deliverable here.

#### P2 — Prior Work by Mechanism (`I-P1` to `I-P4`)
1. Open with one framing sentence organizing prior work along a clear axis (e.g., how designs vary along two physical dimensions, or how systems route signals between components).
2. Group prior studies at **equal granularity** by **what concrete mechanism/action they perform** (who uses what to achieve which capability).
3. Place the specific approaches that P3 will contrast adjacent to one another.
4. **Anti-Laundry-List Rule**: **Never** pack `>= 6` citation keys into a single `\cite{...}` block or string system names together in one breathless sentence. Name a system only when needed for a specific contrast; otherwise state the mechanism with 1–3 precise citations.

#### P3 — Specific Obstacles (`I-G1` to `I-Gend`)
1. Open with a **natural, domain-grounded declarative sentence** naming the unresolved decision or physical tension (e.g., *"Two factors determine whether one recorder can serve a new array."* or *"Two factors make it difficult to tell which connections improve both tasks."*). **Ban** repetitive LLM boilerplate openers (*"Two obstacles prevent readers from determining..."*, *"Two obstacles currently block empirical testing..."*, *"Two practical bottlenecks limit..."*) and rhetorical questions.
2. Present each factor crisply with **`First,`** and **`Second,`**: state the core point first, followed immediately by a concrete sourced contrast or physical constraint.
3. Close with one lean sentence stating the consequence—avoid mechanical *"Consequently, ..."* filler when a direct active verb is stronger.

#### P4 — This Work, Contributions, and Roadmap (`I-W1` to `I-W4`)
1. State cleanly **what the paper delivers** in 1–2 plain, unadorned sentences (**ban** *"We address both obstacles through..."* or *"This paper addresses both obstacles..."*). Keep low-level dimensions, hyperparameter lists, and exhaustive test counts out of P4.
2. State **distinct, concrete contributions** expressing what a reader can now build, isolate, or test rather than listing engineering chores.
   - For **completed empirical/system papers**: use past/present tense for built artifacts and measured evaluations.
   - For **survey + proposal papers**: distinguish what the completed survey establishes from what the proposed framework would test (`propose / would`), **without** audit-style meta-disclaimers.
3. Close with a crisp **1-sentence roadmap** citing exact section numbers (e.g., *"Section 2 describes the system, Sections 3 and 4 present the experiments and results, and Section 5 concludes."*). Keep the roadmap attached at the end of P4.

### Introduction Exit Tests
- **INT0**: Exactly 4 prose paragraphs; 340–460 words; `P4 <= 30%` (never > P2 by a wide margin) and `P2 >= 21%`.
- **INT1**: Average sentence length `<= 19.5 w/s`; zero P2 citation dumps (`< 6` keys per `\cite{}`).
- **INT2**: P1 opens with an everyday scene and defines core terms before use; P3 opens declaratively with `First,` / `Second,`; P4 contributions directly answer P3.
- **INT3**: Zero internal codenames, zero meta-disclaimers, zero P4 implementation bloat.

---

## Part B: Standalone Abstract (`ABS1–ABS3`)

**Draft the Abstract LAST** (after Results and Conclusion are finalized) so every number and scope claim stays synchronized. Target **120–185 words** (warn > 205w, fail > 240w) and **<= 19 words/sentence** average (warn > 22w). Do **not** pack `> 6` granular audit/inventory numbers into the Abstract—keep only headline counts that anchor scale and findings.

Write four crisp moves independently of Introduction wording:
1. **Motivation & core concept** (1–2 short sentences): Plain problem need.
2. **Gap** (1 sentence): What existing systems or comparisons leave unresolved.
3. **Deliverable & method** (1–2 sentences): What was built, surveyed, or proposed at essential scale only.
4. **Principal findings & scope** (2–4 sentences): Balanced across **all** major tested datasets/prototypes (never highlight one dataset while omitting another!). State material limits naturally without audit disclaimers. Integrate any required repository URL cleanly as the final sentence.

### Abstract Exit Tests
- **ABS1**: Standalone without Title or Intro: reader recovers core concept, deliverable, empirical vs. proposed status, and scope without guessing.
- **ABS2**: 120–185 words (warn > 205w, fail > 240w); `<= 19 w/s` average; `<= 6` granular audit/inventory numbers; zero audit disclaimers.
- **ABS3**: Every major evaluated corpus/prototype is represented without cherry-picking.
