---
name: top-conference-writing-figures
description: >-
  Drafts, polishes, audits, and draws publication-grade figures for top-tier AI/ML, Computer
  Vision, NLP, HCI/Robotics/Systems, Medical Imaging, and Frontier Tech Reports (NeurIPS, ICML,
  ICLR, CVPR, ICCV, ECCV, MICCAI, AAAI, KDD, ACL, EMNLP, COLM, UIST, CHI, RSS, VLDB). Grounded in
  an empirical audit of 430 curated conference & frontier tech-report PDFs (286 v1 overlap + 144
  deeply audited 2024–2026 delta papers) plus 60 page-by-page visually audited ICML/OT/SSL/Bio-ML
  papers and N = 642 cross-track journal-vs-conference comparisons. Provides 9 named conference
  figure styles (Styles 1–6 core + Style 7 zero-text-box Geometric-Primitive-Overview + Style 8
  Agent-Loop-Schematic + Style 9 Frontier-TechReport-Scaling), 56 reusable vector SVGs, 73 curated
  reference crops across 9 categories, exact venue column-width Matplotlib helpers, writing
  blueprints, and 2025–2026 submission/desk-reject compliance checklists (顶会论文写作、顶会插图风格、
  会议绘图元素库、CVPR/NeurIPS/ICLR/ICML/ACL/MICCAI/AAAI投稿标准、Agent与技术报告绘图).
---

# Top-Tier Conference Writing, Figure Styles & Submission Standards (`top-conference-writing-figures`)

Produce crisp, reviewer-proof **AI/ML, CV, NLP, Agentic AI, Robotics/HCI, Medical Imaging, AI4Science & Frontier Lab Technical Report papers** and **style-locked figures** calibrated to the exact page budgets, column geometry, and visual aesthetics of **NeurIPS, ICML, ICLR, CVPR, ICCV, ECCV, MICCAI, AAAI, KDD, ACL/EMNLP/COLM, and UIST/CHI/RSS/VLDB**.

---

## 1. Quick Style Router — Pick One of 9 Conference Figure Styles

Before drawing any figure, **lock one primary style** (and at most one secondary style) from [references/conference_figure_styles.md](./references/conference_figure_styles.md) + [references/conference_styles_8_9_addendum.md](./references/conference_styles_8_9_addendum.md) + [assets/palettes/conference_palettes.json](./assets/palettes/conference_palettes.json):

