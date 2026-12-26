---
name: top-conference-writing-figures
description: >-
  Drafts, polishes, audits, and draws publication-grade figures for top-tier AI/ML, Computer
  Vision, Medical Imaging, and Data Mining conferences (NeurIPS, ICML, ICLR, CVPR, ICCV, ECCV,
  MICCAI, AAAI, KDD). Grounded in an empirical audit of 408 accepted/award-winning conference
  papers (2022–2026) across 9 venues (348 metadata-audited PDFs: 50 Best/Outstanding/Marr/YSA
  papers + 224 ICLR 2026 Orals + 74 spatial/RL benchmarks; plus 60 ICML/OT/SSL/Bio-ML papers
  audited page-by-page visually for figure craft). Provides 7 named conference figure styles
  (including zero-text-box Geometric-Primitive-Overview for ICML/NeurIPS/ICLR), reusable vector
  SVG & Matplotlib geometric primitives, curated reference crops, exact venue column-width
  helpers, writing blueprints, and 2025–2026 submission/desk-reject compliance checklists
  (顶会论文写作、顶会插图风格、会议绘图元素库、CVPR/NeurIPS/ICLR/ICML/MICCAI/AAAI投稿标准).
---

# Top-Tier Conference Writing, Figure Styles & Submission Standards (`top-conference-writing-figures`)

Produce crisp, reviewer-proof **AI/ML, CV, Medical Imaging & AI4Science conference papers** and **style-locked figures** calibrated to the exact page budgets, column geometry, and visual aesthetics of **NeurIPS, ICML, ICLR, CVPR, ICCV, ECCV, MICCAI, AAAI, and KDD**.

---

## 1. Quick Style Router — Pick One of 7 Conference Figure Styles

Before drawing any figure, **lock one primary style** (and at most one secondary style) from [references/conference_figure_styles.md](./references/conference_figure_styles.md) + [assets/palettes/conference_palettes.json](./assets/palettes/conference_palettes.json):

| Style ID | Visual Archetype | Best Venues & Roles | Signature Visual Elements | Reference Crops (`assets/reference_crops/`) |
| :--- | :--- | :--- | :--- | :--- |
| **Style 1: `CV-Visual-Hero`** | High-impact Page-1 Teaser + Zoom-in ROI comparison | CVPR, ICCV, ECCV, ICLR (Vision/3D) | Neutral `#F4F5F7` backing, full-width or right-column compact Teaser, red/blue zoom-in inset boxes, Hero + Polar Radar/Bar fusion | `01_teasers/*` (VGGT, D4RT, BrickGPT, Mip-Splatting, DepthAnything3) |
| **Style 2: `Modular-Pastel-Pipeline`** | Multi-module architecture & end-to-end system flow | CVPR, NeurIPS, ICLR, AAAI, KDD | Left-to-right flow, vertical dashed stage dividers, muted Morandi pastel rounded boxes (`0.8–1.0pt` border, zero shadows), circular Query badges, bottom-right Legend box (Snowflake=Frozen, Fire=Trainable) | `03_system_architectures/*` (UniAD, ControlNet, ReconVLA, GxVAEs, CAT) |
| **Style 3: `Paradigm-Contrast-Minimal`** | Prior vs. Ours conceptual contrast & math visualization | NeurIPS, ICLR, ICML | Warm/lavender Prior card vs. cool blue Ours card; equation-to-geometry strip (3D→2D→graph→histogram); 3-line `Algorithm 1` box | `02_paradigm_comparison/*`, `06_math_theory_and_algorithms/*` (DPO, AlphaEdit, BioX-Bridge, WatermarkLLMs) |
| **Style 4: `Quantitative-Scaling-Grid`** | High-density empirical curves, ablations & `booktabs` tables | NeurIPS, ICML, ICLR, KDD | Despined axes, 2×5 Small Multiples with **single shared bottom legend**, Curve(28%)+Grouped Bars(70%) with top numeric labels, coral/orange `#E86F1A` for Ours vs. steel-blue baselines, log Pareto frontier, zero-vertical-rule `booktabs` with `#F1F5F9` Ours shade | `04_scaling_and_quantitative_plots/*`, `07_master_tables/*` (1000-Layer RL, Flexibility Trap, AgentGym-RL, EDM Table 1) |
| **Style 5: `Bio-Spatial-Scientific`** | AI4Science, cell segmentation, spatial omics & medical imaging | MICCAI, CVPR Bio, NeurIPS Datasets, AAAI Bio | Real WSI/CT/tissue slices with crisp scale bars (`µm/mm`), hexagonal spatial spot grids, dual-modality Amber(Gene) vs. Blue(Morphology) coding, taxonomy ribbons, compact 8-page LNCS `✓` comparison tables | `05_ai4science_bio_spatial/*`, `03_system_architectures/Bibo_HEXST_*`, `MICCAI2023_M3D_NCA_*` |
| **Style 6: `Tight-Budget-Compact`** | Extreme space-efficiency under 7–8 page limits | AAAI (7p), MICCAI (8p), KDD (8p), ICML (8p) | Right-column Teaser beside Abstract, paired `0.48\textwidth` minipage figures, 1-column Notation & `✓` Paradigm tables, concise 35–48 word captions | `01_teasers/CVPR2026_D4RT_*`, `07_master_tables/MICCAI2025_RadSeg_*`, `KDD2024_CAT_*` |
| **Style 7: `Geometric-Primitive-Overview`** | Zero-text-box mathematical, OT, SSL & Bio-ML mechanism diagrams + paired editorial plots | **ICML, NeurIPS, ICLR** (Representation Learning, OT/Flow, SSL/JEPA, Single-Cell/Bio-ML) | **Zero prose text-box flowcharts (`0/60` in audit!)**; 3D-shaded unit hyperspheres $S^{d-1}$, miniature matrix heatmaps, feature-weight spectra, bipartite attention chords, eigen-spectra, sparse OT coupling heatmaps with marginal mass bars, cell-with-nucleus icons, muted 2–3 hue palette (`#C84B31`, `#1F6E7A`, `#4A6FA5` + neutral grey), Fire/Snowflake train-vs-test micro-icons; paired dumbbells, aligned dual-column bars (no dual y-axis!), 95% CI forest plots & direct curve labels | Grounded in `N=60` visual audit (Action Matching, Linear Rep Hyp., LeJEPA, CloneOT, Meta Flow Matching, LoRA, Autoguidance, Beyond Scaling Laws) |

