# Top-Tier Conference Figure Design System — Six Named Visual Styles

> Empirically distilled from visual inspection of **30+ award-winning & Oral figures** across **9 top conferences** (`NeurIPS, ICML, ICLR, CVPR, ICCV, ECCV, MICCAI, AAAI, KDD`) and quantitative measurement across **348 accepted PDFs (2022–2026)**.

---

## 0. Universal Physical Laws of Top-Conference Figures (Never Break These)

1. **Design at Exact Final Column Width (1:1 Scale Rule)**:
   - Never plot a huge `figsize=(14, 10)` chart and shrink it with `\includegraphics[width=\linewidth]` into a `3.25 in` CVPR/ICML column — ticks collapse to unreadable 3 pt dust!
   - Always generate figures at exact target width (`conference_figure_kit.get_figsize(venue, span)`):
     - **Single-Column Venues**: NeurIPS / ICLR = **`5.50 in`**; ECCV / MICCAI (LNCS) = **`4.80 in`**.
     - **Two-Column Venues (Single-Column `figure`)**: CVPR / ICCV / ICML = **`3.25 in`**; AAAI = **`3.30 in`**; KDD = **`3.33 in`**.
     - **Two-Column Venues (Full-Width `figure*`)**: ICML = **`6.75 in`**; CVPR / ICCV = **`6.875 in`**; AAAI = **`6.975 in`**; KDD = **`7.00 in`**.
2. **Typography Hierarchy Inside Figures**:
   - **Body prose is Serif** (Times / Computer Modern), while **inside-figure labels are almost universally clean Sans-Serif** (`Arial`, `Helvetica`, `DejaVu Sans`, `Roboto`) for crisp legibility at small sizes.
   - **Hard floor**: tick labels / annotations **`≥ 7.0 pt`** (ideal `7.5–9.0 pt` at 1:1 width); axis titles & module headers **`8.5–10.0 pt bold`**; panel letters `(a)/(b)` or **`A`/`B`** **`9.5–11.0 pt bold`**.
   - Use Matplotlib mathtext (`r"$\mathcal{L}_{\mathrm{align}}$"`) or true Unicode arrows (`↑`/`↓`) — never raw snake_case variable names (`loss_align`).
3. **Vector-First, Zero-Raster-Text Export**:
   - Export **`.pdf` with `pdf.fonttype = 42`** (embedded TrueType vector fonts) for LaTeX, plus **300 DPI `.png`** for visual QA.
   - Only rasterize dense >10k-point scatter clouds (`rasterized=True`) or photographic/WSI backgrounds; all lines, boxes, arrows, and text remain crisp vector paths.
4. **Caption Craft (Empirical Benchmarks from N = 348 PDFs)**:
   - Median figure caption length: **45–68 words** (CVPR/ICCV/NeurIPS/ECCV ~58–68 words; compact MICCAI/AAAI/KDD ~30–46 words).
   - **Mandatory 3-part formula**:
     1. **Bold lead-in takeaway sentence** summarizing *what the reader should conclude* (not merely "Results on dataset X");
     2. **Panel / visual navigation cues** (`(a)`–`(d)`, or italic *Left:* / *Right:*);
     3. **Key legend / metric polarity** (`↑` higher is better, dashed line = baseline, error bars = ±1 SD across 3 seeds).

---

## 1. The Six Named Top-Conference Visual Styles

### Style 1: `CV-Visual-Hero`（视觉冲击与局部放大流派）
- **Best For**: CVPR / ICCV / ECCV / ICLR Vision & 3D papers — **Page-1 Teasers** and **Qualitative Comparison Grids**.
- **Benchmarks**: *VGGT* (CVPR25 Best), *D4RT* (CVPR26 Best), *BrickGPT* (ICCV25 Marr), *Mip-Splatting* (CVPR24 Best Student), *Depth Anything 3* (ICLR26 Oral), *Heat Kernel Textures* (ECCV26 Best).
- **Anatomy & Recipes**:
  1. **Three Proven Page-1 Teaser Layouts**:
     - *Full-Width Banner (`figure*` above Abstract)*: Used in 75–100% of CVPR/ICCV award winners (`VGGT`, `BrickGPT`, `Mip-Splatting`, `VAR`). Aspect ratio `W:H ≈ 2.2:1` to `3.3:1`.
     - *Right-Column Compact Teaser (beside Abstract)*: Space-saving 2025–2026 hit (`D4RT` CVPR26 Best, `HESCAPE`). Abstract in left column, crisp `3.25 in` square-ish visual teaser in right column — saves ~0.35 pages!
     - *2025–2026 Hero + Quantitative Proof Fusion*: Fuse a high-impact visual render in the center with a **compact Polar Radar plot** + **horizontal bar chart** on the flanks (`Depth Anything 3`). Delivers qualitative *and* quantitative SOTA proof before the reader finishes Page 1!
  2. **Chrome Restraint**: Use neutral light gray (`#F4F5F7`) card backgrounds and thin `#E5E7EB` top title strips so photographic/3D/segmentation outputs carry 100% of visual color saturation.
  3. **Zoom-In Inset Callout Standard** (*Mip-Splatting*): Mark 1–2 small ROIs on the full image with crisp **`2.0–2.4 pt` high-contrast Red (`#DC2626`) and Blue (`#2563EB`) squares**, link via thin dashed leader lines to enlarged crops placed neatly below or beside, and annotate exact failure artifacts with short 1–3 word callouts + thin arrows.
