---
name: nature-scientific-figures
description: >-
  Designs and renders publication-grade 300 DPI multi-panel scientific figures (Nature, Cell, Science,
  Nature Methods, Nature Communications, Genome Biology, DEVO editorial standard) via a hybrid
  AI-sprite-sheet plus Matplotlib vector composition pipeline. Empirically calibrated from N = 212
  top-journal papers and 262 visually audited plates, with 68 curated reference crops (incl. 10 Cell
  Graphical Abstracts) and 12 reusable journal SVG primitives. Works across Antigravity (AGY), Claude
  Code, and Codex. Use whenever creating, upgrading, or auditing multi-panel paper figures, conceptual
  workflow schematics, spatial/imaging overlays, Sankey/alluvial plots, or high-DPI PDF+PNG assets
  (论文插图绘制、顶刊组图排版、Nature风格科研图、示意图美化).
---

# *Nature* / DEVO-Grade Publication Figure Design (`nature-scientific-figures`)

Build cohesive, 300 DPI multi-panel scientific figures with editorial typography, rich visual diversity, and **zero crude PPT text-box schematics or garbled AI text**.

---

## 1. Core Aesthetic Laws (Strictly Enforced)

1. **Zero Crude PPT Box-and-Arrow Panels**:
   - **Never** draw conceptual/overview panels (`Fig. 1a–b`, `Fig. 5a`) as heavy rectangles crammed with multi-line paragraphs.
   - Instead, use the **Hybrid Sprite + Vector Pipeline** ([references/hybrid_illustration_pipeline.md](./references/hybrid_illustration_pipeline.md)): generate **text-free** scientific icon sprite sheets (organs, microscopy slides, cellular mechanisms) on pure white `#FFFFFF` backgrounds, strip the background with border-connected flood-fill alpha matting (`figure_kit.crop_sprite_alpha`), and compose them into Matplotlib alongside **vector labels, vector arrows, mini-heatmaps, and real data traces**.
2. **Anti-Monotony Panel Diversity**:
   - Never build a paper where Figs. 2–6 are all bare bar charts or box plots.
   - Every main figure should combine **at least 3 distinct visual idioms** chosen from [references/visual_aesthetic_system.md](./references/visual_aesthetic_system.md): e.g., spatial/imaging maps with physical scale bars + zoomed ROIs, paired slopegraphs, multi-column lollipop scorecards, Sankey / bipartite alluvial flows, cross-boundary step profiles, dot-plots (size = magnitude, color = specificity), risk–coverage Pareto frontiers, nested cohort donuts, and forest plots.
3. **Editorial Palette & Vector Typography**:
   - Use a muted, colorblind-aware editorial pastel palette (`figure_kit.PALETTE`) rather than default neon Matplotlib colors.
   - Embed TrueType fonts (`pdf.fonttype = 42`, `ps.fonttype = 42`), keep all figure text **vectorized** (only set `rasterized=True` on >10k-point scatter clouds so PDF files stay lightweight), and render math/subscripts with Matplotlib mathtext (`r"$\rho_{\mathrm{scale}}$"`, `r"($A \cap B = \emptyset$)"`) — NEVER raw code underscores (`rho_scale`) or missing Arial Unicode glyphs (`∅`).
4. **Unified Naming & Zero-Overlap Visual QA**:
   - Every label on every figure MUST match the manuscript's finalized terminology (`General-Purpose Agent` / `GP-Agent`, never legacy internal names or code keys).
   - Export **both** `.pdf` (for LaTeX inclusion) and `.png` (300 DPI for rapid inspection), and **visually inspect EVERY generated PNG at high resolution** before embedding into LaTeX. Fix every single overlapping label, legend collision, or clipped margin before finishing.

---

## 2. Standard Production Pipeline

1. **Design the Visual Blueprint & Lock Venue House Style First**:
   - Consult [references/journal_figure_styles_and_anatomy.md](./references/journal_figure_styles_and_anatomy.md) (`N = 212` empirical audit) and browse curated visual exemplars in [assets/reference_crops/README.md](./assets/reference_crops/README.md) (`68` masthead-free 220 DPI crops across Categories `01`–`05` + `10` 1:1 *Cell* Graphical Abstracts in `06_cell_graphical_abstracts/`).
   - Lock **venue-specific panel-letter case & plate budget** before coding: lowercase bold **`a, b, c`** for *Nature* / *Nature Methods* / *Nature Communications* (`venue="nature"` / `"nature_methods"` / `"nature_comms"` in `figure_kit.panel_label()`), vs. UPPERCASE bold **`A, B, C`** for *Cell* / *Cancer Cell* / *Science* (`venue="cell"` / `"science"`). Keep main plates to **3–9 panels** (`≤ 9` ceiling; push extras to Extended Data / SI) in strict row-major Z-order (`a → b → c`), and **never** put Fig. 1 on Page 1 (`0.0%` in published `T1–T3` journals).
   - Before writing code, map every figure (`Fig. 1`–`Fig. 6`, `Supp. Figs. S1–Sn`) into a `GridSpec` layout (`figsize=(12.2, 9.6..11.0)` for full-width multi-row figures) ensuring each figure mixes **qualitative visual proof** (tissue maps, mechanism strips, iterative filmstrips) with **quantitative statistical proof** (paired slopegraphs, exact distributions, scaling curves).