---

## 2. End-to-End Conference Writing & Plotting Workflow

### Step 1: Venue Calibration & Hard Compliance Check
- Consult [references/conference_submission_standards.md](./references/conference_submission_standards.md) **before drafting a single paragraph**.
- Lock exact **main page budget** (AAAI 7p, CVPR/ICCV/ICML/MICCAI/KDD 8p, NeurIPS 9p, ICLR 9–10p, ECCV 14p), **column width** (single-col vs. two-col), **Related Work placement** (Section 2 for CVPR/ICCV/ECCV/AAAI; Section 2 or Section 5/6 for NeurIPS/ICML/ICLR), and mandatory sections (NeurIPS Checklist, ICML Impact Statement, AAAI Reproducibility Checklist, ICLR Reproducibility/Ethics, KDD Artifact URL).

### Step 2: Claim-Driven Conference Narrative Drafting
- Follow [references/conference_writing_blueprint.md](./references/conference_writing_blueprint.md) (empirically grounded in `N = 348` papers; see [references/corpus_empirical_benchmarks.md](./references/corpus_empirical_benchmarks.md)):
  - **Title**: Prefer the `Acronym: Specific Mechanism for Broad Problem` colon pattern (concise, searchable, bold claim without hype).
  - **Abstract (~160–200 words, 4–6 sentences)**: (1) Context & core bottleneck -> (2) Key insight / why prior paradigms fail -> (3) Proposed method in 1–2 concrete sentences -> (4) Headline quantitative numbers + generalization/code release.
  - **Introduction (1.0–1.5 pages)**: Sharp 3-paragraph funnel + **Page-1 Figure 1 / Teaser** (present in 75–100% of CVPR/ICCV winners and rising across NeurIPS/ICLR) + explicit 3–4 bullet contribution summary (with clickable section anchors `§3.1`, `§4.2`).
  - **Method**: Pair mathematical precision with an immediate **Summary of Notations** (or inline symbol table) and **Algorithm 1** box when iterative; never hide core training/inference differences.
  - **Experiments**: Structure around **3–4 reviewer-proof questions** (Main SOTA Table with `±` std -> Controlled Component Ablations -> Scaling / Efficiency / Cost-Quality Frontier -> Qualitative / Failure Analysis) + explicit **Limitations** subsection (present in 72% of award winners and 100% of NeurIPS/KDD winners).

### Step 3: Style-Locked Figure Production Using Repo Assets & Kit
1. **Inspect reference crops** in `assets/reference_crops/<category>/` (or `00_elements_contact_sheet.png` + `elements_manifest.json`) matching your chosen Style ID to align composition and density.
2. **Compose data plots & modular schematics** with [scripts/conference_figure_kit.py](./scripts/conference_figure_kit.py):
   - Always pass exact venue widths via `get_figsize(venue="CVPR", span="double", aspect=0.38)` so font sizes render at true **1:1 scale** in LaTeX (`\includegraphics[width=\linewidth]{...}` — never shrink an oversized 14-inch figure down to 3.25 inches!).
   - Reuse clean editable vector primitives in `assets/vector_elements/` (`icon_frozen_snowflake.svg`, `icon_trainable_fire.svg`, `block_encoder_trapezoid.svg`, `block_transformer_stack.svg`, `block_3d_tensor_cube.svg`, `badge_hexagon_spatial_grid.svg`, `frame_zoom_inset_callout.svg`, `legend_architecture_box.svg`, etc.).
   - Write **self-contained captions** (~45–65 words for main figures; 35–48 words for compact venues): **Bold lead-in takeaway sentence** + explicit `(a)/(b)` or *Left/Right* visual anchors + metric direction (`↑`/`↓`).