- **Repo Assets**: `assets/reference_crops/01_teasers/*`, `assets/vector_elements/frame_zoom_inset_callout.svg`, `conference_figure_kit.draw_zoom_inset()`.

---

### Style 2: `Modular-Pastel-Pipeline`（低饱和语义模块化架构流派）
- **Best For**: **Figure 2 / Figure 3 Method & System Architecture Diagrams** across CVPR, NeurIPS, ICLR, AAAI, KDD.
- **Benchmarks**: *UniAD* (CVPR23 Best), *ControlNet* (ICCV23 Marr), *ReconVLA* (AAAI26 Outst.), *GxVAEs* (AAAI24 Outst.), *CAT* (KDD24 Best), *BioX-Bridge* (ICLR26 Oral).
- **Anatomy & Recipes**:
  1. **Horizontal Left-to-Right Flow with Vertical Dashed Phase Dividers** (*UniAD*): Partition multi-stage systems into 3–4 named stages (`Backbone | Perception | Prediction | Planning`) via subtle `#94A3B8` vertical dashed lines and bottom/top stage labels.
  2. **Semantic Morandi Pastel Modules (ZERO Neon, ZERO 3D Drop Shadows)**:
     - Fill saturation stays low (`6%–18%`), paired with a slightly deeper `1.0–1.5 pt` matching stroke and dark slate `#1E293B` bold text:
       - Encoder / Vision / Input: `#DCE9F8` (border `#4A7BB7`)
       - Core Transformer / Fusion: `#EAE3F7` (border `#7A63A8`)
       - Decoder / Output / Spatial Head: `#DCF2E9` (border `#3D9978`)
       - Auxiliary / Prompt / Condition: `#FDE8D7` (border `#D97B3E`)
       - Loss / Target / Alert: `#FCE2E4` (border `#C95B67`)
  3. **Modern 2024–2026 Universal Iconography & Explicit Legend Box** (*ReconVLA*, *BioX-Bridge*, *GxVAEs*):
     - Always mark pretrained frozen weights with a **Blue Snowflake** (`icon_frozen_snowflake.svg`) and trainable adapters/modules with an **Orange Fire** (`icon_trainable_fire.svg`).
     - Distinguish **Forward / Inference** (solid dark arrow `#1E293B`) vs. **Training-Only / Gradient / Loss** (dashed red or amber arrow `#DC2626`).
     - Place a clean **framed Legend Box** in the bottom-right corner explaining icons, line styles, and token color swatches so the diagram is 100% self-decoding.
  4. **Query / Tensor Primitives**: Represent circulating latent queries as small circular badges (`Q_A`, `Q_M`) and multi-channel feature maps as clean isometric 3D cubes (`block_3d_tensor_cube.svg`) rather than flat generic rectangles.
- **Repo Assets**: `assets/reference_crops/03_system_architectures/*`, `assets/vector_elements/*`, `conference_figure_kit.draw_module_box()`, `draw_stage_divider()`, `draw_legend_box()`.

---

