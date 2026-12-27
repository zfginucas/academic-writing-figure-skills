# CNS Print-Edition Figure Playbook (1-Page End-to-End Execution Protocol)

Use this playbook before starting any new paper's main figures so every figure suite reaches *Nature* / *Cell* / *Genome Biology* publication standard on the **first pass** without detours into PPT cards, single-color washes, or loose poster grids.

---

## Phase 1 — Whole-Manuscript Audit & Blueprint Sign-Off (Before Coding!)

1. **Read the entire manuscript & list every raw data asset on disk**:
   - Verify exact cohort/platform counts directly from frozen manifests (never rely on memory!).
   - Inventory ALL hidden non-statistical visual assets already computed on disk: H&E histology slides, adversarial perturbation predictions (e.g., depth ramp, rotation), multi-species tissues, exact-vs-streaming dual predictions, high-res mega-atlas outputs, empirical permutation null distributions, and cross-boundary physical expression profiles.
2. **Enforce the 6-Step Logical Narrative Chain (Zero Cross-Chapter Spoilers)**:
   - **Fig. 1 (`What & How`)**: Clean 3-row hero architecture (rich cellular/geometric mechanism + mathematical kernel w/ colorbar + real step-by-step data progression w/ slim horizontal colorbars & zoomed ROI). Keep it iconic and uncluttered — do NOT cram unrelated benchmark bar charts into Fig. 1!
   - **Fig. 2 (`Why it works`)**: Pair every theorem/proposition with its **real spatial/physical proof** (50% spatial mechanics + 50% theory curves/matrices). Keep hyperparameter sweeps OUT of Fig. 2 (move to Fig. 4!).
   - **Fig. 3 (`Does it generalize?`)**: Multi-platform/species benchmark scorecard (Funkyheatmap) + raincloud + paired bootstrap + corrected cohort/regime split paired with a **3–4 species/platform real tissue gallery**. Keep streaming VRAM parity OUT of Fig. 3 (move to Fig. 5!).
   - **Fig. 4 (`Are parts needed & robust?`)**: Causal $2\times 2$ factorial + single-cell spatial proof + parsimony pruning & LOO lollipop + **full-width multi-$K$ real tissue filmstrip** + $K\pm 2$ + unknown-$K$ raincloud + $\pm 25\%$ hyperparameter stability.
   - **Fig. 5 (`Does it scale faithfully?`)**: Zero-box flat vector streaming schematic + 2D log–log runtime × RAM landscape + GPU VRAM step-down + **real Exact-vs-Streaming dual-tissue visual parity** + **real mega-scale (e.g., 400K) high-res ROI zoom** + breakdown + 3-axis Pareto frontier.
   - **Fig. 6 (`Does it find real biology?`)**: Flat genomic excision mask + panoramic blind atlases + held-out marker ROIs + **empirical permutation null KDE hills vs. observed pulses** + `viridis` dual-encoded program dot-plot + paracrine cross-boundary forest & **real distance-to-boundary expression peak curve** + monochrome anatomical contour & split half-violins.
3. **Write a crisp ASCII layout + panel table** (layout ratios, visual idiom, real-vs-stat balance) and lock alignment before writing code.

---

## Phase 2 — CNS Print-Edition Style Lock (`7.2 in` / `183 mm`)

- **Canvas**: Native `figsize=(7.2, 5.2..8.2)` inches (`300 DPI`), exported as both vector `.pdf` and `.png`.
- **Skeleton**: `apply_cns_rcparams()` — 100% pure `#000000` spines (`0.6 pt`), ticks, text, arrows, dashed zoom lines, and monochrome anatomical contours on `#FFFFFF` white ground.
- **Forbidden Chrome**: Zero `draw_soft_card` pastel boxes, zero flowchart text rectangles, zero rounded `bbox` callouts, zero gridlines, zero legend boxes (`frameon=False`), zero long sentence panel titles, zero 3D watercolor icons for engineering/abstract concepts, zero internal version numbers (`v4`/`v5`).
- **Data Color**: Unified `figure_kit.METHOD_PALETTE` held invariant across Figs. 2–6 + Hungarian-aligned `SPATIAL_PAL` + authentic continuous colormaps (`RdBu_r`, `viridis`, `YlGnBu`, `PuBu`, `magma_r`).

---

## Phase 3 — Two-Pass High-Resolution L0–L3 Visual & Data QA

Inspect **100% of rendered `.png` files at `high` resolution**:
- **L0 (Micro-Craft)**: Zero text/marker/line/colorbar collisions; true 1:1 circles on Funkyheatmaps; crisp `0.65 pt` black frames around all ROI zooms; laser-aligned titles across horizontal filmstrips.
- **L1 (Scientific & Physical Integrity)**: Every printed metric matches frozen JSONs verbatim; every ROI crop sits inside dense tissue (zero blank gaps/seams); zero `v4`/`v5` tags; exact platform/sample counts.
- **L2–L3 (Editorial Polish)**: ~45–60% real visual anchors per plate; unmistakable monochrome chrome + vibrant multi-color data contrast; compact print-ready rhythm with zero wasted whitespace.
- **L4 (Cross-Engine ISO-32000 PDF Preflight — Anti-Blank-Box Gate)**: Never trust MuPDF alone on compiled LaTeX PDFs! Low-cardinality Matplotlib `imshow` panels (2–4 unique colors) trigger an ISO-32000 PDF violation (`/Indexed` + `/BitsPerComponent 1/2` + `/Predictor 10` without `/DecodeParms /BitsPerComponent`) that MuPDF hides while Adobe Acrobat / WPS / PDF.js / Ghostscript drop as **blank white boxes**. Always sanitize every figure PDF with `figure_kit.sanitize_pdf_images()` (automatic in `save_dual()`) AND verify the compiled manuscript PDF with Ghostscript (`gs`/`rungs -dNOPAUSE -dBATCH -sDEVICE=nullpage manuscript.pdf`) showing **0 image errors/warnings** plus visual check of Ghostscript-rendered figure pages.

Fix every spotted defect in a single surgical pass, re-render, and re-verify at high resolution before promoting into `figures/` and updating LaTeX captions.
