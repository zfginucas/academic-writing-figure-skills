# Empirical Benchmarks from 348 Top-Conference Papers (2022–2026)

> Quantitative audit performed via PyMuPDF (`fitz`) over **`N = 348` verified PDFs (`0` parse errors, `2.61 GB` total)** stored in the local corpus (`D:\top_conference_corpus\`):
> - **Curated 50 Official Award Winners** (`curated_50_awards`, 9 venues, 2022–2026: Best Paper, Outstanding Paper, Marr Prize, Best Student Paper, Honorable Mention, Young Scientist Award)
> - **224 Official OpenReview ICLR 2026 Oral PDFs** (`bibo_ICLR2026_Oral`, 14 thematic tracks)
> - **74 Additional Conference & Spatial/RL Papers** (`bibo_OPSD` 55, `bibo_spatial_docs` 13, `bibo_icml` 5, `bibo_coference` 1)

---

## 1. Full Quantitative Audit Table (By Conference & Sub-Corpus)

| Corpus / Venue | N | Layout (1-col : 2-col) | Main Pages (Med) | Total Pages w/ App (Med) | Abstract Words (Med) | Main Figs (Med) | Main Tables (Med) | Page-1 Fig 1 (%) | Avg Caption Words (Med) | Multi-Panel `(a)(b)` Captions (%) | Related Work in Sec 2 (%) | Limitations Sec (%) | Code / Project Link (%) |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **ALL CORPUS** | **348** | 294 : 54 | 10.0 | 26.0 | 186.0 | 5.0 | 3.0 | 26.1% | 46.3 | 18.6% | 65.3% | 66.4% | 76.7% |
| **CURATED 50 AWARDS** | **50** | 24 : 26 | 9.0 | 18.5 | 178.5 | 6.0 | 3.0 | 40.0% | 56.7 | 20.2% | 74.1% | 72.0% | 76.0% |
| **ICLR 2026 ORAL (bibo)** | **224** | 224 : 0 | 10.0 | 30.0 | 187.0 | 5.0 | 3.0 | 25.0% | 44.8 | 19.6% | 63.6% | 66.1% | 78.6% |
| **NeurIPS (Awards)** | 8 | 8 : 0 | 10.0 | 27.5 | 180.0 | 7.0 | 2.0 | 12.5% | 64.0 | 15.7% | 80.0% | **100.0%** | 75.0% |
| **ICML (Awards)** | 6 | 0 : 6 | 8.5 | 21.5 | 174.0 | 7.0 | 4.0 | 66.7% | 50.6 | 25.0% | 25.0% | 50.0% | 66.7% |
| **ICLR (Awards)** | 6 | 6 : 0 | 10.0 | 34.0 | 200.5 | 6.5 | 1.5 | 16.7% | 49.1 | 17.2% | 50.0% | 66.7% | **100.0%** |
| **CVPR (Awards)** | 8 | 0 : 8 | 8.0 | 19.5 | 160.0 | 6.5 | 7.0 | **75.0%** | 58.9 | 14.0% | 66.7% | 87.5% | 75.0% |
| **ICCV (Awards)** | 5 | 0 : 5 | 8.0 | 17.0 | 148.5 | 8.0 | 3.0 | **100.0%** | 67.9 | 16.7% | **100.0%** | 60.0% | **100.0%** |
| **ECCV (Awards)** | 5 | 5 : 0 | 14.0 | 18.0 | 200.0 | 4.0 | 1.0 | 20.0% | 68.0 | 45.5% | **100.0%** | 60.0% | 60.0% |
| **MICCAI (Awards)** | 5 | 5 : 0 | 8.0 | 11.0 | 180.0 | 4.0 | 1.0 | 0.0% | 39.5 | 22.7% | — | 60.0% | 80.0% |
| **AAAI (Awards)** | 4 | 0 : 4 | 7.0 | 9.0 | 169.0 | 4.5 | 5.0 | 50.0% | 45.9 | 12.5% | **100.0%** | 50.0% | 25.0% |
| **KDD (Awards)** | 3 | 0 : 3 | 9.0 | 12.0 | 334.0* | 3.0 | 5.0 | 0.0% | 30.4 | 30.0% | — | **100.0%** | **100.0%** |
| **OPSD / RL (bibo)** | 55 | 39 : 16 | 9.0 | 19.0 | 191.0 | 5.0 | 3.0 | 23.6% | 43.8 | 16.3% | 55.9% | 65.5% | 65.5% |
| **Spatial / Bio AI (bibo)** | 13 | 4 : 9 | 11.0 | 18.0 | 175.0 | 6.0 | 3.0 | 15.4% | 52.3 | 4.4% | **100.0%** | 46.2% | 84.6% |

*\*Note: KDD arXiv versions sometimes bundle CCS Concepts/Keywords inside the Page-1 block before Section 1, inflating raw abstract span count; true KDD abstracts are ~180–230 words.*

---

## 2. Structural & Rigor Signals (N = 348)

| Key Insight | Quantitative Evidence | Actionable Rule for Agents |
| :--- | :--- | :--- |
| **Visual Density Scales With Award Quality** | Curated 50 Award winners carry **6.0 median main figures** (ICCV 8.0, NeurIPS/ICML 7.0, CVPR 6.5) vs. 5.0 overall, with **longer self-contained captions** (56.7 vs. 44.8 words). | Target **5–7 high-signal main figures** (4–5 for tight 7–8p AAAI/MICCAI/KDD) + **2–5 crisp `booktabs` tables**; never skimp on figure captions! |
| **Page-1 Teaser Is Mandatory in Vision & Rising in ML** | **100%** of ICCV winners, **75%** of CVPR winners, **66.7%** of ICML winners, and **25%** of ICLR 2026 Orals put Figure 1 directly on Page 1. | Always include a **Page-1 Figure 1 / Teaser** for CVPR/ICCV/ICML (and strongly consider a compact Page-1 Teaser or Page-2 Paradigm Contrast for NeurIPS/ICLR/AAAI). |
| **Open Science Is Now Default** | **76.7%** of all 348 papers (and **78.6%** of ICLR 2026 Orals, **100%** of ICLR/ICCV/KDD winners) link open code/weights/project pages. | Always plan an anonymized code/artifact repository for review and prominent GitHub/Project link on Page 1 of camera-ready. |
| **Explicit Limitations Are Expected** | **66.4%** overall, **72.0%** of Award winners, **100%** of NeurIPS & KDD winners explicitly discuss Limitations. | Always reserve 1 concise subsection or paragraph for honest, technically grounded Limitations. |
| **Extensive Appendices Back Up Short Main Texts** | Median total PDF length is **30 pages** for ICLR 2026 Orals and **27.5 pages** for NeurIPS winners (20+ pages of proofs, full ablations, prompts & qualitative grids!). | Keep the 8–10p main text razor-sharp and push full proofs, extended per-dataset breakdowns, hyperparameter tables, and extra qualitative grids cleanly into a well-indexed Appendix (`Appendix A–F`). |
| **Venue-Specific Compliance Signals** | **50.9%** of ICLR 2026 Orals include a Reproducibility Statement & **42.0%** Ethics/Impact; **66.7%** of ICML winners have Impact Statements; **60%** of MICCAI winners report `±` variance. | Match the exact compliance idioms of the target venue (never omit ICML Impact Statement, NeurIPS Checklist, or MICCAI `mean ± std`!). |
| **Font & Geometry Consistency** | **10.0 pt** body text across 8 of 9 venues (**9.0 pt** for KDD `acmart`). | Lock `conference_figure_kit.py` base font to `7.5–8.5 pt` at 1:1 venue column width so figure labels harmonize cleanly with 9–10 pt body text. |

---

## 3. Deep Page-by-Page Visual Figure Craft Audit (`N = 60` ICML / OT / SSL / Bio-ML Papers)

To complement the 348-paper structural metadata audit above, we performed a dedicated **direct visual page-image audit of 60 verified top-tier ML PDFs** across 5 focused clusters (`12 × 5 = 60`):
- **Cluster A (12)**: ICML 2023–2025 Outstanding / Oral / Best & Representation Geometry (*Conformal Bayesian Quadrature*, *Token Ordering in Masked Diffusions*, *Score Matching w/ Missing Data*, *CollabLLM*, *Platonic Rep*, *Linear Rep Hypothesis*, *Mamba-2*, *RankMe*, *Consistency Models*, etc.)
- **Cluster B (12)**: Optimal Transport, Flow Matching & Distributional Geometry (*OT-CFM*, *Flow Matching*, *Neural OT*, *Monge Gap*, *Wasserstein Wormhole*, *Low-Rank Sinkhorn*, *Action Matching*, *Rectified Flow*, *UOT-SW*, *CloneOT*, etc.)
- **Cluster C (12)**: SSL, JEPA & Collapse Geometry (*I-JEPA*, *V-JEPA*, *V-JEPA 2*, *LeJEPA*, *SADL*, *$\lambda$-JEPA*, *DINOv2*, *VICReg*, *SimCLR*, *Barlow Twins*, *Alignment & Uniformity on the Hypersphere*, *Brain-JEPA*)
- **Cluster D (12)**: Single-Cell, Trajectory & Bio-ML (*LCL ICML26*, *TrajectoryNet*, *CellOT*, *MIOFlow*, *$[\text{SF}]^2\text{M}$*, *Meta Flow Matching ICLR25*, *LIFT*, *Cell-JEPA*, *CellWorld*, *PerturbJEPA*, *GeoLDM*, *Equivariant Flow Matching*)
- **Cluster E (12)**: Iconic Visual-Craft Top-Conference Masterpieces (*Mamba*, *DiT*, *FlashAttention*, *LoRA*, *VAR*, *Autoguidance*, *Not All LM Features Are Linear*, *Sparse Autoencoders*, *TabPFN*, *Beyond Neural Scaling Laws*, *Equiformer*, *DPO*)

### Quantitative Visual Craft Table (`N = 60` Visually Inspected Papers)

| Visual Craft Metric | All 60 Papers (`N=60`) | ICML Subset (`N=23`) | Award Subset: Oral / Spotlight / Best (`N=18`) | Actionable Rule |
| :--- | :---: | :---: | :---: | :--- |
| **Prose Text-Box Flowchart (`线条文字框`) in Fig 1** | **0 / 60 (0.0%)** | **0 / 23 (0.0%)** | **0 / 18 (0.0%)** | **Hard ban** — never build Fig 1 out of prose-filled boxes |
| **`visual_primitives_only` Fig 1** | **21 / 60 (35.0%)** | **11 / 23 (47.8%)** | **11 / 18 (61.1%)** | Default first choice for ICML/NeurIPS/ICLR theory, OT & SSL |
| **`hybrid_visual_plus_compact_blocks` Fig 1** | **22 / 60 (36.7%)** | **4 / 23 (17.4%)** | **4 / 18 (22.2%)** | Combine real visual primitives with tiny ≤3-word chips |
| **Fig 1 Word Count `≤ 40 words`** | **45 / 60 (75.0%)** | **19 / 23 (82.6%)** | **14 / 18 (77.8%)** (`66.7%` ≤15 words!) | Keep prose in LaTeX caption, math & short tokens inside graphic |
| **Embedded Banner Title Inside Graphic** | 5 / 60 (8.3%) | **1 / 23 (4.3%)** | 1 / 18 (5.6%) | Omit top banner titles inside figure PDFs (`icml2026.sty` rule) |
| **Fig 1 Chromatic Hue Count (Median / ≤4 hues)** | **3.0** (83.3%) | **2.0** (95.7%) | **3.0** (88.9%) | Cap at 2–3 muted accent hues + neutral cool greys |
| **Muted / Mono+Accent / Pastel Palette** | **55 / 60 (91.7%)** | **22 / 23 (95.7%)** | **16 / 18 (88.9%)** | Never use high-saturation 6–8 color rainbow bars |
| **Direct Labels or Frameless Legend** | **34 / 60 (56.7%)** | 11 / 23 (47.8%) | **10 / 18 (55.6%)** | Prefer right-margin direct curve labels or `frameon=False` |
| **Boxed Callout Annotations (`bbox` + arrows)** | **4 / 60 (6.7%)** | 2 / 23 (8.7%) | **1 / 18 (5.6%)** | Ban rounded-box callout bubbles inside plots |
| **Black Borders on Bars (`edgecolor='black'`)** | **4 / 60 (6.7%)** | 2 / 23 (8.7%) | **1 / 18 (5.6%)** | Always render clean borderless bars (`edgecolor='none'`) |
| **Dual Y-Axes in Single Panel** | 5 / 60 (8.3%) | **1 / 23 (4.3%)** | 2 / 18 (11.1%) | Split into shared-y aligned dual columns (`plot_aligned_dual_bars`) |
| **Balanced or Generous Airy Whitespace** | **54 / 60 (90.0%)** | 20 / 23 (87.0%) | **18 / 18 (100.0%)** | Target 25–35% clean white breathing room across panels |

### Top Stealable Geometric Patterns From the 60-Paper Audit
1. **Shaded Unit Hypersphere Contrast** (*Alignment & Uniformity ICML20*, *Linear Rep ICML24*): Contrast collapsed narrow cones vs. uniform dispersion directly on lit $S^{d-1}$ globes (`draw_shaded_hypersphere`).
2. **Borderless Pale-Grey Cards + Cell-with-Nucleus + Bipartite Coupling** (*CloneOT 2026*, *Meta Flow Matching ICLR25*): Group sub-stages on borderless `#F6F7F9` cards without dark outlines, showing cell glyphs and sparse bipartite couplings directly.
3. **Zero-Prose Mathematical Strips** (*Action Matching ICML23*, *LeJEPA 2025*, *Autoguidance NeurIPS24*, *LoRA ICLR22*): Let tensor aspect ratios, density curves, vector fields, and marginal histograms replace entire paragraphs of diagram text.
4. **Despined Editorial Statistical Craft** (*Beyond Neural Scaling Laws NeurIPS22*, *$\lambda$-JEPA 2026*): Pair despined L-axes, direct endpoint curve labeling, translucent replicate points behind bold medians, and aligned side-by-side columns instead of dual y-axes.