### Style 3: `Paradigm-Contrast-Minimal`（双栏机理对照与数学直觉流派）
- **Best For**: NeurIPS / ICLR / ICML **Conceptual Figure 1**, **Theory Visualization**, and **Pseudocode Boxes**.
- **Benchmarks**: *DPO* (NeurIPS23 RU), *AlphaEdit* (ICLR25 Outst.), *Polyhedral Theory* (ICLR26 Oral), *WatermarkLLMs* (ICML23 Outst.), *BioX-Bridge* (ICLR26 Oral).
- **Anatomy & Recipes**:
  1. **Warm/Complex vs. Cool/Clean Split Panel** (*DPO*, *AlphaEdit*):
     - Left panel (Prior Paradigm): tinted soft lavender/rose (`#F3ECF8` / `#FCE2E4`), showing multi-stage complexity, drift, or failure text callout (`Forgetting! Collapse!`).
     - Right panel (Ours): tinted cool ice-blue (`#E4F1FA`), showing the clean 1-step unified objective or geometric constraint (`Null-space projection P`).
  2. **Paired `minipage` Dual-Figure Layout (Single-Column ICLR/NeurIPS Secret Weapon)** (*AlphaEdit*): Place `Figure 1` (Mechanism, `0.48\textwidth`) side-by-side with `Figure 2` (Radar/Summary Benchmark, `0.48\textwidth`) on page 2 to pack both intuition and headline numbers into half a page!
  3. **Make Abstract Theory Visual in 4 Progressive Panels** (*ICLR26 Polyhedral Theory*): `3D Function Surface -> 2D Partition -> Topology Graph -> Empirical Histogram`. Never leave a theory paper with 6 pages of walls of equations!
  4. **Crisp `Algorithm 1` Box** (*WatermarkLLMs*): Three-line `booktabs`-style top/mid/bottom rules, bold `Input:` / `for` / `end for`, 4–10 crisp numbered mathematical lines inside a single column (`3.25 in`).
- **Repo Assets**: `assets/reference_crops/02_paradigm_comparison/*`, `06_math_theory_and_algorithms/*`, `assets/vector_elements/diagram_paradigm_shift_template.svg`.

---

### Style 4: `Quantitative-Scaling-Grid`（高密度定量规律与前沿曲线流派）
- **Best For**: **Experimental Results, Scaling Laws, Ablations & Master SOTA Tables** across NeurIPS, ICML, ICLR, KDD.
- **Benchmarks**: *1000-Layer Self-Supervised RL* (NeurIPS25 Best), *The Flexibility Trap* (ICML26 Outst.), *AgentGym-RL* (ICLR26 Oral), *SCOPE* (KDD26 Student), *EDM Table 1* (NeurIPS22 Outst.).
- **Anatomy & Recipes**:
  1. **Despined Editorial Axes**: Always remove top and right spines (`axes.spines.top/right = False`), use subtle horizontal dashed gridlines (`#E2E8F0`, `alpha=0.7`), and embed `±` shaded confidence bands (`alpha=0.18`).
  2. **Small Multiples with Single Shared Bottom Legend** (*1000-Layer RL*): When showing 6–12 environments/datasets, use a tight `2×5` or `2×4` grid with a **single horizontal legend centered below the entire grid** — NEVER repeat legends inside each subplot! Map continuous hyperparameters (e.g., depth `4→64`, compute, sparsity) onto a **monotonic sequential color ramp** (`#C6DBEF → #084594`).
  3. **28% Curve + 70% Grouped Bar Hybrid (`figure*`)** (*The Flexibility Trap*): Pair an overall trend/scaling curve on the left with a multi-benchmark grouped bar chart on the right; print **exact numeric values above every bar** and highlight `Ours` in **high-contrast warm coral/orange (`#E86F1A`)** against muted cool steel-blue baselines (`#3E74AA`, `#9FB9D3`).
  4. **Log-Scale Cost–Quality Pareto Frontier** (*AgentGym-RL*, *SCOPE*): X-axis = log parameters / FLOPs / latency / cost; Y-axis = accuracy / Dice / ARI; mark `Ours` with a **filled star (`*`)** sitting cleanly above a **dashed Pareto frontier envelope** separating open/efficient methods from heavy baselines.
  5. **Master Tables (`booktabs` Golden Standard)** (*EDM Table 1*):
     - **ZERO vertical rules** (`|`). Use `\toprule`, `\midrule`, `\bottomrule` only.
     - Group rows by bold horizontal section headers; highlight `Ours` row/column with subtle `#F1F5F9` (`\rowcolor{gray!10}`); **bold** best, `\underline{underline}` second-best; report `mean ± std` when multi-seed; place concise footnotes right below `\bottomrule`.
- **Repo Assets**: `assets/reference_crops/04_scaling_and_quantitative_plots/*`, `07_master_tables/*`, `conference_figure_kit.make_small_multiples()`, `plot_curve_plus_bars()`, `plot_pareto_frontier()`.

---

