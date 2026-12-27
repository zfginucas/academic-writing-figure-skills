---
name: nature-scientific-figures
description: >-
  Designs and renders publication-grade 300 DPI multi-panel scientific figures (Nature, Cell, Science,
  Nature Methods, Nature Communications, Genome Biology) at true 183 mm (7.2 in) print width using
  pure black-and-white CNS structural skeletons paired with unified multi-color data encoding,
  flat vector geometry, real histology/spatial panels, and optional flat 2D sprites. Empirically
  calibrated from N = 212 top-journal papers and 262 visually audited plates, with 68 curated
  reference crops (incl. 10 Cell Graphical Abstracts) and 12 reusable journal SVG primitives.
  Works across Antigravity (AGY), Claude Code, and Codex. Use whenever planning, creating,
  upgrading, or auditing multi-panel paper figures, conceptual schematics, spatial/imaging overlays,
  rainclouds, Funkyheatmaps, or high-DPI PDF+PNG assets (论文插图绘制、顶刊组图排版、Nature/Cell风格科研图).
---

# *Nature* / *Cell* / *Science* Print-Edition Scientific Figure Design (`nature-scientific-figures`)

Build compact, print-ready 300 DPI multi-panel scientific figures indistinguishable from published *Nature*, *Cell*, *Science*, *Nature Methods*, or *Genome Biology* plates — with **zero PPT text-box flowcharts, zero pastel card clutter, zero bloated poster canvases, and zero internal version numbers**.

---

## 1. Eight Non-Negotiable CNS Aesthetic & Structural Laws

1. **Blueprint-First & Strict Figure-to-Figure Narrative Progression**:
   - **Never** start coding figures ad hoc. First read the full manuscript + inventory all real visual data on disk, lock a strict logical progression across figures (`Fig. 1 What/How → Fig. 2 Why it works [theory + controlled spatial proof] → Fig. 3 Generalization [multi-platform/species] → Fig. 4 Causality & Robustness [ablation + K/hyperparam] → Fig. 5 Scalability & Fidelity [streaming + parity + mega-scale ROI] → Fig. 6 Orthogonal Biology Discovery`), and verify zero cross-chapter spoilers before writing plotting code.
   - See [references/cns_figure_playbook.md](./references/cns_figure_playbook.md) for the complete 1-page panel-planning template.
2. **True Double-Column Physical Print Width (`7.2 in` / `183 mm`) & Compact Density**:
   - Design full-width multi-panel figures natively at **exact print scale `figsize=(7.2, 5.2..8.2)` inches** (`3.5 in` / `89 mm` for single-column) — NEVER bloated `12–14 in` poster canvases that look loose and sparse when shrunk onto a printed page.
   - Lock typography at true print sizes (`5.0–6.6 pt` regular `#000000` sans-serif; `9.0–9.2 pt` bold `#000000` panel letters) and use crisp, tight 2–4 mm gutters (`J003`, `J014`, `J034`).
3. **Pure Black-and-White Structural Skeleton + Unified Rich Multi-Color Data**:
   - **Chrome / Skeleton = 100% Pure Black `#000000` on Pure White `#FFFFFF`**: All axes spines (`0.6 pt`), ticks, tick labels, axis labels, panel letters, schematic arrows, dashed ROI zoom lines, and anatomical line contours stay pure black. Disable background grids (`axes.grid = False`), use **zero tinted rounded background cards (`draw_soft_card`)**, **zero flowchart text boxes**, **zero rounded `bbox` callout bubbles**, and **zero framed legends (`frameon=False`)**. Never wash titles, borders, or chrome in a single pet "brand color" (e.g., all-teal dashboards).
   - **Data Encoding = Vivid, Harmonious Multi-Color**: Assign every compared method ONE canonical, colorblind-conscious color in `figure_kit.METHOD_PALETTE` and hold it invariant across Figs. 2–6; pair with rich spatial domain palettes (`SPATIAL_PAL`) and authentic continuous colormaps (`RdBu_r`, `viridis`, `YlGnBu`, `magma_r`, `PuBu`).
