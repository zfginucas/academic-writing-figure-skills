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