### Style 5: `Bio-Spatial-Scientific`（AI4Science / 空间组学 / 医学影像交叉流派）
- **Best For**: **MICCAI, CVPR Bio/Med, NeurIPS Datasets/AI4Science, AAAI Bio, ICLR BioMed** (directly optimized for **cell segmentation, spatial transcriptomics, histopathology & 3D medical imaging**!).
- **Benchmarks**: *HEXST* (Spatial Transcriptomics 2026), *HESCAPE* (Histology+Gene Contrastive 2025), *BioCLIP* (CVPR24 Student), *MOVEBENCH* (NeurIPS26 Best), *M3D-NCA* (MICCAI23 Impact Best), *LearningSegFromRadiologyReports* (MICCAI25 RU).
- **Anatomy & Recipes**:
  1. **Dual-Modality Semantic Split** (*HESCAPE*, *HEXST*): Consistently encode **Molecular / Gene Expression** in warm amber/gold (`#F2B866`) and **Histology / Tissue Morphology / Imaging** in cool steel blue (`#8CB8F2`), fusing into purple/teal joint latents (`#9E8AC2` / `#4A9A8E`).
  2. **Real Tissue + Geometry + Architecture Fusion** (*HEXST*, *M3D-NCA*): Anchor abstract networks to real biological data — show actual H&E / fluorescence / CT slice on the left with **physical scale bar (`µm` / `mm`)** -> hexagonal spot / cell boundary overlay (`badge_hexagon_spatial_grid.svg`) -> clean vector encoder/transformer stages -> zoomed attention or cell-mask comparison on the right!
  3. **Hierarchical Taxonomy / Cohort Ribbons** (*BioCLIP*, *MOVEBENCH*): Encode biological hierarchies (Species/Tissue/Cell-type levels) as contiguous horizontal pastel ribbons rather than unreadable dendrograms; use bold uppercase `A–F` panel badges for large dataset overview figures.
  4. **Conference vs. Nature Journal Discipline**: Unlike dense full-page *Nature Methods* artboards (`OmiCLIP`), conference Bio-AI figures MUST remain instantly readable inside a `4.80 in` (MICCAI) or `6.875 in` (CVPR) frame — cap each figure at **≤ 4–6 panels** and strip decorative BioRender clutter.
- **Repo Assets**: `assets/reference_crops/05_ai4science_bio_spatial/*`, `03_system_architectures/Bibo_HEXST_*`, `MICCAI2023_M3D_NCA_*`, `assets/vector_elements/badge_hexagon_spatial_grid.svg`.

---

### Style 6: `Tight-Budget-Compact`（极限篇幅高信息密度流派）
- **Best For**: **AAAI (7 pages), MICCAI (8 pages), KDD (8 pages review), ICML (8 pages review)**.
- **Benchmarks**: *ReconVLA* (AAAI26), *GxVAEs* (AAAI24), *RoCoSDF* (MICCAI24 Best), *LearningSegFromRadiologyReports* (MICCAI25 RU), *CAT* (KDD24 Best).
- **Anatomy & Recipes**:
  1. **Zero Wasted White Space**: Prefer compact aspect ratios (`W:H ≈ 2.2:1` to `2.8:1` for `figure*`; `1.2:1` to `1.5:1` for single-column `figure`).
  2. **High-Compression Tables**:
     - Use a **6-row `✓` Paradigm Capability Matrix** (*MICCAI25 RadSeg Table 1*) to replace two paragraphs of verbose related-work contrast.
     - Use a **compact single-column `Summary of Notations` table** (*KDD24 CAT Table 1*) when equations exceed 8 symbols.
  3. **Tight Captions**: Keep captions to **35–48 words** (2–3 crisp sentences) and never duplicate experimental prose verbatim inside captions.
- **Repo Assets**: `assets/reference_crops/07_master_tables/MICCAI2025_RadSeg_*`, `KDD2024_CAT_*`, `01_teasers/CVPR2026_D4RT_*`.

---

## 2. Anti-Patterns Checklist (Instant Visual Rejection Triggers)

| Anti-Pattern | Why Reviewers Dislike It | Style-Locked Fix |
| :--- | :--- | :--- |
| Heavy black-bordered PPT rectangles stuffed with 4-line text | Looks amateurish and obscures data flow | Switch to **Style 2** pastel rounded cards + ≤ 3-word titles + crisp icons |
| Repeating the exact same 6-item legend inside 8 subplots | Wastes 25% of plot area and clutters curves | Switch to **Style 4** Small Multiples with 1 shared bottom legend |
| Default Matplotlib neon blue/orange/green + full box spines + 4pt shrunk ticks | Signals rushed last-minute plotting | Use `conference_figure_kit.apply_conference_rcparams()` at exact 1:1 venue width |
| Vertical lines (`|`) everywhere in LaTeX tables + unhighlighted `Ours` row | Violates `booktabs` editorial standard; hard to scan | Strip all vertical lines, add `\rowcolor{gray!10}` on `Ours`, bold best + underline 2nd |
| Qualitative comparison grids without zoom-in boxes or arrows | Differences between methods are invisible at 100% zoom | Apply **Style 1** red/blue zoom-in inset callouts + concise artifact labels |
| Architecture diagram with ambiguous frozen vs. trainable modules or train vs. test paths | Triggers reviewer confusion about training leakage/cost | Add **Style 2** Snowflake/Fire icons + solid/dashed arrows + explicit Legend box |
