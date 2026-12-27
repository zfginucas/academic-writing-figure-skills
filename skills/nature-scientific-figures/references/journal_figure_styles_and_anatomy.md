# Top-Journal Editorial Figure Styles, Panel Anatomy & Visual Upgrade Spec (*Nature* / *Cell* / *Science* / *Nature Methods* / *NC* / *GB*)

> **Empirical Grounding**: Synthesized from **N = 212** top-tier journal articles (`journal_cards.jsonl` & `journal_phase2_stats.json`) and a visual contact-sheet audit of **262** extracted figure tiles across **30** contact sheets (`journal_visual_audits.jsonl`), yielding **115** kept publisher-typeset exemplars (43.9% keep rate: **61** score-5, **54** score-4; **147** rejected at score 1–3).
>
> **Integration Scope**: Strictly incremental upgrade to `academic-writing-figure-skills/skills/nature-scientific-figures/` (`SKILL.md`, `references/visual_aesthetic_system.md`, `references/hybrid_illustration_pipeline.md`, `references/matplotlib_craft_patterns.md`, and `scripts/figure_kit.py`). Preserves all existing `figure_kit.py` APIs and `PALETTE` keys while generalizing from *Nature*-only defaults to a venue-calibrated multi-journal visual system.

---

## 1. Comparative Editorial Visual Anatomy Across Top Journal Families (N = 212)

Unlike AI/CV conferences (where 75–100% of CVPR/ICCV award papers place a Page-1 teaser above the Abstract and cap papers at 8–9 pages), **published top journals have a 0.0% Page-1 Fig. 1 rate** (overall corpus `0.5%`, solely from 1 preprint in T5). Top journals reserve Page 1 for title, abstract, and opening narrative, placing **Fig. 1 on Pages 2–4** as a multi-panel anchor plate, and **virtually eliminate main-text tables** (`median 0.0`, IQR `0–1`; even *Nature* median is `1.0 (0–1)` while *Cell*, *Science*, *Nature Methods*, *Nature Communications*, and *Genome Biology* all have median `0.0`), replacing tabular numbers with visual scorecards, dot-plots, heatmaps, and OncoPrints.

### 1.1 Main vs. Extended Data / SI Figure Budgets & Editorial Architecture

| Venue Family (Corpus *n*) | Total Pages Med (IQR) | Main Figs Med (IQR) [Card] | Extended Data Figs (Det) | Supp. Figs Mentioned (Det) | Combined ED+SI Est (Card) | Results Pillars Med (IQR) | Dominant Panel Label Case | Kept Crop Aspect Ratio W:H Med (Range) | Signature Page & Plate Architecture |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| ***Nature*** (*n* = 31) | 25.0 (22–33) | **5.0 (4–5)** [5.0] | **9.0 (5–10)** | 1.0 (0–7) | **10.0 (7–15)** | 4.0 (4–5) | **lowercase `a, b, c`** | 1.07 (0.75–2.06) | Compact 4–5 hero main plates backed by ~9–10 bundled Extended Data figures; wide Fig. 1 banners (`1.4–1.6`) + full-page Fig. 2 quantitative grids (`0.76–0.86`). |
| ***Cell*** (*n* = 15) | **36.0 (30–46)** | **7.0 (5–7)** [7.0] | 0.0 (0–0) | 0.0 (0–0)* | 0.0 (0–4)* | **7.0 (6–7)** | **UPPERCASE `A, B, C`** | 0.99 (0.79–1.35) | Strict 1:1 seven-pillar-to-seven-figure cadence (`9/15` have exactly 7 main figures); dedicated full-page portrait/square plates with long captions often placed on facing/following pages; STAR Methods + separate `Figures S1–S7` PDF; Graphical Abstract visible in `13.3%` (2/15) of PDFs. |
| ***Science*** (*n* = 8) | 25.0 (19–54) | **4.5 (4–6)** [4.5] | 0.0 (0–0) | 0.0 (0–0)* | 0.0 (0–0)* | 4.5 (4–6) | **UPPERCASE `A, B, C`** | 0.79 (0.79–1.44)† | Tightest main-figure budget (`3/8` have 4 figs, `3/8` have 6); 3-column journal grid; fine dashed-border conceptual cards with ultra-light editorial typography; auxiliary figures live in separate Supplementary Materials PDF. |
| ***Nature Methods*** (*n* = 33) | 24.0 (20–32) | **5.0 (4–6)** [5.0] | **3.0 (0–8)** | **5.0 (0–12)** | **11.0 (7–15)** | 4.0 (3–5) | **lowercase `a, b, c`** | 0.85 (0.75–1.33) | Highest auxiliary figure load (`ED+SI = 11.0`, IQR `7–15`); mode is 6 main figures (`13/33`); tall full-page Fig. 1 plates (`AR ≈ 0.75–1.11`) fusing architecture + downstream task grid + real tissue/benchmark proof. |
| ***Nature Communications*** (*n* = 37) | 16.0 (13–19) | **5.0 (5–6)** [6.0] | 0.0 (0–0) | **9.0 (5–15)** | **9.0 (5–15)** | 5.0 (4–6) | **lowercase preferred** (`13` lower vs `8` upper) | 1.06 (0.75–1.70) | No Extended Data format — all auxiliary proof moves to Supplementary Figs (`median 9.0`, IQR `5–15`); main-figure ceiling is flexible (up to 8–9 figs); strong emphasis on end-to-end visual methodology & clinical/cohort funnels. |
| ***Genome Biology*** (*n* = 11) | 25.0 (23–32) | **6.0 (5–6)** [6.0] | 0.0 (0–0) | 0.0 (0–0)* | 0.0 (0–0)* | 5.0 (4–5) | **author-mixed** (`2` lower vs `2` upper) | 1.10 (0.95–1.24) | Longer inline main text (`18.0` pages, IQR `15–27`) with 5–6 multi-tier computational/benchmark main figures; auxiliary figures hosted externally as *Additional file 1* (not counted inside main PDF). |
| *Other CNS Flagship Subjournals* (*n* = 31) | 27.0 (21–35) | 5.0 (0–6) [5.0] | 0.0 (0–6) | 3.0 (0–13) | 8.0 (3–17) | 5.0 (3–6) | **Nature sub: lower; Cell sub: UPPER** | 0.98 (0.75–1.47) | Mirrors parent press: *Nature Biotechnology/Genetics/Medicine/Cell Biology/Neuroscience* use lowercase `a–z` + Extended Data; *Cancer Cell / Developmental Cell* use UPPERCASE `A–Z` + full-page resource plates. |
| *All Journals Overall* (*N* = 212) | 24.0 (17–33) | **5.0 (4–6)** [5.0] | 0.0 (0–5) | 0.0 (0–9) | 6.5 (0–14) | 5.0 (3–5) | Venue-locked | — | Main tables median `0.0 (0–1)`; orthogonal validation `67.0%`; open code/data `82.5%`; statistical test reporting `67.5%`. |