| Style ID | Visual Archetype | Best Venues & Roles | Signature Visual Elements | Reference Crops (`assets/reference_crops/`) |
| :--- | :--- | :--- | :--- | :--- |
| **Style 1: `CV-Visual-Hero`** | High-impact Page-1 Teaser + Zoom-in ROI comparison | CVPR, ICCV, ECCV, ICLR (Vision/3D), UIST/RSS | Neutral `#F4F5F7` backing, full-width or right-column compact Teaser, red/blue zoom-in inset boxes, Hero + Polar Radar/Bar fusion | `01_teasers/*` (VGGT, D4RT, BrickGPT, Mip-Splatting, DepthAnything3, $\pi_0$, Generative Agents, R-Zero) |
| **Style 2: `Modular-Pastel-Pipeline`** | Multi-module architecture & end-to-end system flow | CVPR, NeurIPS, ICLR, AAAI, KDD, COLM | Left-to-right flow, vertical dashed stage dividers, muted Morandi pastel rounded boxes (`0.8–1.0pt` border, zero shadows), circular Query badges, bottom-right Legend box (Snowflake=Frozen, Fire=Trainable) | `03_system_architectures/*` (UniAD, ControlNet, ReconVLA, GxVAEs, CAT, Mamba, Brain-JEPA, T-JEPA, MoBA, RAG) |
| **Style 3: `Paradigm-Contrast-Minimal`** | Prior vs. Ours conceptual contrast & math visualization | NeurIPS, ICLR, ICML | Warm/lavender Prior card vs. cool blue Ours card; equation-to-geometry strip (3D→2D→graph→histogram); 3-line `Algorithm 1` box | `02_paradigm_comparison/*`, `06_math_theory_and_algorithms/*` (DPO, AlphaEdit, BioX-Bridge, WatermarkLLMs, Hyena, IRIS) |
| **Style 4: `Quantitative-Scaling-Grid`** | High-density empirical curves, ablations & `booktabs` tables | NeurIPS, ICML, ICLR, KDD | Despined axes, 2×5 Small Multiples with **single shared bottom legend**, Curve(28%)+Grouped Bars(70%) with top numeric labels, coral/orange `#E86F1A` for Ours vs. steel-blue baselines, log Pareto frontier, zero-vertical-rule `booktabs` with `#F1F5F9` Ours shade | `04_scaling_and_quantitative_plots/*`, `07_master_tables/*` (1000-Layer RL, Flexibility Trap, AgentGym-RL, Scaling Laws, TD-MPC2, VOYAGER, EDM Table 1) |
| **Style 5: `Bio-Spatial-Scientific`** | AI4Science, cell segmentation, spatial omics & medical imaging | MICCAI, CVPR Bio, NeurIPS Datasets, AAAI Bio, ICLR BioMed | Real WSI/CT/tissue slices with crisp scale bars (`µm/mm`), hexagonal spatial spot grids, dual-modality Amber(Gene) vs. Blue(Morphology) coding, taxonomy ribbons, compact 8-page LNCS `✓` comparison tables | `05_ai4science_bio_spatial/*`, `03_system_architectures/Bibo_HEXST_*`, `C038` PS3, `C028` HI-JEPA, `C297` DiffDock, `C117` HEIST |
| **Style 6: `Tight-Budget-Compact`** | Extreme space-efficiency under 7–8 page limits | AAAI (7p), MICCAI (8p), KDD (8p), ICML (8p) | Right-column Teaser beside Abstract, paired `0.48\textwidth` minipage figures, 1-column Notation & `✓` Paradigm tables, concise 35–48 word captions | `01_teasers/CVPR2026_D4RT_*`, `07_master_tables/MICCAI2025_RadSeg_*`, `KDD2024_CAT_*` |
| **Style 7: `Geometric-Primitive-Overview`** | Zero-text-box mathematical, OT, SSL & Bio-ML mechanism diagrams + paired editorial plots | **ICML, NeurIPS, ICLR** (Representation Learning, OT/Flow, SSL/JEPA, Single-Cell/Bio-ML) | **Zero prose text-box flowcharts (`0/60` in audit!)**; 3D-shaded unit hyperspheres $S^{d-1}$, miniature matrix heatmaps, feature-weight spectra, bipartite attention chords, eigen-spectra, sparse OT coupling heatmaps with marginal mass bars, cell-with-nucleus icons, muted 2–3 hue palette (`#C84B31`, `#1F6E7A`, `#4A6FA5` + neutral grey), Fire/Snowflake train-vs-test micro-icons; paired dumbbells, aligned dual-column bars (no dual y-axis!), 95% CI forest plots & direct curve labels | Grounded in `N=60` visual audit (Action Matching, Linear Rep Hyp., LeJEPA, CloneOT, Meta Flow Matching, LoRA, Autoguidance, Beyond Scaling Laws) |
| **Style 8: `Agent-Loop-Schematic`** | Autonomous agent loops, episodic memory, tool sandboxes & self-evolution (`41.0%` of 2024–2026 Delta-144!) | **ICLR, NeurIPS, ICML, ACL/EMNLP/COLM, AAAI/WWW, UIST/RSS**, Frontier Agent Reports | Nested inner/outer reflection arcs, 3-tier memory separation (working stack vs. cylinder vs. skill deck), abstracted CLI/code-diff sandbox, Verifier shield (`✓`/`✗`), gray-ancestor MCTS/phylogenetic tree, geometric role-glyph legend (**zero OS emojis / zero raw log walls**) | `08_agent_loops_and_memory/*` (`C071` DGM, `C410` SEAL, `C015` Search-R1, `C277` ADAS, `C354` FLARE, `C377` HippoRAG, `C415` Hyperagents, `C424` AI Scientist, `C404` AlphaEvolve) |
| **Style 9: `Frontier-TechReport-Scaling`** | Page-1 multi-benchmark hero strips, GRPO/RLVR post-training & log-compute scaling | **Frontier Lab TechReports** (DeepSeek, Kimi, GLM, MiniMax, Meta, DeepMind, OpenAI) & **ICLR/NeurIPS/ICML** Scaling papers | **One brand spotlight accent + stepped cool-gray competitors**, grouped bars + 1M-context efficiency curves (`3.7×–13.7×` pills), axis-free sorted leaderboard cards (`%`/`Elo`/`$` safe), in-bar vendor badges + tool-gain stacks, dashed PPO-vs-GRPO rollout pipeline, log-log power laws | `09_frontier_techreport_benchmarks/*`, `04_scaling_and_quantitative_plots/*` (`C396` DeepSeek-V4, `C426` TTT-Discover, `C398` Kimi K3, `C400` GLM-5, `C397` MiniMax-01, `C411` Meta-Harness, `C429` IndexCache, `C421` Scaling Laws) |

