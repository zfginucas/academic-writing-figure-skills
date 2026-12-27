# Visual Aesthetic System & Panel Diversity Matrix (CNS Print-Edition Standard)

Guidelines for crafting compact, high-authority scientific figures indistinguishable from published *Nature*, *Cell*, *Science*, *Nature Methods*, or *Genome Biology* plates.

---

## 1. Two-Layer Color Discipline: Pure Monochrome Skeleton + Unified Multi-Color Data

Real CNS plates look effortlessly sharp because they enforce a strict split between **structural chrome** (100% black & white) and **data encoding** (rich, harmonious, consistent multi-color):

### Layer A — Structural Chrome (100% Pure `#000000` on `#FFFFFF`)
- **Pure Black (`#000000`)**: All axes spines (`0.6 pt`), ticks, tick labels, axis labels, panel letters, schematic arrows, dashed ROI rectangles and zoom connector lines, scale bars, and monochrome anatomical contours.
- **Pure White (`#FFFFFF`)**: Figure and axes backgrounds. Disable background gridlines (`axes.grid = False`), **never** wrap subplots in tinted rounded pastel cards (`draw_soft_card`), **never** draw rounded callout bubbles (`boxstyle="round"`), and **never** draw legend borders (`frameon=False`).
- **Anti-"Brand Theme" Rule**: Never tint titles, panel borders, arrows, and multiple unrelated charts with one pet color (e.g., an all-teal corporate dashboard look).

### Layer B — Unified Multi-Color Data Encoding (`figure_kit.METHOD_PALETTE`)
- **Do NOT collapse all compared baselines into drab grey** when comparing 6–12 methods across figures — readers track methods fastest when each method owns **one consistent, vibrant-yet-refined color across Figs. 2–6**!
- Use neutral greys (`#555555`, `#8C8C8C`, `#CCCCCC`) only for non-method structural references (permutation null distributions, IQR bars, hairline dividers, faint alternating table stripes `#F6F6F6`).

| Role / Slot | Hex | Usage |
| :--- | :--- | :--- |
| Primary Proposed Method | `#1B5E8A` (Deep Royal Blue) | Focal proposed method across all plates |
| Extended / Ablation Variant | `#4A89B8` (Steel Blue) | Extended variant (`Method+`), never labeled `v4`/`v5` |
| Companion / Fast Variant | `#1E9B8A` (Vibrant Teal) | Secondary companion model |
| Comparator 1 (e.g., NichePCA) | `#7B52AB` (Vivid Violet) | Major modern comparator |
| Comparator 2 (e.g., CellCharter) | `#E07B24` (Warm Amber) | Major modern comparator |
| Comparator 3 (e.g., UTAG) | `#2A8C5F` (Forest Emerald) | Major scalable comparator |
| Comparator 4 / Alert / OOM | `#C83E37` (Brick Crimson) | GNN baseline, OOM cliff, collapse curve, Zone 3 pericentral |
| Comparator 5 (e.g., BANKSY) | `#C44E87` (Berry Rose) | Classical/modern baseline |
| Comparator 6 (e.g., STAGATE) | `#C9971A` (Ochre Gold) | GPU GNN baseline |
| Comparator 7 (e.g., SpaGCN) | `#3B82C4` (Cobalt Blue) | Classical baseline / Zone 1 periportal |
| Comparator 8 (e.g., MENDER) | `#4C9CA8` (Slate Cyan) | Neighborhood histogram baseline |
| Comparator 9 (e.g., SCALE) | `#5D6D7E` (Charcoal Slate) | Multiscale baseline |
| Spatial Domains (`SPATIAL_PAL`) | 20-color *Cell*/*Nature* cycle | Hungarian-aligned tissue territories (identical IDs = identical colors!) |
| Continuous Matrices / Expression | `RdBu_r`, `viridis`, `YlGnBu`, `PuBu`, `magma_r` | Expression gradients, zonation, dot-plots, delta heatmaps, depth ramps |

---

## 2. True Print-Width Typography & Layout Physics (`7.2 in` / `183 mm`)

- **Physical Canvas Width**:
  - Double-column full-width figure: **`figsize=(7.2, 5.2..8.2)` inches** (`183 mm`, exact *Nature*/*Cell* print width).
  - Single-column figure: **`figsize=(3.5, 3.0..4.5)` inches** (`89 mm`).
  - Never design on bloated `12–14 in` canvases that turn sparse and illegible when reduced to print width.