3. **Export dual `.pdf` (vector, `pdf.fonttype=42`) + `.png` (300 DPI)** and visually inspect EVERY PNG at high resolution for zero label overlap, zero clipped text, legible `≥ 7 pt` annotations, and exact numeric match with tables.

### Step 4: Pre-Submission Desk-Reject & Visual QA Gate
Run this mandatory gate before finalizing any conference draft:
- [ ] **Exact page limit respected** without margin/font/spacing hacks (`\vspace{-...}` abuse triggers instant desk rejection at CVPR/ICCV/ECCV/MICCAI/AAAI).
- [ ] **Strict double-blind anonymity**: zero author names, affiliations, grant numbers, self-identifying URLs (use anonymous repo if linking code), or PDF metadata leaks.
- [ ] **Venue-mandatory compliance blocks included**: NeurIPS Checklist / ICML Impact Statement / ICLR Ethics & Reproducibility / AAAI Reproducibility Checklist / KDD Limitations & Artifact block.
- [ ] **Zero-Text-Box & Anti-Pattern Gate (`N=60` ICML/NeurIPS/ICLR Visual Audit Redlines)**:
  - **ZERO prose text-box flowcharts** in Fig 1 (`0/60` in audit) — encode manifolds, matrices, spectra, attention graphs, and couplings visually using **Style 7** primitives (`≤ 40` words inside Fig 1; target `15–35` words + math symbols).
  - **ZERO embedded banner titles inside graphics** (`icml2026.sty` explicitly forbids titles inside figures; `4.3%` in ICML audit) — let LaTeX captions carry titles.
  - **ZERO black borders on bars** (`edgecolor='none'`; `6.7%` in audit), **ZERO boxed callout bubbles** (`6.7%`), **ZERO dual y-axes** (`4.3%` in ICML — split into aligned shared-y dual columns), and **≤ 3–4 chromatic hues** (baselines fade into neutral grey).
- [ ] **Figure readability at 100% zoom**: every tick label and diagram token `≥ 7 pt` at final column width (`pdf.fonttype=42`, zero Type-3 fonts verified via `pdffonts`); colorblind-safe contrast (`Ours` clearly distinguished by hue + line/marker style); every table uses `booktabs` (zero vertical lines) with bold best + underlined second-best + subtle `#F1F5F9` row shade on `Ours`.
- [ ] **Zero LaTeX errors / undefined refs / severe Overfull `\hbox`** and **100% numeric parity** across Abstract, Main Tables, Figures, and Text.

---

## 3. Repository Asset Map

- [references/conference_figure_styles.md](./references/conference_figure_styles.md) — Detailed specification of all **7 Conference Figure Styles** (incl. Style 7 zero-text-box geometric primitives), typography, layout ratios & anti-patterns.
- [references/conference_writing_blueprint.md](./references/conference_writing_blueprint.md) — Writing structures, 4 winning archetypes, section budgets & conference-vs-journal contrast.
- [references/conference_submission_standards.md](./references/conference_submission_standards.md) — Verified 2025–2026 submission rules, templates, checklists & LLM policies for all 9 conferences.
- [references/corpus_empirical_benchmarks.md](./references/corpus_empirical_benchmarks.md) — Empirical metrics from `N = 348` metadata-audited PDFs + `N = 60` page-by-page visually audited ICML/OT/SSL/Bio-ML papers (`408` total).
- [scripts/conference_figure_kit.py](./scripts/conference_figure_kit.py) — Drop-in Matplotlib helper module implementing exact venue column widths, style palettes, Style 1–6 helpers, and Style 7 zero-text-box geometric & statistical primitives.
- [assets/palettes/conference_palettes.json](./assets/palettes/conference_palettes.json) — Machine-readable hex tokens & 9-venue page geometry specs.
- [assets/vector_elements/](./assets/vector_elements/README.md) — 12 copyright-free editable SVG diagram primitives + `00_vector_elements_preview.png`.
- [assets/reference_crops/](./assets/reference_crops/elements_manifest.json) — 28 high-DPI cropped reference figures from 2022–2026 award/Oral papers + `00_elements_contact_sheet.png`.