---

## 2. End-to-End Conference Writing & Plotting Workflow

### Step 1: Venue Calibration & Hard Compliance Check
- Consult [references/conference_submission_standards.md](./references/conference_submission_standards.md) and [references/conference_v2_delta_benchmarks.md](./references/conference_v2_delta_benchmarks.md) (`N = 430` across 12 subbuckets) **before drafting a single paragraph**.
- Lock exact **main page budget** (AAAI 7p, CVPR/ICCV/ICML/MICCAI/KDD/ACL/EMNLP/RSS 8p, NeurIPS/COLM 9p, ICLR 9–10p, VLDB 12p, ECCV 14p), **column width** (single-col vs. two-col), **Related Work placement** (`62.5%` of modern 2024–2026 Delta-144 place Related Work **late before Conclusion**, vs. `5.6%` in Section 2; omit standalone RW in `54.3%` of flagship tech reports), and mandatory sections (NeurIPS Checklist, ICML Impact Statement, ACL/EMNLP Limitations & Ethics, AAAI Reproducibility Checklist, ICLR Reproducibility/Ethics, KDD Artifact URL).
- When pivoting between a conference submission and a top-tier journal (*Nature* / *Nature Methods* / *Nature Communications*), follow [references/journal_vs_conference_translation.md](./references/journal_vs_conference_translation.md) (`N = 212` vs. `N = 430`).

### Step 2: Claim-Driven Conference Narrative Drafting
- Follow [references/conference_writing_blueprint.md](./references/conference_writing_blueprint.md) + [references/conference_v2_delta_benchmarks.md](./references/conference_v2_delta_benchmarks.md) (empirically grounded in `N = 430` papers across 8 operational archetypes, incl. dedicated playbooks for **ACL/EMNLP/COLM**, **UIST/CHI/RSS/VLDB**, **Agent & Self-Evolving AI**, and **Frontier Lab Technical Reports**):
  - **Title**: Prefer the `Acronym: Specific Mechanism for Broad Problem` colon pattern (`68.1%` in Delta-144; concise, searchable, bold claim without hype).
  - **Abstract (~185–210 words, 4–6 sentences)**: (1) Context & core bottleneck -> (2) Key insight / why prior paradigms fail -> (3) Proposed method in 1–2 concrete sentences -> (4) Headline quantitative numbers + generalization/code release.
  - **Introduction (1.0–1.5 pages)**: Sharp 3-paragraph funnel + **Page-1 Figure 1 / Teaser** (`38.2%` in Delta-144; `72.7%` CVPR, `85.7%` ICCV, `87.5%` UIST/CHI/RSS/VLDB, `55.6%` ACL/EMNLP/COLM, `51.4%` Frontier TechReports; skip for MICCAI `0.0%`) + scannable 3–4 contribution anchors (`§3.1`, `§4.2`).
  - **Method**: Pair mathematical precision with an immediate **Summary of Notations** (or inline symbol table) and **Algorithm 1** box when iterative (`31.2%` overall; `50.0%` ICML; `66.7%` ACL/EMNLP/COLM); never hide core training/inference differences.
  - **Experiments**: Clear the universal **`3 × 3 × 1`** evidence floor (`3.0` benchmarks, `3.0` primary baseline groups, `1–2` surgical ablation tables/figures, `68.1%` scaling/compute efficiency, `67.4%` qualitative/failure cases; add `≥3`-seed error bars to enter the top quartile) + explicit **Limitations & Ethics** (`80.6%` Delta-144; `100%` NeurIPS/ACL/UIST) + structured Appendix (`81.2%` ≥6p, `41.0%` ≥16p).

