# Visual Aesthetic System & Panel Diversity Matrix (*Nature* / DEVO Standard)

Guidelines for turning raw scientific results into calm, high-authority editorial figures that look natively designed for *Nature Methods*, *Nature Communications*, or *Genome Biology*.

---

## 1. Editorial Pastel Palette (Colorblind-Conscious, Print-Safe)

Avoid saturated default Matplotlib primary colors (`tab:blue`, `red`, `lime`). Use a cohesive desaturated palette where **your proposed method** owns the cool authoritative blues/teals, **strong controls** use muted warm earth/slate tones, and **failure modes / alerts** reserve muted crimson/rose:

| Role | Hex | Usage |
| :--- | :--- | :--- |
| Primary Proposed Method | `#4874A6` (Editorial Blue) | Primary online/proposed arm, highlight stars (`*`) |
| Secondary Proposed / Pass | `#4A9A8E` (Editorial Teal) | Distilled solver, `PASS` consensus, rescued spots |
| Accent / Highlight Metric | `#D48850` (Warm Ochre) | Third arm, GPU baseline, focal highlight |
| Zero-Cost / Verifier Baseline | `#7A69A6` (Muted Lavender) | Selection-only / verifier-only control (`D`) |
| Alert / Failure / Abstain | `#CC6668` (Editorial Rose) | `ABSTAIN`, OOM cliff, rejected iterations, GP-Agent failure |
| General-Purpose / Neutral | `#98A2AE` (Neutral Slate) | Unguided agent start points, neutral baselines |
| Classic Static SOTA | `#8E6E5E` (Warm Umber) | Established static baseline (`v`) |
| Ink / Axis Text | `#1E293B` (Deep Charcoal) | Titles, star edge highlights, primary labels |
| Muted / Grid / Dividers | `#64748B` / `#94A3B8` / `#E2E8F0` | Subtitles, non-anchor dots, subtle hairlines |

---

## 2. Typography & Stroke Hierarchy

- **Font**: `Arial` / `Helvetica` / `DejaVu Sans` (`pdf.fonttype = 42`, `ps.fonttype = 42`).
- **Panel Letters (`a`, `b`, `c` vs. `A`, `B`, `C`)**: Venue-locked bold `11 pt` pure black (`#000000`), placed consistently top-left (`x=-0.06..-0.14`, `y=1.06..1.10` in axes coordinates) in strict row-major Z-order (`figure_kit.panel_label(ax, "a", venue="nature")`):
  - *Nature*, *Nature Methods*, *Nature Biotechnology/Genetics/Medicine/Cell Biology/Neuroscience*, *Nature Communications*, *Nature Reviews*: **lowercase bold (`a, b, c`)**.
  - *Cell*, *Cancer Cell*, *Developmental Cell*, *Science*, *Science Advances*, *Trends*: **UPPERCASE bold (`A, B, C`)**.
  - See [journal_figure_styles_and_anatomy.md](./journal_figure_styles_and_anatomy.md) for empirically verified venue-family surface/accent hex tokens (`figure_kit.VENUE_PROFILES`, stripped of publisher crimson mastheads) and `≤ 9` panel-density limits.
- **Panel Titles**: `7.5–8.2 pt` bold `#1E293B`, left-aligned (`loc="left"`), concise factual takeaway rather than generic `"Comparison of X"`.
- **Axis Labels / Ticks / Annotations**: `7.2 pt` labels, `6.0–6.3 pt` ticks, `5.0–5.8 pt` inline value annotations.
- **Spines**: Always hide top and right spines (`axes.spines.top = False`, `axes.spines.right = False`); thin `0.65 pt` axes lines; clean white backgrounds (`facecolor="white"`).

---

## 3. Anti-Monotony Panel Diversity Matrix

Before plotting, check that **no two adjacent figures repeat the same dominant chart type**. Match each scientific claim to its highest-impact visual idiom:

| Scientific Claim | Weak / Monotonous Chart | High-Impact Editorial Idiom |
| :--- | :--- | :--- |
| Multi-stage workflow / architecture | Dense text boxes with thick borders | **Text-free alpha-matted sprite strip** + thin vector arrows + mini data matrices + real iterative filmstrip |
| Dataset / platform composition | Simple table or pie chart | **Nested concentric donut** (inner: Dev vs. Blind; outer: 12 platforms) ringed by anatomical organ icons |
| Paired before/after or multi-harness gains | Grouped bar chart | **Paired slopegraph** (`GP-Agent → Proposed Agent`) with peer benchmarks as horizontal reference hairlines |
| Multi-metric leaderboard (3–4 metrics) | 4 separate bar charts | **Aligned horizontal multi-column lollipop scorecard** sharing a single method y-axis |
| Spatial / imaging segmentation | Unaligned rainbow scatter plots | **Hungarian-aligned panoramic map + dashed ROI zoom inset** + physical `µm`/`mm` scale bar |
| Method-to-anatomy specialization | Confusion matrix | **Bezier Sankey / bipartite alluvial flow** connecting tissues to AST-verified operators |
| Boundary precision | Single BF1 number | **Signed cross-boundary step profile** (expression vs. signed spot distance to interface) |
| Gene / pathway / L–R recovery | Long gene table | **Dual-encoded dot-plot** (dot size = expression fraction or $-\log_{10}$ magnitude; color = z-score or specificity) |
| Uncertainty calibration / selective prediction | Accuracy bar chart | **2D Risk–Coverage operating frontier** with dashed arrows from unguarded (100% cov) to guarded stars inside a shaded safe zone |
| Scalability vs. GPU hardware limits | Runtime table | **Log–log scaling curve** with shaded `CUDA_OOM` cliff zone, annotated peak GPU VRAM (`GB`), and pure-CPU star marker |
| Clinical sensitivity & donor longitudinal trends | Bar chart of means | **Horizontal equal-$K$ control bar + per-patient lollipop + real spatial overlays + donor REML trajectory & bootstrap forest plot** |
| Multi-metric benchmark ranking (`> 8` methods) | Dense numerical main table | **Funkyheatmap / scIB monochrome-rank scorecard** with grouped metric category pills, 45° headers & Top-3 rank badges (`J086`, `J156`) |
| Multiscale tissue-to-cell hierarchy | Disconnected side-by-side crops | **Translucent tapered zoom-cone cascade** (`figure_kit.draw_zoom_cone()`, `500 µm → 50 µm → 5 µm`) into single-cell feature cards (`J046`, `J140`) |
| High-cardinality embedding (`> 18` classes) | 42-row 4 pt side legend | **Borderless UMAP with 1 corner axis glyph + peripheral radial leader callouts** or direct colored pill labels (`J002`, `J023`) |
| Loss / algorithmic intuition | Equation wall or prose boxes | **Formula-free 2D visual loss micro-cards** or **Before/After stone-gray vs. accent paradigm split rails** (`J021`, `J066`, `J151`) |
