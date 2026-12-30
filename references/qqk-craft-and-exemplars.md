# Qualitative Writing Craft & Authentic Exemplars (QQK Corpus)

*Distilled qualitatively from 11 `study`-split published LaTeX papers by Prof. Qiuqiang Kong (7 first-author landmarks + 4 recent CUHK works). Use these principles and real excerpts as your craft compass—never as rigid numeric formulas.*

---

## 1. Core Voice & Restraint

- **Plain, direct, unadorned English:** Favor crisp subject–verb–object sentences where technical substance carries the weight. Avoid promotional adjectives (*groundbreaking, revolutionary, pivotal, seamlessly, meticulously*) and report strong results flatly beside baselines.
- **Concrete physical grounding:** Anchor abstract tasks with one tangible real-world scene (speech/footsteps around a listener, an occluded siren, a pianist listening to quiet notes, or a frame's physical distance to the nearest onset).
- **Matter-of-fact candor:** State simple design choices, trade-offs, negative results, and unexplained error cases plainly without defensive spin or audit-style disclaimers.
- **Natural transitions (zero LLM signposting or metronomic closers):** Avoid theatrical setup templates (*"Two obstacles prevent readers from..."*, *"We address both obstacles through..."*, *"Collectively, these findings underscore..."*) and avoid ending every paragraph with a tidy syllogistic `therefore` / `thus` moral sentence—let paragraphs end directly on the concrete fact or observation when the point is already clear. Write model and method names in plain text rather than wrapping every mention in `\texttt{...}`. Use modest, transparent bridges: *"However,"*, *"To address this problem,"*, *"In contrast,"*, *"On the other hand,"*, *"Similarly,"*, *"At inference,"*.

---

## 2. Continuous Flowing Prose (Anti-Over-Bulleting)

- **Uninterrupted paragraphs are the default** from Abstract through Conclusion. Avoid `\begin{itemize}` and `\begin{enumerate}` in routine prose, contributions, method descriptions, and results.
- **Keep short enumerations inline** inside a cohesive paragraph (`First, ... Second, ... Third, ...` or `(1) ...; (2) ...; (3) ...`).
- **Avoid bold lead-in stubs (`\paragraph{}` / `\textbf{...}.`):** Do not chop Survey, System Design, Method, Experiments, or Results into sequences of bolded mini-headers. Use clean `\subsection{}` / `\subsubsection{}` headings for real structural shifts; within a subsection, let each paragraph open with a plain-text topic sentence that continues the thread of the previous paragraph (baseline $\to$ limitation; previous tensor $\to$ next module; *"Table X shows..."* $\to$ comparison $\to$ exception $\to$ takeaway).

---

## 3. Section-by-Section Craft

- **Abstract:** One tight, zero-hype paragraph: plain task definition $\to$ concrete gap (*"However, ..."*) $\to$ core method in pipeline order $\to$ headline result beside strongest baseline $\to$ repository/demo link if applicable.
- **Introduction:** Open immediately with the real-world task; trace prior work chronologically/conceptually with citations woven naturally into sentences; state concrete limitations and how the proposed method addresses them (contributions inline, not bulleted); close with a concise section roadmap.
- **Method / System Design:** When helpful, establish the conventional baseline formulation first so the proposed formulation stands out by direct notational contrast. Walk strictly top-down in forward-pass dataflow order. Introduce symbols in plain prose before display equations, explain remaining symbols immediately after with `where ...`, and state in plain words what the equation *means* physically or operationally.
- **Experiments & Results:** State reproducible setup clearly upfront. Narrate each table or figure in cohesive flowing paragraphs: anchor (*"Table X shows..."*), trace baselines to proposed variants/ablations with exact numbers, candidly note exceptions or weaknesses, and close with the empirical takeaway.
- **Conclusion:** One concise, grounded paragraph restating the contribution, headline results, concrete limitation, and realistic next step.

---

## 4. Authentic Verbatim Exemplars (Read for Cadence & Tone)

**Intro Opening (Grounded, unadorned — `2609.31492`):**
> Speech, footsteps, and music are familiar sounds around us. We can often recognize these sounds and tell where they come from. Each sound source occupies a region that can be marked on a separate acoustic map of directions around the listener. This map is a rectangular image covering $360^{\circ}$ horizontally and $180^{\circ}$ vertically. It shows the sound energy within that region, and a class label such as speech or footsteps identifies the sound. Estimating these labeled acoustic maps from audio is the task of semantic acoustic imaging [1].

**Gap Statement with Inline Enumeration (`2609.31492`):**
> Semantic acoustic imaging presents three challenges. First, conventional SELD methods predict classes and directions, but not source regions or the energy within them [2, 3]. Second, the model must predict separate labeled acoustic maps for nearby sources whose number, positions, and region sizes change over time [1]. Third, image segmentation can handle varying numbers of regions [4], but audio recordings do not directly provide features arranged like an acoustic map [5]. To address these three challenges, we need features organized by direction to predict a separate labeled acoustic map for each active source.

**Prose-Math Weaving (`2002.02065`):**
> where $j \in \{1, 2\}$. The symbol $\neg j$ indicates any class index that is different from $j$. Equation (1a) represents learning from a mixture to a separated source $s_{j}$ conditioned on $c_{j}$. Equation (1b) represents learning an identity mapping. That is, the system should learn to output the mixture itself if the condition describes the mixture. Equation (1c) represents a zero mapping. That is, the system should output silence if it is conditioned on $c_{\neg j}$.

**Cohesive Results Narration with Candid Trade-Off (`2102.09971`):**
> Our proposed speech enhancement system achieves a PESQ of 2.28, outperforming the Wiener [1] and SEGAN [2] systems. Our system achieves a CBAK of 2.96 and an SSNR of 8.75 dB, outperforming the Wiener and SEGAN systems of 2.68 and 5.07 dB, indicating the effectiveness of training speech enhancement with weakly labelled data. On the other hand, our system achieves a CSIG of 2.43 and COVL of 2.30, lower than other systems, indicating that our speech enhancement may lose details of speech, especially the high frequency component shown in Fig. 3.

**Restrained Conclusion (`2609.31492`):**
> We presented SAID for predicting a separate labeled acoustic map for each active sound source from four-channel audio. Audio2Sph learns panoramic features arranged by direction, and Sph2Imaging decodes these features into source regions, energy, and classes. Our training pipeline first pretrains Audio2Sph without class labels using online simulation, then trains SAID to predict individual source maps and classes before fine-tuning on real recordings. Our challenge submission ranks first on the official DCASE2026 Task 3 Track A evaluation set, achieving 0.1080 Macro mAP and 0.3962 Macro Pearson $r$. The model and data-generation pipeline provide a starting point for further research on audio-only semantic acoustic imaging.


---

## 5. Multi-Genre Cadence & Natural-Ending Exemplars

*Four `study`-split pairs illustrating how QQK adapts openings and paragraph rhythm across paper genres—and lets paragraphs end cleanly on a concrete gap, mechanism, or empirical fact without metronomic `therefore` / `thus` summary closers.*

### A. System / Benchmark (`1912.10211` — PANNs)

**Intro Pivot (Cross-domain benchmark contrast; ends directly on the gap):**
> However, it is still an open question how well an audio pattern recognition system can perform when trained on large-scale datasets. In computer vision, several image classification systems have been built with the large-scale ImageNet dataset [1]. In natural language processing, several language models have been built with the large-scale text datasets such as Wikipedia [2]. However, systems trained on large-scale audio datasets have been more limited [3–6].

**Results Paragraph (Ablation contrast; ends on a concrete acoustic-band fact):**
> Fig. 2(e) and Table V show the performance of the CNN14 system trained with different sample rate. The CNN14 system trained with 16 kHz audio recordings achieves an mAP of 0.427, similar (within 1.0%) to the CNN14 system trained with a sample rate of 32 kHz. On the other hand, the CNN14 system trained with 8 kHz audio recordings achieves a lower mAP of 0.406 (5.8% lower). This indicates that information in the 4 kHz - 8 kHz range is useful for audio tagging.

### B. Method / Signal Processing (`2010.01815` — High-Res Piano Transcription)

**Intro Opening (Operational definition $\to$ applications; ends on the last application):**
> Automatic music transcription (AMT) [1–3] is the task of transcribing audio recordings into symbolic representations [4], such as piano rolls, guitar fretboard charts and Musical Instrument Digital Interface (MIDI) files. AMT is an important topic of music information retrieval (MIR) and is a bridge between audio-based and symbolic-based music understanding. AMT systems have several applications, such as score following [5], audio to score alignment [6], and score-informed source separation [7].

**Method Paragraph (Forward-pass inference flow; ends directly on the output tuple):**
> At inference, we input the log mel spectrogram of an audio recording into the trained piano transcription system to calculate the frame-wise prediction, onset regression, offset regression, and velocity regression outputs. Then, we propose an algorithm to process those outputs to high-resolution note events, where each note event can be represented by a quadruple of \<piano note, onset time, offset time, velocity\>.

### C. Dataset (`2010.07061` — GiantMIDI-Piano)

**Intro Opening (Historical practice $\to$ computational shift; ends on the data scarcity):**
> Symbolic music datasets are important for music information retrieval (MIR) and musical analysis. In the Western music tradition, musicians use musical notation to write music. This notation includes pitches, rhythms, and chords of music. Musicologists used to analyse music works by reading music notation. Recently, computers have been used to process and analyse large-scale data and have been widely used in MIR. However, there is a lack of large-scale symbolic music datasets covering a wide range of solo piano works.

**Results Paragraph (Parallel corpus statistics; ends on the final physical-range fact):**
> Fig. 5 visualizes the note histogram of three composers from different eras, including J. S. Bach, Beethoven, and Liszt. The note range of J. S. Bach is mostly between $\text{C}_{2}$ and $\text{C}_{6}$ covering four octaves, which is consistent with the note range of a conventional harpsichord or organ. The note range of Beethoven is mostly between $\text{F}_{1}$ and $\text{C}_{7}$ covering five and a half octaves. The note range of Liszt is the widest, covering the whole range of a modern piano.

### D. Spatial Acoustics / Simulation (`2503.17866` — GSound-SIR)

**Intro Pivot (Concession + named toolkits $\to$ architectural coupling bottleneck):**
> Although numerous open-source libraries implement ray tracing for acoustics, most are designed for end-to-end processing and directly output the final auralization. Notable examples include GSound [1], which uses caching for real-time performance in gaming, and vaRays [2], which efficiently supports HOA-based spatial audio rendering. However, these solutions typically do not expose intermediate ray data for inspection or modification, and they couple the simulation and auralization steps in ways that complicate adapting or substituting different rendering algorithms.

**Results Paragraph (Inline `First, ... Second, ...` scaling findings; ends on the physical cause):**
> Figure 2 shows two key findings. First, both computation time and the number of valid paths scale linearly with the total ray count. Second, for the same total ray count, configurations with higher specular ray percentages consistently have longer computation times, suggesting that specular rays involve greater computational overhead than diffuse rays. This difference is likely due to the more complex reflection path validation required for specular rays.