### Step 3: Style-Locked Figure Production Using Repo Assets & Kit
1. **Inspect reference crops** in `assets/reference_crops/<category>/` (`73` curated crops across 9 categories, previewed in `00_elements_contact_sheet.png` + `00_elements_contact_sheet_v2_delta45.png` + `elements_manifest.json`) matching your chosen Style ID (1–9) to align composition and density.
2. **Compose data plots & modular schematics** with [scripts/conference_figure_kit.py](./scripts/conference_figure_kit.py):
   - Always pass exact venue widths via `get_figsize(venue="CVPR", span="double", aspect=0.38)` so font sizes render at true **1:1 scale** in LaTeX (`\includegraphics[width=\linewidth]{...}` — never shrink an oversized 14-inch figure down to 3.25 inches!).
   - Reuse clean editable vector primitives in `assets/vector_elements/` (**56 SVGs**: `12` core v1 + `44` v2 across 6 family folders; discover programmatically via `conference_figure_kit.load_vector_element_catalog()`).
   - Use dedicated kit primitives for **Style 7** (`draw_shaded_hypersphere`, `draw_matrix_heatmap_strip`, `draw_ot_coupling_with_marginals`, `plot_paired_dumbbell`, `plot_aligned_dual_bars`, `plot_ci_forest`), **Style 8** (`draw_agent_loop_node`, `draw_reflection_arc`), and **Style 9** (`plot_techreport_hero_bars`).
   - Write **self-contained captions** (~13–16 words bold takeaway lead sentence; ~45–65 words complete legend; 35–48 words for compact venues) with explicit `(a)/(b)` or *Left/Right* visual anchors and metric direction (`↑`/`↓`).
3. **Export dual `.pdf` (vector, `pdf.fonttype=42`) + `.png` (300 DPI)** and visually inspect EVERY PNG at high resolution for zero label overlap, zero clipped text, legible `≥ 7 pt` annotations, and exact numeric match with tables.

### Step 4: Pre-Submission Desk-Reject & Visual QA Gate
Run this mandatory gate before finalizing any conference draft:
- [ ] **Exact page limit respected** without margin/font/spacing hacks (`\vspace{-...}` abuse triggers instant desk rejection at CVPR/ICCV/ECCV/MICCAI/AAAI).
- [ ] **Strict double-blind anonymity**: zero author names, affiliations, grant numbers, self-identifying URLs (use anonymous repo if linking code), or PDF metadata leaks.
- [ ] **Venue-mandatory compliance blocks included**: NeurIPS Checklist / ICML Impact Statement / ICLR Ethics & Reproducibility / ACL-EMNLP Limitations & Ethics / AAAI Reproducibility Checklist / KDD Limitations & Artifact block.
- [ ] **Zero-Text-Box & Anti-Pattern Gate (`N=60` Visual Audit + `N=144` Delta Audit Redlines)**:
  - **ZERO prose text-box flowcharts** in Fig 1 (`0/60` in ICML/OT/SSL audit) — use **Style 7** geometric primitives (`≤ 40` words inside Fig 1) or **Style 8** clean agent-loop icons (zero raw stdout/prompt log walls, zero OS emojis/Flaticon mascot soup!).
  - **ZERO embedded banner titles inside graphics** (`icml2026.sty` explicitly forbids titles inside figures; `4.3%` in ICML audit) — let LaTeX captions carry titles.
  - **ZERO black borders on bars** (`edgecolor='none'`), **ZERO boxed callout bubbles**, **ZERO uncolored dual y-axes** (split into `plot_aligned_dual_bars`), **ZERO hidden bar-chart y-axis truncations** (keep zero-based or mark `//`), **ZERO neon `hyperref` boxes** (`\hypersetup{colorlinks=true}`), and **≤ 3–4 chromatic hues** (baselines fade into neutral grey).