4. **Zero Long PPT Panel Titles (Captions Belong in the Manuscript)**:
   - Top-left carries ONLY the venue-locked bold `#000000` panel letter (`a, b, c` for *Nature*/*NM*/*NC*/*GB*; `A, B, C` for *Cell*/*Science*) plus at most a **1–3 word monochrome locator** (`DLPFC 151507`, `Theorem 1`, `Pareto frontier`).
   - Move every takeaway sentence, sample count, and statistical explanation into the manuscript Figure Legend.
5. **~45%–60% Real Non-Statistical Visual Anchors on EVERY Main Figure**:
   - Never isolate real images in Fig. 1 and let Figs. 2–5 degrade into monotonous statistical chart walls. Every figure — including Theory (`Fig. 2`), Benchmarking (`Fig. 3`), Ablations (`Fig. 4`), and Scalability (`Fig. 5`) — must pair diverse quantitative charts (rainclouds, split violins, Funkyheatmaps, slopegraphs, forest plots, dot-plots, empirical null KDEs) with real visual proofs (H&E overlays, adversarial perturbation spatial comparisons, multi-species tissue galleries, exact-vs-streaming dual maps, high-resolution ROI zooms, cross-boundary physical distance profiles).
6. **Flat Vector Geometry & Monochrome Anatomical Line Art Over 3D Watercolor Clipart**:
   - Draw method schematics, chunked streaming matrices, gene-excision masks, cell interfaces, and anatomical cross-sections directly as crisp flat vectors or monochrome contours (`J003`, `J014`, `J021`, `J023`, `J034`).
   - **Never** generate 3D shaded/watercolor icons for engineering or abstract metaphors (GPUs, padlocks, glass bowls). Use clean flat 2D text-free AI sprites ONLY sparingly when complex organic anatomy genuinely cannot be drawn cleanly as flat vector geometry ([references/hybrid_illustration_pipeline.md](./references/hybrid_illustration_pipeline.md)).
7. **Zero Internal Version Numbers or Dev-Log Leakage**:
   - Never print internal engineering tags (`v4`, `v5`, `Prune -> v5`, `archival v4`, `lean v5`, `round3`, `candidate`) on any figure, table, or caption. Name the final proposed method cleanly (`Weickert-ATMS`) and name any extended/ablation variant by its scientific difference (`Weickert-ATMS+` or `Unpruned (+KME/SW2)`).
8. **True Vector Export + ISO-32000 PDF Preflight + Mandatory High-Resolution L0–L3 Visual QA**:
   - Embed TrueType fonts (`pdf.fonttype = 42`, `ps.fonttype = 42`), keep all text vector (`rasterized=True` only on >10k-point scatter clouds), use Matplotlib-safe mathtext (`\leq`, `\mathrm{...}`, never raw underscores or `\text{}`), and export both `.pdf` and 300 DPI `.png` via `save_dual(..., sanitize_pdf=True)`.
   - **ISO-32000 PDF Compatibility Gate (Prevents Blank `imshow` Boxes in Acrobat/WPS/PDF.js)**: Matplotlib's PDF backend writes low-cardinality `imshow` images (2–4 unique colors, e.g., binary masks or $2\times 2$ heatmaps) using `/Indexed` + `/BitsPerComponent 1/2` + PNG `/Predictor 10` *without* `/BitsPerComponent` inside `/DecodeParms`. MuPDF silently hides this spec violation, whereas Ghostscript, Adobe Acrobat, WPS, Preview, and PDF.js drop those panels as **blank white boxes**! Always run `figure_kit.sanitize_pdf_images()` on every exported figure PDF AND run Ghostscript strict preflight (`gs`/`rungs -dNOPAUSE -dBATCH -sDEVICE=nullpage manuscript.pdf`) confirming **zero** image errors/warnings and visually verifying Ghostscript-rendered figure pages!
   - Visually inspect **100% of rendered PNGs at high resolution** — catching BOTH micro-layout flaws (overlaps, stretched ellipses, unframed ROIs) AND physical/content errors (e.g., an ROI box accidentally straddling a blank gap between two tissue pieces, or wrong platform counts).

---

## 2. Standard Production Pipeline