*\*Note on auxiliary figure reporting: Cell, Science, and Genome Biology publish supplemental figures in separate external PDFs (`Supplemental Information`, `Supplementary Materials`, `Additional file 1`), whereas Nature and Nature Methods bundle `Extended Data` figures directly inside the main PDF (`Nature` median `9.0`, `Nature Methods` median `3.0` ED + `5.0` SI mentions = `11.0` combined).*
*†Science visual subset has n = 3 kept exemplars (`J046_p3_fig1`, `J046_p4_fig2`, `J049_p2_fig1`); treat Science aspect-ratio range as indicative rather than asymptotic.*

### 1.2 Tier-Level Structural Gradient (`by_tier`, N = 212)

- **T1 CNS Main (`n = 49`)**: Compact main text + high wet-lab/clinical orthogonal weight (`57.1%` wet-lab/clinical, `71.4%` orthogonal validation, lowest explicit ablation `16.3%` and scalability `8.2%`), median `5.0` main figures + `5.0 (0–9)` Extended Data figures (`7.0` combined ED+SI). Visual storytelling leads with biological discovery, paradigm shifts, and full-organism/clinical atlases.
- **T2 CNS Flagship Subjournals (`n = 72`)**: Methodological depth + highest combined auxiliary load (`8.5`, IQR `0–16` ED+SI figs; `22.2%` ablation, `22.2%` scalability). Figures balance crisp algorithmic mechanisms with multi-platform benchmarking.
- **T3 Comprehensive & Bioinfo Flagships — NC / SA / GB (`n = 50`)**: Slightly higher main-figure count (`6.0`, IQR `5–6` card), highest orthogonal validation (`78.0%`) and explicit ablation (`32.0%`), with `7.0 (0–15)` SI figures replacing Extended Data.
- **T4/T5 Preprints (`n = 41`)**: Much longer raw PDFs (`31–34` pages median) and high ablation/scalability (`31.6–45.5%`), but lack final publisher figure pagination/ED separation (`ED = 0.0`, `SI = 0.0–0.5`).

---

## 2. Empirical Figure 1 Archetypes (N = 212)

Across all 212 papers, **`method_workflow_plus_overview`** dominates at **64.2% (136/212)**, followed by **`biological_problem_plus_atlas`** (**10.8%, 23/212**), **`other`** (**10.4%, 22/212**), **`paradigm_plus_headline_results`** (**7.1%, 15/212**), **`mechanism_schematic`** (**5.2%, 11/212**), and **`benchmark_summary`** (**2.4%, 5/212**). However, **Fig. 1 expectations diverge sharply by venue family**:

| Venue Family | `method_workflow_plus_overview` | `biological_problem_plus_atlas` | `paradigm_plus_headline_results` | `mechanism_schematic` | `benchmark_summary` | `other` | Editorial Takeaway for Authors |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| ***Nature*** (*n* = 31) | **20 (64.5%)** | 4 (12.9%) | 2 (6.5%) | 1 (3.2%) | 0 (0.0%) | 4 (12.9%) | Prefer **Before/After Paradigm Contrast** (`J021`, `J034`) or **Architecture + Scale Hero Strip** (`J023`, `J025`). |
| ***Cell*** (*n* = 15) | **5 (33.3%)** | **5 (33.3%)** | 1 (6.7%) | 1 (6.7%) | 0 (0.0%) | 3 (20.0%) | Co-equal dominance of **Resource/Cohort Atlas** (`J002`, `J014`, `J050`) and **Workflow + Discovery Closure** (`J006`, `J008`). |
| ***Science*** (*n* = 8) | **2 (25.0%)** | **2 (25.0%)** | **2 (25.0%)** | 1 (12.5%) | 0 (0.0%) | 1 (12.5%) | Balanced conceptual clarity: pair **cutaway biological hierarchy** directly with a **clean headline quantitative plot** (`J046`). |
| ***Nature Methods*** (*n* = 33) | **24 (72.7%)** | 0 (0.0%) | 2 (6.1%) | 1 (3.0%) | **3 (9.1%)** | 3 (9.1%) | Almost mandatory **Method Architecture + Downstream Task Grid + Real Data Proof** (`J082`, `J083`, `J086`, `J087`, `J098`). |
| ***Nature Communications*** (*n* = 37) | **28 (75.7%)** | 5 (13.5%) | 0 (0.0%) | 0 (0.0%) | 2 (5.4%) | 2 (5.4%) | High clarity **End-to-End Pipeline + Visual Loss / Multiscale Proof / Clinical Funnel** (`J140`, `J151`, `J141`). |
| ***Genome Biology*** (*n* = 11) | **8 (72.7%)** | 1 (9.1%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 2 (18.2%) | **Pipeline with Explicit Funnel Counts + Inline Benchmark/Validation** (`J124`, `J127`). |
| *Nature Reviews / Trends* (*n* = 10) | 3 (30.0%) | 0 (0.0%) | 2 (20.0%) | **5 (50.0%)** | 0 (0.0%) | 0 (0.0%) | Boxless illustrated mechanisms, radial hub-and-spoke assays, and multi-lane timelines (`J111`, `J114`, `J115`, `J120`). |

### Five Proven High-Aesthetic Fig. 1 Structural Recipes (Distilled from 61 Score-5 Exemplars)

1. **Before/After Paradigm Split** (*Nature* `J021`, `J034`): Top track (`25–35%` height) in desaturated stone/slate gray with explicit failure symbols (`×`, `≉`); bottom track (`65–75%`) in crisp editorial color showing the proposed unified mechanism (`≈`) and real micro-data thumbnails.
2. **Architecture Top + Real Atlas/Proof Strip Bottom** (*Nature* `J023`, *Nature Methods* `J082`, `J098`, *Nature Comms* `J151`): Top `55–65%` delivers a zero-box flat-vector architecture (or iterative visual filmstrip as in *Proseg* `J083`); bottom `35–45%` immediately anchors credibility with a shared-axis `1×4` UMAP atlas, `11`-method microscopy strip, or real tissue map.
3. **Full-Stack Resource Plate (Workflow + Cohort Metadata + Multi-Tier Atlas)** (*Cell* `J002`, `J014`, *Cancer Cell* `J050`): Row 1 = 3-stage study workflow banner; Row 2 = cohort composition donut/stacked bars or OncoPrint; Row 3 = multi-level UMAP drilldown or multi-modal validation matrix.
4. **Formula-Free Visual Loss / Mathematical Intuition Diagram** (*Nature Genetics* `J066`, *Nature Comms* `J151`, *Nature* `J025`): Replace opaque equations and prose boxes with **2D geometric/micro-cartoon cards** (e.g., 4 tiny cell-shape/size/overlap/purity cards in `J151`; radial Gaussian halo + Gabor kernels + 1D→2D lifting in `J066`; 2D row/column attention arrows in `J025`).
5. **Multiscale Tapered Zoom-Cone Anchor** (*Science* `J046`, *Nature Comms* `J140`): Place a dark-field or H&E tissue slice on the left and project 2–4 translucent tapered zoom cones (`500 µm → 50 µm → 5 µm`) into single-cell feature cards or software modules on the right — achieving immediate biological grounding without heavy boxes.

---

## 3. Top Empirical Panel Idioms & Anti-Monotony Extension (N = 212)

From `ALL_JOURNALS.llm_cards.top_panel_idioms`, the ten most frequently used visual idioms across top-journal papers are:

| Rank | Empirical Idiom Tag | Papers (*N* = 212) | Share (%) | Strongest Venue Families | Incremental Upgrade to `visual_aesthetic_system.md` |
| :---: | :--- | :---: | :---: | :--- | :--- |
| 1 | `workflow_schematic` | **168** | **79.2%** | Universal (GB 100%, NC 89%, NM 88%, Sci 75%, Cell 67%, Nat 65%) | Add **Visual Loss Cards** (`J151`), **Before/After Paradigm Rails** (`J021`), **Iterative Filmstrips** (`J083`), and **3D Isometric Modality Stacks** (`J043`, `J093`). |
| 2 | `spatial_tissue_map` | **77** | **36.3%** | NM (61%), GB (64%), NC (41%), CNS Sub (39%) | Pair with **5-tier Resolution Waterfalls** (`J094`), **Bin-vs-Single-Cell Mirror Banners** (`J053`), **Tapered Zoom Cones** (`J140`), and **3D Transparent Embryo/Organ Holograms** (`J006`). |
| 3 | `umap_embedding` | **42** | **19.8%** | Nat (16%), NM (18%), NC (22%), GB (27%), Sci (25%) | Always **strip box spines**, use **1 shared corner `UMAP1/UMAP2` axis glyph** (`J023`), direct-label clusters or use **peripheral radial leader callouts** (`J002`, 47 lines) instead of 42-row legends (`J099`). |
| 4 | `microscopy_roi_zoom` | **37** | **17.5%** | NM (24%), NC (24%), GB (27%), Sci (25%), Nat (13%) | Enforce **nested multi-scale cascades** (`100 µm → 10 µm → 1 µm` in `J012`; `5 mm → 200 µm` in `J072`), **channel-color-matched text labels**, and **mandatory `µm`/`mm` scale bars** on every image. |
| 5 | `violin_or_box` | **32** | **15.1%** | CNS Sub (29%), NM (24%), Nat (13%), NC (11%) | Upgrade to **asymmetric split half-violins** (`Original` vs `Others`, `J079`), **box+jitter with inline means** (`J053`), or **mini geometric region insets** (`J103` TAD 2×2 badge). |
| 6 | `heatmap_clustered` | **29** | **13.7%** | CNS Sub (26%), Cell (20%), NC (19%), Nat (13%) | Dock **Sankey flows directly to heatmap rows** (`J018`), pair **dual-polarity separate colorbars** (`J018`: green down / amber up), or cap clinical metadata tracks at `≤ 5` spaced bands (`J050`). |
| 7 | `scaling_curve` | **19** | **9.0%** | Preprints (26%), NC (14%), NM (9%), Sci (13%) | Add **hatched stacked-area TB/cell scaling** (`J021`), **explicit hardware threshold hairlines** (`120 GB`, `2 h` in `J079`), and **2×2 log-log runtime + VRAM panels** (`J083`). |
| 8 | `roc_pr_curve` | **15** | **7.1%** | CNS Sub (16%), NC (8%), Nat (6%), NM (6%) | Pair with **distance-binned auPRC bars embedding positive/negative `n` rows beneath the x-axis** (`J103`). |
| 9 | `kaplan_meier_survival` | **12** | **5.7%** | Cell (13%), CNS Sub (10%), Nat (6%), NM (6%), NC (5%) | Anchor clinical trajectories alongside **representative patient explainability strips** (`J158`: CT + ROI + activation map + diverging score). |
| 10 | `benchmark_scorecard` & `dotplot` | **11 + 5** | **7.5%** | NM (`J086`), NC (`J156`), Nat (`J021`), Dev Cell (`J053`) | Adopt **Funkyheatmap / scIB scorecards** (monochrome blue rank bars/bubbles + Top-3 inverted white numbers + 45° rotated headers) and **diagonalized marker dot-plots** (`J053`). |

---

## 4. Verified Hex Palette Tokens by Venue Family (Harmonized with `figure_kit.py`)

> [!IMPORTANT]
> **Critical CNS Restraint Rule (v2.1 Audit Correction)**: The pastel `surface_*` hex tokens extracted below reflect occasional publisher-typeset conceptual bands in review articles (`Nature Reviews`, `Cell` Graphical Abstracts). **For primary research figures, DO NOT wrap Matplotlib subplots in tinted rounded pastel cards (`draw_soft_card`) or wash axes/titles/chrome in a single theme color.** Keep the structural skeleton **100% pure `#000000` black on `#FFFFFF` pure white** (zero grids, zero text boxes, `frameon=False` legends) and reserve unified, vivid multi-color palettes (`figure_kit.METHOD_PALETTE` & `SPATIAL_PAL`) strictly for encoding **data** (see `visual_aesthetic_system.md` & `cns_figure_playbook.md`).

### 4.1 Critical Audit Warning: The Crimson Masthead Artifact (`#C81818` / `#C80818` / `#C81828`)

In raw pixel-quantized `top_hex_palettes_by_venue_family`, saturated reds (`#C81818`, `#C80818`, `#C81828`) appear among top tokens for *Nature Biotechnology* (`J057`, `J059`) and *Nature Methods* (`J102`, `J103`). Visual verification proves these hexes originate **almost exclusively from the journal page's top crimson `ARTICLE` masthead banner**, NOT from figure interiors! When masthead banners are excluded, **all top journal families converge on low-saturation, print-safe editorial pastel surfaces (`8–20%` saturation) paired with disciplined cool-vs-warm semantic accents**.

### 4.2 Empirically Verified Venue-Family Color Tokens

Every hex below is directly verified in `visual_summary.top_hex_palettes_by_venue_family` and `kept_exemplars[*].dominant_hex_palette`:

| Venue Family | Verified Pastel Card / Surface Fills | Verified Chromatic Semantic Accents | Dark-Field Imaging / High-Contrast Anchors | Chromatic Signature & Visual Psychology |
| :--- | :--- | :--- | :--- | :--- |
| ***Nature*** (*n* = 19 kept) | Ice Blue `#D8E8F8`, Steel Tint `#C8D8E8`, Mist `#D8E8E8`, Warm Sand `#F8E8D8`, Stone `#E8E8D8`, Blush `#F8E8E8` | Editorial Steel `#5888B8`, Slate Blue `#6898B8`, Sky `#78A8C8`, Terracotta `#C86858` / `#C85848`, Sage `#789888`, Plum Accent `#B82878` | Deep Plum `#480848`, Deep Indigo `#180838` | **Cool-vs-Warm Semantic Polarity**: Ice/steel blues own models & healthy/sensitive arms; terracotta/coral own resistance/perturbation/test targets; desaturated stone gray (`#E8E8D8`) explicitly encodes deprecated "Prior Paradigm" (`J018`, `J021`, `J023`, `J025`). |
| ***Cell*** (*n* = 12 kept) | Pale Rose `#E8D8D8` / `#E8C8C8`, Ice Cyan `#E8F8F8` / `#C8E8F8`, Mist Blue `#D8E8F8`, Soft Sage `#C8D8B8`, Ivory `#F8E8D8` | Authoritative Steel `#4878A8`, Muted Periwinkle `#8888B8` / `#9898B8`, Cyan Highlight `#A8E8F8`, Deep Mauve `#583858` | Midnight Fluorescence `#181838`, `#282858`, `#080848`, Deep Burgundy `#380808` | **Monochrome Anchor + Dark-Field Drama**: Monochrome steel-blue hierarchies (`#4878A8 → #D8E8F8`, `J002`) or crisp dark-indigo fluorescence plates (`#181838`, `J003`, `J012`) juxtaposed against translucent neutral-gray rounded cards (`J006`, `J014`). |
| ***Science*** (*n* = 3 kept) | Soft Peach `#F8D8C8`, Coral Tint `#F8C8C8`, Powder Blue `#B8D8E8`, Pale Lavender `#F8E8F8`, Mist Gray `#C8C8D8` | Soft Coral `#E8A8A8`, Botanical Sage `#98B898` / `#A8C8A8` / `#88A898`, Regal Purple `#682878` / `#582878` | Deep Violet `#482878` | **Airy Botanical Pastel + Ultra-Fine Dashed Cards**: Peach/powder-blue conceptual cutaways (`J046` Fig. 1) and sage-green/lavender multi-organelle spatial plates (`J046` Fig. 2); deep violet-to-gold sequential heatmaps (`J049`). |
| ***Nature Methods*** (*n* = 21 kept) | Ice Blue `#D8E8F8` (`11` hits!), Steel Wash `#C8D8E8` (`8`), Warm Ivory `#F8E8D8` (`6`), Powder Cyan `#B8D8E8` (`4`), Pale Sage `#C8E8E8` | Deep Cyan `#1898B8` / `#0878B8`, Editorial Teal `#48A888` / `#5898A8`, Morandi Lavender `#8878A8` / `#9888A8`, Steel `#7898B8`, Warm Apricot `#F8C8A8`, Magenta Highlight `#E85888`, Gold `#D8C868` | Deep Aubergine DAPI `#480858` | **Strict Qualitative-vs-Quantitative Color Separation**: Rich categorical palettes stay confined to tissue/UMAP panels while quantitative scorecards collapse to a **single calm monochrome steel-blue ramp** (`#C8D8E8 → #98B8C8 → #16335A`, `J086`); consistent modality color locking across `a–e`. |
| ***Nature Communications*** (*n* = 25 kept) | Steel Tint `#C8D8E8` (`11`), Ice Blue `#D8E8F8` (`11`), Sky Wash `#B8D8E8` (`6`), Warm Peach `#F8E8D8` (`5`), Rose Tint `#F8D8D8` (`5`), Cream `#F8E8C8` | Ocean Blue `#286888` / `#285888`, Slate Teal `#688888` / `#789898`, Dusty Rose `#C88888`, Lavender `#9888B8`, Amber Ochre `#F8D8B8` | Deep Indigo `#181848` / `#281858`, Forest Dark-Field `#184828` / `#082828` | **Cross-Panel Color Binding & Dual-Track Focus**: Cool blue-gray for pre-processing/control vs warm peach-amber for focal output (`J140`); high-contrast dark-field microscopy (`#184828`, `#181848`, `J133`, `J151`) paired with ultra-clean flat pastel cards (`J136`, `J152`). |
| ***Genome Biology*** (*n* = 4 kept) | Warm Ivory `#F8E8D8` (`2`), Sand `#D8C8B8`, Soft Peach `#F8D8C8`, Blush `#F8C8E8` | Warm Olive/Taupe `#988868` / `#887868`, Coral Orange `#F88878`, Warm Gold `#F8B868`, Soft Lavender `#A8A8C8` | Dark Olive Fluorescence `#383818` / `#282818` | **Warmer Bioinformatics & Pipeline Palette**: Ivory/sand stage cards paired with warm caramel/coral step headers (`J124`, `J127`) and dark-olive MERFISH microscopy (`J123`). |
| ***Nature Reviews / Trends*** (*n* = 7 kept) | Ice Blue `#D8E8F8` (`4`), Rose Wash `#F8E8E8`, Soft Sand `#D8C8B8`, Sage Wash `#C8E8C8`, Lilac `#E8C8D8` | Sky Blue `#88C8E8` / `#78B8D8`, Mist Slate `#8898A8`, Sage `#A8C8A8`, Cinnamon Rose `#D8B8B8` | Crisp Monochrome Grayscale (for microscopy strips `J111`) | **Boxless Magazine Illustration Aesthetic**: Replaces hard black card borders with translucent pastel pill backings (`J111`), fine hairline dividers (`J114`), and generous negative space (`J115`, `J116`). |

### 4.3 Seamless Harmonization with Existing `figure_kit.py`

Notice that the existing `figure_kit.PALETTE` (`blue=#4874A6`, `teal=#4A9A8E`, `ochre=#D48850`, `lav=#7A69A6`, `rose=#CC6668`, `ink=#1E293B`) **already sits directly inside the empirical centroid of Nature / Cell / Nature Methods chromatic accents!** To upgrade `figure_kit.py` incrementally without breaking any existing script, add a non-breaking `VENUE_PALETTES` dict and `SURFACE_TINTS` companion dictionary:

```python
# Live in scripts/figure_kit.py (backward-compatible venue profiles)
VENUE_PROFILES = {
    "nature": {
        "panel_case": "lower",  # a, b, c
        "surface_cool": "#D8E8F8", "surface_neutral": "#E8E8D8", "surface_warm": "#F8E8D8",
        "accent_primary": "#5888B8", "accent_secondary": "#789888", "accent_warm": "#C86858",
        "accent_highlight": "#B82878", "darkfield": "#180838",
    },
    "cell": {
        "panel_case": "upper",  # A, B, C
        "surface_cool": "#C8E8F8", "surface_neutral": "#E8D8D8", "surface_warm": "#F8E8D8",
        "accent_primary": "#4878A8", "accent_secondary": "#8888B8", "accent_warm": "#C88888",
        "accent_highlight": "#583858", "darkfield": "#181838",
    },
    "science": {
        "panel_case": "upper",  # A, B, C
        "surface_cool": "#B8D8E8", "surface_neutral": "#F8E8F8", "surface_warm": "#F8D8C8",
        "accent_primary": "#682878", "accent_secondary": "#98B898", "accent_warm": "#E8A8A8",
        "accent_highlight": "#482878", "darkfield": "#181838",
    },
    "nature_methods": {
        "panel_case": "lower",  # a, b, c
        "surface_cool": "#D8E8F8", "surface_neutral": "#C8D8E8", "surface_warm": "#F8E8D8",
        "accent_primary": "#1898B8", "accent_secondary": "#48A888", "accent_warm": "#F8C8A8",
        "accent_highlight": "#8878A8", "darkfield": "#480858",
    },
    "nature_comms": {
        "panel_case": "lower",  # a, b, c (house preferred)
        "surface_cool": "#C8D8E8", "surface_neutral": "#D8E8F8", "surface_warm": "#F8E8D8",
        "accent_primary": "#286888", "accent_secondary": "#688888", "accent_warm": "#C88888",
        "accent_highlight": "#9888B8", "darkfield": "#184828",
    },
    "genome_biology": {
        "panel_case": "lower",  # a, b, c or A, B, C
        "surface_cool": "#D8E8F8", "surface_neutral": "#D8C8B8", "surface_warm": "#F8E8D8",
        "accent_primary": "#988868", "accent_secondary": "#A8A8C8", "accent_warm": "#F88878",
        "accent_highlight": "#F8B868", "darkfield": "#383818",
    },
}
```

---

## 5. Typography, Layout Rhythm & Information Density Laws

Empirical rules distilled from the 61 score-5 exemplars vs. 147 rejected tiles:

1. **Venue-Locked Panel Letter Case (`figure_kit.panel_label` Upgrade)**:
   - *Nature*, *Nature Methods*, *Nature Biotechnology/Genetics/Medicine/Cell Biology/Neuroscience*, *Nature Reviews*: **strict lowercase bold sans-serif (`a`, `b`, `c`)**; use primed sub-labels (`a'`, `c'`, `g''`) only when tightly coupled to a parent panel (*Nature Cell Biology* `J062`).
   - *Cell*, *Cancer Cell*, *Developmental Cell*, *Science*, *Science Advances*, *Science Robotics*, *Trends in Genetics*: **strict UPPERCASE bold sans-serif (`A`, `B`, `C`)**.
   - *Nature Communications* & *Genome Biology*: lowercase preferred for Springer Nature house consistency, **never mix cases within one manuscript**.
2. **Strict Z-Order Reading Flow & Whitespace Symmetry**:
   - Panel labels must progress strictly left-to-right, top-to-bottom (`a → b → c` across rows). Column-first ordering (`d/e` vertically stacked in `J079` or scrambled `a, d, b, c, e` in `J022`) forces reader eye jumps.
   - Avoid lonely bottom-right cavities (`J022`, `J035`); tuck shared legends or micro-summary cards cleanly into unused grid corners (`J086` UMAP 3-column legend nested in the open bottom-right slot).
3. **Hard Ceiling on Panel & Legend Density**:
   - **Sweet spot**: **3–9 panels per full-page figure** (`AR ≈ 0.76–1.15`) or **2–4 panels per wide Fig. 1 banner** (`AR ≈ 1.35–1.65`).
   - **Danger zone (`≥ 16 panels` or `≥ 25 submodules`)**: Full-page `a–p` / `A–S` walls (`J001` 19 panels, `J020` 16 panels, `J040` 16 panels) collapse axis ticks and 27-gene heatmap headers below readable print thresholds (`< 5 pt`) — push secondary replicates and panels to Extended Data / SI!
   - **High-Cardinality Legend Rule (`> 18 classes`)**: Never dump a single vertical 42-row micro-legend beside a UMAP (`J099`). Instead use either:
     - **Direct in-cluster / colored pill labels** (`J050`, `J057`, `J171`), or
     - **Peripheral radial leader-line callouts** ringing the embedding (`J002` cleanly labels 47 cell lines with zero overlap!).
4. **Zero Redundant Chrome & Axis Sharing**:
   - Across `1×4` or `2×5` small multiples (`J023`, `J108`, `J079`), render **one single corner `UMAP1/UMAP2` glyph or shared y-axis** and **one shared bottom horizontal legend** (`J083` lost points for repeating vertical method names under all 12 subplots).
   - Replace heavy black rectangular borders (`J007`, `J018`, `J124`) with **soft borderless tint cards (`#F4F7FA` / `#F8E8D8`)** or **fine `0.7 pt` dashed group containers** (`J046`).
5. **Scientific Typography Discipline**:
   - Always italicize gene symbols (`*CHIT1*`, `*SOX9*`, `*ACTA2*`), species Latin binomials, and statistical variables (`*n*`, `*r*`, `*P*`); keep protein names upright (`CHIT1`, `SOX9`).
   - Embed sample sizes (`n = ...`) directly beneath x-axis tick groups (`J103`) or inside panel subtitles (`J056`) so figures stand self-contained without scanning 300-word captions.
   - Keep **sans-serif** (`Arial`/`Helvetica`) throughout — using Times New Roman inside figures (`J126`) immediately flags amateur/secondary-journal production.

---

## 6. Real Anti-Patterns Caught During the N = 262 Contact-Sheet Audit

### 6.1 Figure-Design Anti-Patterns (Mandatory QA Rejection Rules)

| Anti-Pattern Category | Empirical Hits (N = 262) | Real Audit Evidence (Paper ID & Venue) | Deterministic Fix in `nature-scientific-figures` |
| :--- | :---: | :--- | :--- |
| **1. Panel Overcrowding & Micro-Legends** | **49** | `J001` (*Cell*, 19 panels A–S), `J020`/`J040` (*Nature*, 16 panels a–p; 27 crushed gene names), `J015` (*Cell*, 60 stacked mini-bars), `J099` (*NM*, 42-row 4 pt legend) | Enforce `≤ 9` main panels/plate; move extras to Extended Data/SI; replace 60-track bars with a compact **dual-encoded dot-plot**; replace `> 18`-item legends with **radial callouts** (`J002`) or **2-col grouped legends**. |
| **2. Art-Style Clash & Dated Software Chrome** | **23** | `J020` (*Nature*, photorealistic chalk blackboard inside flat vector fig), `J027` (*Nature*, Wikimedia shaded anatomy raster next to flat timeline), `J028`/`J085` (*Nature*/*NM*, heavy black Emoji robots + mixed OpenAI logos), `J134` (*NC*, 9 identical BioRender monitors), `J005`/`J016`/`J165` (default Prism / flow-cytometry / gray `ggplot2` facet boxes), `J009`/`J018`/`J124` (heavy black textbook grids) | Generate **one cohesive text-free sprite sheet per paper** (`hybrid_illustration_pipeline.md`); apply `figure_kit.apply_nature_rcparams()`; strip `ggplot2` gray facet strips and heavy black table frames. |
| **3. Rainbow/Jet Colormaps & Oversaturated Neon** | **23** | `J085` (*NM*, neon cyan `#08F8F8` pills clashing with slate), `J057` (*NBT*, Jet-like rainbow colorbar), `J036` (*Nature*, rainbow N→C render), `J055` (*NBE*, overlapping semi-transparent radar polygons turning muddy `#988888`), `J123` (*GB*, rainbow Cellpose flow field) | Replace Jet/rainbow with perceptually uniform ramps (`CMAP_BLUE/TEAL/ROSE`, `viridis`, `cividis`, CIELAB cubes); cap fill saturation at `6–20%` for containers; replace overlapping radar polygons with **multi-column lollipop scorecards**. |
| **4. PPT Text-Box & Capsule Walls** | **14** | `J029` (*Nature*, 6-column text-only org chart, zero icons/data, `AR=3.01`), `J016` (*Nature*, full English sentences stuffed inside rounded pills + truncated `...` text boxes), `J026` (*Nature*, dense biography text block in panel b), `J080` (*NM*, 30% prose excerpt card) | Enforce the **2–4 word title + 3–5 word subtitle** ceiling; convert prose rules into **visual micro-diagrams** (loss cards `J151`, matrix icons `J086`, iterative filmstrips `J083`). |
| **5. Non-Z Reading Order, Imbalance & Axis Redundancy** | **8** | `J022` (*Nature*, scrambled `a → d → b → c → e` + empty bottom-right half), `J035` (*Nature*, asymmetric 2-over-1 bar cavity + indistinguishable gray bars), `J083` (*NM*, vertical method names repeated 12 times) | Enforce strict row-major Z-order (`a, b, c...`); share x/y method axes across small multiples; fill asymmetric slots with docked shared legends. |
| **6. Published Typos & Formatting Slips (Even in CNS!)** | **8** | `J038` (*Nature*, `"Saggital"` → `Sagittal`), `J156` (*NC*, `"Useability"` → `Usability`), `J143` (*NC*, `"Normal issue"` → `Normal tissue` + `"1024× 244× 224"` + `"4µm"` WSI scale bar), `J126` (*GB*, `"Joint Learing"` + Times New Roman), `J128` (*GB*, `"thound read pairs"`), `J119` (*STTT*, `"Modle"`), `J169` (*PNAS*, missing space after colon) | Add a mandatory **text-token spellcheck + unit sanity check** (`µm` vs `mm` on WSI!) to the Pre-Delivery Visual QA Checklist before PDF export. |
| **7. Missing Physical Scale Bars & Statistical Misencodings** | **5** | `J026` (*Nature*, grouped bar chart y-axis truncated at `0.3` with zero error bars or individual points), `J123` (*GB*, MERFISH microscopy & ROI zooms missing `µm` scale bars), `J052` (*Cancer Cell*, log HR axis `0.01–100` crushes all `0.23–0.62` whiskers) | Never truncate bar-chart baselines (use dot/slope plots if zooming `[0.3, 1.0]`); always overlay individual replicates or `mean ± SD/SEM`; always call `figure_kit.add_scale_bar()` on every spatial/microscopy axis. |
| **8. Low-Contrast Light Text on White** | **4** | `J012`, `J015` (*Cell*, pale yellow / light green / cyan gene names printed directly on `#FFFFFF`), `J026` (*Nature*, ultra-pale macaron box borders/text) | Never print pastel yellow/lime/cyan ink on white; enforce `WCAG ≥ 4.5:1` dark ink (`#1E293B`) paired with small color swatches/dots beside gene names. |

### 6.2 Reference-Library Extraction Hygiene Lessons (Applied in Live Crop Curation)

During the 262-tile audit, three automated PDF-cropping hazards accounted for nearly all score 1–2 rejections:
1. **Cross-Page Caption Split (`21` tiles, score = 1)**: *Cell*, *Nature Biotechnology*, *Nature Methods*, and *Genome Biology* frequently place a full-page figure plate on Page *N* while its caption ("See figure on next page") lands on Page *N−1* or *N+1* — caption-anchored croppers capture 100% prose with zero graphics (`J004`, `J005`, `J007`, `J013`, `J058`, `J082`, `J125`).
2. **Half-Page Column Prose Bleed (`35` tiles, mostly score = 2)**: Full-width page grabs around single-column figures capture 38–60% adjacent prose (`J004`, `J011`, `J043`, `J055`, `J056`, `J113`, `J154`).
3. **Masthead / Watermark Contamination (`68` tiles)**: Publisher headers (`ARTICLE`, crimson bar `#C81818`), *Science* vertical download watermarks (`Downloaded from science.org`), and long captions contaminate naive hex extraction and aspect ratios. **All 68 live crops in `assets/reference_crops/` (`58` main plates + `10` *Cell* Graphical Abstracts) have been 220 DPI vector-cropped, stripped of crimson mastheads & *Science* watermarks, and visually QA'd.**

---

## 7. Live Library of 12 Reusable Top-Journal SVG Primitives (`assets/vector_elements/`)

All 12 journal editorial SVG primitives are built, XML + PyMuPDF verified, and live in `skills/nature-scientific-figures/assets/vector_elements/` (preview: `00_journal_vector_elements_preview.png`; machine catalog: `elements_manifest.json`), matching `figure_kit.PALETTE` (`#4874A6`, `#4A9A8E`, `#D48850`, `#7A69A6`, `#CC6668`, `#1E293B`, stroke `1.0–1.4 pt`, zero drop shadows, zero CSS `<style>` dependencies):

| ID | Live Filename (`assets/vector_elements/`) | Family | `viewBox` | Editorial Role & Reference Exemplars |
| :-: | :--- | :--- | :-: | :--- |
| `JNL_SVG_01` | `jnl_tissue_slice_roi_frame.svg` | `01_journal_spatial_bio` | `0 0 280 200` | Tissue slice frame with dashed ROI box, translucent tapered zoom cone & `µm` scale bar (`J003`, `J012`, `J046`, `J094`, `J140`). |
| `JNL_SVG_02` | `jnl_multiomics_stack_layers.svg` | `01_journal_spatial_bio` | `0 0 260 220` | Isometric 3D exploded H&E / Spatial RNA / ATAC / Proteome layer stack with vertical alignment pins (`J043`, `J064`, `J089`, `J093`). |
| `JNL_SVG_03` | `jnl_cohort_funnel_diagram.svg` | `01_journal_spatial_bio` | `0 0 320 180` | Clinical/atlas sample-to-cohort attrition & stratification funnel with explicit `n` counts (`J050`, `J052`, `J141`). |
| `JNL_SVG_04` | `jnl_cell_lineage_bifurcation.svg` | `01_journal_spatial_bio` | `0 0 280 180` | Smooth single-cell developmental pseudotime bifurcation trajectory with terminal state badges (`J006`, `J014`, `J053`). |
| `JNL_SVG_05` | `jnl_ligand_receptor_interface.svg` | `01_journal_spatial_bio` | `0 0 260 180` | Sender–receiver cell-membrane ligand–receptor signaling interface with spatial contact gap (`J001`, `J003`, `J050`). |
| `JNL_SVG_06` | `jnl_perturbation_screen_plate.svg` | `01_journal_spatial_bio` | `0 0 260 180` | Multi-well perturbation / drug-dose screening plate grid with hit highlights (`J002`, `J018`, `J020`). |
| `JNL_SVG_07` | `jnl_cell_graphical_abstract_grid.svg` | `02_journal_editorial_stats` | `0 0 240 240` | 1:1 *Cell* / *Cancer Cell* Graphical Abstract 3-band composition grid (`J001`, `J005`, `J050`). |
| `JNL_SVG_08` | `jnl_nature_6panel_gridspec.svg` | `02_journal_editorial_stats` | `0 0 300 240` | Full-page multi-panel composition wire-template (`a–f` / `A–F` Z-order guides, shared legend bay; `J018`, `J046`, `J079`, `J082`). |
| `JNL_SVG_09` | `jnl_significance_bracket_set.svg` | `02_journal_editorial_stats` | `0 0 240 140` | Publication-grade statistical comparison bracket suite (`*`, `**`, `***`, `NS`, exact italic `*P*`; `J036`, `J037`, `J103`, `J124`). |
| `JNL_SVG_10` | `jnl_legend_colorbar_dock.svg` | `02_journal_editorial_stats` | `0 0 280 140` | Docked continuous colorbar + 2-column categorical swatch strip preventing micro-legend sprawl (`J002`, `J086`, `J140`, `J156`). |
| `JNL_SVG_11` | `jnl_benchmark_scorecard_header.svg` | `02_journal_editorial_stats` | `0 0 320 150` | Funkyheatmap / scIB scorecard header with grouped metric pills, 45° column headers & Top-3 rank badges (`J021`, `J086`, `J156`). |
| `JNL_SVG_12` | `jnl_orthogonal_validation_badge.svg` | `02_journal_editorial_stats` | `0 0 280 160` | Computational-to-wet-lab/clinical orthogonal proof connector (ISH, mIF/IHC, Cryo-EM, cohort; `J053`, `J102`, `J135`, `J141`). |

> **Shared Cross-Track Bio & Workflow Primitives**: Six complementary bio-ML & workflow primitives (`bio_dna_sequence_ribbon.svg`, `bio_protein_3d_ribbon_badge.svg`, `bio_cell_expression_matrix.svg`, `bio_wsi_patch_pyramid.svg`, `bio_spatial_niche_graph.svg`, `layout_3stage_horizontal_banner.svg`, `layout_dual_track_train_infer.svg`) are also live in `skills/top-conference-writing-figures/assets/vector_elements/` (`05_ai4science_bio_spatial/` & `06_layout_frames_callouts/`).

---

## 8. Live Asset & Upgrade Map for `nature-scientific-figures/`

| Skill Component | Preserved Core | Live v2 Empirical Upgrade |
| :--- | :--- | :--- |
| `SKILL.md` | 4 Core Aesthetic Laws, Hybrid Sprite+Vector workflow, Pre-Delivery Checklist | Venue-locked panel-case & palette routing (`Nature`/`Cell`/`Science`/`NM`/`NC`/`GB`), asset map to 68 crops + 12 SVGs, plus **spellcheck + physical unit sanity (`µm` vs `mm`)** and **WCAG ink contrast check**. |
| `references/visual_aesthetic_system.md` | Editorial `PALETTE`, core typography floor, 11-row Anti-Monotony Matrix | Venue-calibrated palettes (`VENUE_PROFILES`), panel-case switch (`a` vs `A`), and high-frequency idioms (Funkyheatmap scorecards, tapered zoom cones, radial callout UMAPs, visual loss cards). |
| `scripts/figure_kit.py` | All existing functions (`PALETTE`, `DOM_PAL`, `apply_nature_rcparams`, `crop_sprite_alpha`, `place_sprite`, `panel_label`, `draw_arrow`, `add_scale_bar`, `draw_bezier_ribbon`, `align_labels_hungarian`, `save_dual`) | Added backward-compatible `VENUE_PROFILES`, optional `venue: str = "nature"` on `panel_label()`, `draw_zoom_cone()`, and `draw_significance_bracket()`. |
| `assets/vector_elements/` | — | **12 live journal SVG primitives** (`JNL_SVG_01`–`12`), `elements_manifest.json`, `00_journal_vector_elements_preview.png`, `README.md`. |
| `assets/reference_crops/` | — | **68 masthead/watermark-trimmed 220 DPI crops** across Categories `01`–`05` (58 main plates) + `06_cell_graphical_abstracts` (10 1:1 *Cell* / *Cancer Cell* Graphical Abstracts), `crops_manifest.json`, `00_journal_crops_contact_sheet.png`, `README.md`. |