2. **Generate & Alpha-Mat Clean Text-Free Sprites (Once per Paper)**:
   - Prompt your image generator for **100% text-free** flat-vector / watercolor-editorial scientific sprite sheets on solid pure `#FFFFFF` backgrounds (e.g., 2×4 organ atlas sheet, 1×3 mechanism sheet, 1×3 concept icon sheet).
   - Inspect generated sheets visually; crop each sprite with `crop_sprite_alpha()` from [scripts/figure_kit.py](./scripts/figure_kit.py).
3. **Compose Directly From Frozen Raw JSON / NPZ Data & Reusable SVG Primitives**:
   - Load all plotted numbers directly from frozen result JSONs / `.npz` packs — never hard-code stale summary numbers inside figure scripts.
   - Use helpers from [scripts/figure_kit.py](./scripts/figure_kit.py) (`VENUE_PROFILES`, `apply_nature_rcparams`, `panel_label(..., venue=...)`, `add_scale_bar`, `draw_arrow`, `draw_zoom_cone`, `draw_significance_bracket`, `draw_bezier_ribbon`, `align_labels_hungarian`, `save_dual`) and patterns from [references/matplotlib_craft_patterns.md](./references/matplotlib_craft_patterns.md).
   - Reuse the **12 modular journal SVG primitives** in [assets/vector_elements/README.md](./assets/vector_elements/README.md) (`jnl_tissue_slice_roi_frame.svg`, `jnl_multiomics_stack_layers.svg`, `jnl_cohort_funnel_diagram.svg`, `jnl_cell_lineage_bifurcation.svg`, `jnl_ligand_receptor_interface.svg`, `jnl_perturbation_screen_plate.svg`, `jnl_cell_graphical_abstract_grid.svg`, `jnl_nature_6panel_gridspec.svg`, `jnl_significance_bracket_set.svg`, `jnl_legend_colorbar_dock.svg`, `jnl_benchmark_scorecard_header.svg`, `jnl_orthogonal_validation_badge.svg`).
4. **Mandatory High-Resolution Visual Audit Loop**:
   - Run the figure script and verify **0 Matplotlib `UserWarning`s** (missing glyphs, tight_layout collisions).
   - Inspect **100% of generated `.png` files** with a vision/image-read tool at high resolution, checking:
     - Zero text/marker/legend overlap (use extra `ylim` headroom or external legend placement if needed);
     - Zero raw underscores or missing font boxes (`□`);
     - Crisp µm/mm scale bars and dashed ROI boxes on all spatial/microscopy panels;
     - Exact numeric parity with manuscript tables.
   - Fix all visual micro-defects in one surgical pass, regenerate, and re-inspect every edited figure.

---

## 3. Pre-Delivery Figure Checklist

- [ ] Every main figure blends at least 3 distinct visual idioms (zero monotonous bar-plot walls).
- [ ] All conceptual/mechanism strips use crisp text-free alpha-matted sprites + vector text (zero blurry AI text, zero heavy PPT boxes).
- [ ] All spatial/microscopy panels include physical scale bars (`µm` / `mm`), Hungarian-aligned consistent domain colors across methods, and dashed ROI zoom overlays where helpful.
- [ ] Zero Matplotlib font/glyph warnings during execution; all subscripts/Greek symbols rendered cleanly via mathtext.
- [ ] Panel letter case (`a, b, c` vs. `A, B, C`) is venue-locked and progresses in strict row-major Z-order with `≤ 9` main panels per plate (secondary panels moved to Extended Data / SI).
- [ ] **Spellcheck & Physical Unit Sanity Audit**: Every text token inside the figure is spell-checked (zero CNS-caught slips like `"Saggital"`, `"Normal issue"`, `"Useability"`), gene symbols/statistical vars are italicized (`*SOX9*`, `*P*`, `*n*`), and spatial scale bars match physical magnitude (`µm` vs. `mm` on WSI!).
- [ ] **WCAG Contrast & Baseline Integrity Check**: Zero pale-yellow/lime/cyan ink printed directly on white (`#FFFFFF` — pair dark `#1E293B` ink with color swatches); zero truncated bar-chart baselines without explicit breaks.
- [ ] Both vector `.pdf` and 300 DPI `.png` exist for every main and supplementary figure.
- [ ] Every single rendered PNG has passed high-resolution visual inspection with 0 overlapping labels or clipped legends.