- [ ] **Figure readability at 100% zoom**: every tick label and diagram token `≥ 7 pt` at final column width (`pdf.fonttype=42`, zero Type-3 fonts verified via `pdffonts`); colorblind-safe contrast (`Ours` clearly distinguished by hue + line/marker style); every table uses `booktabs` (zero vertical lines) with bold best + underlined second-best + subtle `#F1F5F9` row shade on `Ours`.
- [ ] **Zero LaTeX errors / undefined refs / severe Overfull `\hbox`** and **100% numeric parity** across Abstract, Main Tables, Figures, and Text.

---

## 3. Repository Asset Map

- [references/conference_figure_styles.md](./references/conference_figure_styles.md) — Detailed specification of **Styles 1–7** (incl. Style 7 zero-text-box geometric primitives), typography, layout ratios & anti-patterns.
- [references/conference_styles_8_9_addendum.md](./references/conference_styles_8_9_addendum.md) — Detailed specification of **Style 8 (`Agent-Loop-Schematic`)** & **Style 9 (`Frontier-TechReport-Scaling`)**, `N = 144` visual audit synthesis & full 56-SVG map.
- [references/conference_writing_blueprint.md](./references/conference_writing_blueprint.md) — Writing structures, winning archetypes, section budgets & conference-vs-journal contrast.
- [references/conference_v2_delta_benchmarks.md](./references/conference_v2_delta_benchmarks.md) — Full **`N = 430`** 12-subbucket benchmarks, `N = 144` deep workload tables & dedicated playbooks for **ACL/EMNLP/COLM**, **UIST/CHI/RSS/VLDB**, **Agents**, and **Frontier TechReports**.
- [references/conference_submission_standards.md](./references/conference_submission_standards.md) — Verified 2025–2026 submission rules, templates, checklists & LLM policies for flagship conferences.
- [references/corpus_empirical_benchmarks.md](./references/corpus_empirical_benchmarks.md) — v1 `N = 348` metadata audit + `N = 60` page-by-page visually audited ICML/OT/SSL/Bio-ML papers (`408` papers).
- [references/journal_vs_conference_translation.md](./references/journal_vs_conference_translation.md) — Cross-track **`N = 642`** (`212` journals vs. `430` conferences) rhetorical, visual & workload translation playbook.
- [scripts/conference_figure_kit.py](./scripts/conference_figure_kit.py) — Drop-in Matplotlib helper module implementing exact venue column widths, 9 style palettes, Styles 1–9 helpers & vector SVG catalog loader.
- [assets/palettes/conference_palettes.json](./assets/palettes/conference_palettes.json) — Machine-readable hex tokens for **Styles 1–9** & 9-venue page geometry specs (`v3.0.0`).
- [assets/vector_elements/](./assets/vector_elements/README.md) — **56 copyright-free editable SVG diagram primitives** (`12` v1 + `44` v2 across 6 families) + `elements_manifest.json` + `00_vector_elements_preview.png`.
- [assets/reference_crops/](./assets/reference_crops/README.md) — **73 high-DPI tight-cropped reference figures** (`28` v1 + `45` v2 across 9 categories) + `elements_manifest.json` + v1 & v2 contact sheets.