- **Typography (`pdf.fonttype = 42`, pure `#000000` ink)**:
  - **Panel Letters**: `9.0–9.2 pt` bold `#000000`, venue-locked (`a, b, c` for *Nature*/*NM*/*NC*/*GB*; `A, B, C` for *Cell*/*Science*), tight top-left in strict row-major Z-order.
  - **Optional Panel Locator**: At most **1–3 words** (`6.0–6.4 pt` regular `#000000`, e.g., `DLPFC 151507`, `Theorem 1`, `Pareto frontier`). **Zero long takeaway sentences inside the figure** — put all explanations in the Figure Legend!
  - **Axis Labels**: `6.2–6.5 pt`; **Tick Labels**: `5.2–5.6 pt`; **Direct Unboxed Labels / Legends**: `4.6–5.4 pt`.
- **Spines & Gutters**: Hide top/right spines on 1D/2D statistical axes (`0.6 pt #000000` bottom/left spines, outward ticks `2.3 pt`); show crisp `0.55–0.65 pt #000000` 4-sided hairlines on framed matrices, dot-plots, and zoomed ROI insets (`ax.axis("on")`). Keep gutters tight (`2–4 mm`) and baselines laser-aligned.

---

## 3. The 45%–60% Real Visual Anchor Rule & Anti-Monotony Idiom Matrix

Never produce a figure (even Theory or Scalability!) made solely of bar/line charts. Target **45%–60% real spatial/imaging/physical/flat-vector proof** alongside **40%–55% diverse quantitative statistics** on every plate:

| Scientific Claim | Weak / Monotonous Chart | High-Impact CNS Visual Idiom |
| :--- | :--- | :--- |
| Method mechanism / Fig. 1 | Box-and-arrow flowchart or 3D watercolor icons | **3-row hero**: flat/shaded cellular mechanism → banded feature matrix, mathematical kernel w/ colorbar, real-data step-by-step progression w/ slim horizontal colorbars & zoomed ROI |
| Theoretical guarantee (e.g., collapse, thin layer, invariance) | Bare line chart alone | **Paired real spatial proof + theory curve**: 1st-order speckle vs. clean recovery map, curved lamina strip, **3× depth-ramp adversarial spatial failure map**, complete factorial $\Delta$ heatmap |
| Multi-platform / multi-species benchmark | Bar-chart wall or 4 redundant ARI plots | **Monochrome-skeleton multi-color Funkyheatmap** (true geometric circles + Top-3 badges) + **multi-color raincloud** + **paired bootstrap forest** + **4-species real tissue/H&E gallery** |
| Causal ablation & parameter / $K$ robustness | Table of ablation numbers | **Compact 2×2 heatmap + single-cell spatial comparison**, diverging LOO lollipop, **flush 7-frame real H&E multi-$K$ filmstrip**, paired vertical raincloud, $\pm 25\%$ dumbbell |
| Scalability & streaming fidelity | Runtime table or pure computer-systems curves | **Zero-box flat vector matrix-slicing diagram**, 2D log–log runtime × RAM landscape w/ cliff shading, GPU VRAM step-down, **real 50K Exact-vs-Streaming dual-tissue visual parity**, **400K high-res ROI zoom**, Pareto frontier |
| Orthogonal / non-circular biology | Uncalibrated marker bar chart | **Flat genomic excision bar** (`95 excised, 0%`) + panoramic tissue + held-out marker ROI + **empirical 200-perm spatial-block null KDE hills vs. observed pulses** + **`viridis` dual-encoded dot-plot** + **cross-boundary L–R forest & physical distance-to-boundary peak profile** + **monochrome anatomical line contour & split half-violins** |