1. **Audit Manuscript & Disk Data → Lock 6-Figure Blueprint**:
   - Consult [references/cns_figure_playbook.md](./references/cns_figure_playbook.md), [references/journal_figure_styles_and_anatomy.md](./references/journal_figure_styles_and_anatomy.md) (`N = 212` venue budgets & `a/A` case), and [assets/reference_crops/README.md](./assets/reference_crops/README.md) (`68` masthead-free crops).
   - Map every figure (`≤ 9` panels per plate, strict row-major Z-order, zero Page-1 Fig. 1) at **`7.2 in` physical width** with asymmetric panel silhouettes and ~45–60% non-statistical visual proof. Confirm the panel-by-panel plan before writing rendering code.
2. **Compose Directly From Frozen Raw JSON / NPZ Data Using `figure_kit.py`**:
   - Never hard-code stale summary numbers; load verbatim from frozen JSON/NPZ artifacts.
   - Use CNS print-edition helpers from [scripts/figure_kit.py](./scripts/figure_kit.py) (`apply_cns_rcparams`, `METHOD_PALETTE`, `SPATIAL_PAL`, `cns_panel_letter`, `add_scale_bar`, `draw_zoom_lines`, `add_true_circle`, `draw_raincloud_h`, `draw_raincloud_v`, `draw_split_violin`, `align_labels_hungarian`, `save_dual`) and craft rules in [references/matplotlib_craft_patterns.md](./references/matplotlib_craft_patterns.md).
   - Reuse the **12 modular journal SVG primitives** in [assets/vector_elements/README.md](./assets/vector_elements/README.md) when building vector schematics.
3. **Two-Pass High-Resolution Visual Audit Loop**:
   - Verify **0 Matplotlib warnings** (glyphs, mathtext, tight layout).
   - Inspect every rendered `.png` at `high` resolution across L0 (pixel collisions, stretched Funkyheatmap circles, colorbar spacing), L1 (exact data parity, ROI framing inside dense tissue, no `v4/v5` tags), and L2–L3 (monochrome skeleton restraint, balanced multi-color data, visual density).
   - Polish every spotted defect in one surgical pass and re-inspect all edited PNGs before integrating into LaTeX.

---

## 3. Pre-Delivery CNS Figure Checklist

- [ ] **Blueprint & Narrative Progression**: Every figure plays a distinct sequential role (`What/How → Why → Generalization → Causality/Robustness → Scalability/Fidelity → Biology`) with zero premature cross-chapter spoilers.
- [ ] **True Print Width & Compactness**: Built natively at `7.2 in` (`183 mm`) double-column width (`3.5 in` single-column), `5.0–6.6 pt` pure `#000000` body text, `9.0 pt` bold `#000000` venue-locked panel letters (`a,b,c` vs `A,B,C`), tight 2–4 mm gutters.
- [ ] **Zero PPT / Template Clutter**: Zero long sentence panel titles (only `≤ 3`-word locators), zero tinted background cards, zero flowchart text boxes, zero rounded callout bubbles, zero background gridlines, zero framed legends (`frameon=False`), zero single-color chrome wash.
- [ ] **Rich Multi-Color Data & Non-Statistical Balance**: Unified `METHOD_PALETTE` across all benchmark plates; ~45–60% real spatial/H&E/physical/flat-vector visual anchors on every main figure; zero 3D watercolor clipart icons for hardware/abstract concepts.
- [ ] **Zero Version Tags & Exact Numeric Parity**: Zero internal dev tags (`v4`, `v5`, `round3`) anywhere; all numbers, platform counts, and method names match frozen JSONs and manuscript tables verbatim.
- [ ] **Spellcheck, Typography & Physical Units**: Italicized gene symbols/stats (`*VEGFA*`, `*P*`, `*n*`), `\leq`/`\mathrm{}` mathtext (zero raw underscores or missing `□` glyphs), exact geometric circles on Funkyheatmaps, physical `µm`/`mm` scale bars, and dense-tissue-centered ROIs verified at high resolution.
- [ ] **Dual Export, ISO-32000 PDF Preflight & 100% Visual Audit**: Both vector `.pdf` (sanitized via `sanitize_pdf_images()` so zero `/Indexed` sub-8-bit `/Predictor 10` streams remain; `rasterized=True` on >10k scatter clouds) and 300 DPI `.png` exported, compiled manuscript verified with **zero Ghostscript errors/warnings** (`nullpage` preflight + Ghostscript page render), and visually audited at high resolution with zero defects.
