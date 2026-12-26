# Empirical Journal Tier Workload Calibration (`N = 212` Corpus Audit)

> **Status**: Live empirical companion reference for `top-journal-workload-bar` (`N = 212` top-tier journal articles & CNS-caliber preprints).
> **Data Provenance**: Deterministically verified against `journal_phase2_stats.json` (`N = 212` parsed journal PDFs + `212` structured workload cards in `journal_cards.jsonl` + `corpus_metrics.jsonl`; 100% card–metric parity; quartiles follow the pipeline index convention `sorted[n//4]`–`sorted[3*n//4]`).
> **Target Integration**: Strengthens `SKILL.md`, `references/journal_tier_matrix.md`, `references/experimental_evidence_ladder.md`, and `references/stop_loss_and_route_planning.md` with empirically measured medians, IQRs, prevalence rates, archetype-specific bars, and real `paper_id` exemplars.

---

## 0. Corpus Scope & Three Forensic Measurement Caveats

The calibrated corpus comprises **`N = 212` top-tier journal articles and CNS-caliber preprints** across 5 tiers (`T1_CNS主刊` `n = 49`, `T2_CNS旗舰大子刊` `n = 72`, `T3_综合大刊与生信旗舰_NC_SA_GB` `n = 50`, `T4_已录用顶刊预印本` `n = 19`, `T5_顶级机构CNS级前沿预印本` `n = 22`), spanning 7 article archetypes (`194` original research articles + `18` reviews/perspectives) and 10 domains (`spatial_omics` `n = 70`, `wetlab_biology_discovery` `n = 26`, `genomics_protein_fm` `n = 23`, `other` `n = 20`, `ai4science_agent` `n = 17`, `single_cell_foundation` `n = 17`, `pathology_medical_imaging` `n = 17`, `drug_discovery_multiomics` `n = 10`, `ml_theory_or_general_ai` `n = 6`, `neuroscience_bci` `n = 6`).

Before interpreting raw tier averages, **three empirically verified confounds must be accounted for** so authors do not draw inverted conclusions:

1. **Archetype-Mix Confound (Why Table 1B Matters Alongside Table 1A)**:
   - `T2_CNS旗舰大子刊` (`n = 72`) includes **`13` `review_or_perspective` papers** (18.1%: 10 *Nature Reviews* / *Trends* + 2 *Nature Methods* + 1 *Nature Medicine*), which mechanically pull raw T2 `orthogonal_validation_pct` down to `63.9%` and `wetlab_or_clinical_pct` down to `25.0%`. Excluding reviews (`T2 orig`, `n = 59`) raises T2 orthogonal validation to **`78.0%`**, open code to **`94.9%`**, and Extended Data + SI figures to **`11.0 (6–17)`**.
   - `T1_CNS主刊` (`n = 49`) is **`46.9%` `biological_discovery_paper` (`16`) + `resource_atlas_paper` (`7`)**, where algorithmic baseline counts are naturally `0`. Restricting to **Computational Research** (`method_paper` + `foundation_model_paper` + `agent_system_paper` + `benchmark_paper`; `N = 158`) reveals the true apples-to-apples ladder for method/AI papers.
2. **Publisher PDF Packaging Confound (`ED` / `SI` Extraction)**:
   - *Nature*, *Nature Methods*, *Nature Biotechnology*, and *Nature Medicine* embed **Extended Data Figures** inside the published article PDF (`Nature` det ED median `9.0 (5–10)`; `Nature Methods` orig det ED `5.0 (0–10)`).
   - *Cell* (`n = 15`) and *Science* (`n = 8`) host Supplemental Figures in separate PDFs, and *Genome Biology* (`n = 11`, BMC format) labels them `Additional file 1` rather than `Supplementary Fig.`, yielding deterministic `ED = 0.0` / `SI_mentioned = 0.0` even when papers carry extensive supplements (e.g., `J130` BASS in *Genome Biology* contains `34` SI figures). Always consult the card-level combined `ED+SI` estimate alongside venue format norms.
3. **Conservative Digest-Based `baseline_count_est` Floor**:
   - `baseline_count_est` counts baseline algorithms **explicitly named in the structured manuscript digest** (typically headline baselines in Main Figs 1–4 rather than every method in Supplementary Tables). Consequently, `method_paper` shows a conservative median of `2.0 (0–3)` (max `15`, `J124`), whereas `benchmark_paper` explicitly enumerates all evaluated methods (`10.5 (5–18)`, max `28`, `J097`). Read `baseline_count_est` as a **minimum headline-baseline floor**, not an upper ceiling.

---

## 1. Verified Quantitative Tier Ladder (`N = 212`)

### 1.1 Table 1A — Full-Corpus Quantitative Tier Ladder (`journal_phase2_stats.json`, `N = 212`)

All values are medians with IQR `(Q1–Q3)` or corpus percentages (`%`), exact to `journal_phase2_stats.json`.

| Tier (`by_tier`) | N | Total Pages | Main Figs (Det / Card) | ExtData Figs (Det) | Supp Figs Ment. (Det) | Combined ED+SI (Card) | Datasets / Cohorts | Baselines (Est.) | Orthog. Val. | Wet-lab / Clinical | Comp. Ablation (Card / Det) | Scalability / Runtime | Open Code / Pkg (Card / Det) | Explicit Limits | Stat Tests (Det) |
| :--- | ---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | ---: | ---: | :---: | ---: | :---: | ---: | ---: |
| **`T1_CNS主刊`** (*Nature* 29, *Cell* 15, *Science* 5) | 49 | 29.0 (22–38) | 5.0 (4–6) / 5.0 (4–6) | **5.0 (0–9)** | 0.0 (0–1) | 7.0 (0–13) | 2.0 (1–3) | 0.0 (0–1) | 71.4% | **57.1%** | 16.3% / 12.2% | 8.2% | 81.6% / 85.7% | 61.2% | **77.6%** |
| **`T2_CNS旗舰大子刊`** (*Nat Methods* 29, *Nat Med* 7, *Nat Biotech* 6, *Nat Genet* 4, etc. + 13 rev.) | 72 | 23.0 (17–29) | 5.0 (3–6) / 5.0 (4–6) | 0.0 (0–7) | 3.0 (0–12) | **8.5 (0–16)** | 3.0 (1–5) | 1.0 (0–2) | 63.9% | 25.0% | 22.2% / 18.1% | **22.2%** | 83.3% / 83.3% | **70.8%** | 68.1% |
| **`T3_综合大刊与生信旗舰_NC_SA_GB`** (*Nat Comm* 36, *Genome Biol* 10, *Sci Adv* 2, *AM* 1, *PNAS* 1) | 50 | 17.0 (13–23) | **5.5 (5–6)** / 6.0 (5–6) | 0.0 (0–0) | **7.0 (0–14)** | 7.0 (0–15) | 3.0 (2–6) | **2.0 (0–3)** | **78.0%** | 36.0% | 32.0% / 30.0% | 12.0% | 82.0% / 84.0% | 62.0% | 76.0% |
| **`T4_已录用顶刊预印本`** (Preprint versions of accepted *Nat Biotech*/*Nat Methods*/*Science*/*Nature*) | 19 | 31.0 (24–45) | 5.0 (3–5) / 5.0 (3–5) | 0.0 (0–0) | 0.0 (0–1) | 0.0 (0–8) | 3.0 (2–4) | 1.0 (0–2) | 47.4% | 5.3% | 31.6% / 26.3% | 26.3% | 63.2% / 63.2% | 42.1% | 31.6% |
| **`T5_顶级机构CNS级前沿预印本`** (*bioRxiv* CNS-caliber 20, *arXiv* DeepMind/Nature-style 2) | 22 | **34.0 (23–64)** | 5.0 (3–6) / 5.0 (4–6) | 0.0 (0–0) | 0.0 (0–2) | 0.5 (0–6) | 3.0 (2–5) | 1.5 (1–3) | 59.1% | 13.6% | **45.5% / 45.5%** | **45.5%** | **86.4% / 86.4%** | **77.3%** | 54.5% |
| **`ALL_JOURNALS`** | **212** | **24.0 (17–33)** | **5.0 (4–6) / 5.0 (4–6)** | **0.0 (0–5)** | **0.0 (0–9)** | **6.5 (0–14)** | **3.0 (2–5)** | **1.0 (0–2)** | **67.0%** | **32.1%** | **26.4% / 23.1%** | **19.3%** | **81.1% / 82.5%** | **64.6%** | **67.5%** |

### 1.2 Table 1B — Confound-Corrected Stratified Ladder (Original Research `N = 194`, Computational `N = 158`, Method-Only `N = 93`)

Stratifying out reviews/perspectives (`n = 18`) and separating pure computational/method papers exposes the **true tier-separating workload gradients**:

| Stratified Slice & Tier | N | Main Figs (Det) | ED+SI (Card) | Datasets / Cohorts | Baselines (Est.) | Orthog. Val. | Wet-lab / Clinical | Comp. Ablation | Scalability / Runtime | Open Code / Pkg | Stat Tests (Det) |
| :--- | ---: | :---: | :---: | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Original Research (`N = 194`, excl. reviews)** | | | | | | | | | | | |
| `T1_CNS主刊` (orig) | 45 | 5.0 (4–6) | 9.0 (0–13) | 2.0 (1–3) | 1.0 (0–1) | 77.8% | **62.2%** | 17.8% | 8.9% | 86.7% | **84.4%** |
| `T2_CNS旗舰大子刊` (orig) | 59 | 5.0 (3–6) | **11.0 (6–17)** | 3.0 (2–5) | 2.0 (0–3) | 78.0% | 30.5% | 27.1% | **27.1%** | **94.9%** | 79.7% |
| `T3_NC_SA_GB` (orig) | 49 | 6.0 (5–6) | 7.0 (0–15) | 3.0 (2–6) | 2.0 (0–3) | 79.6% | 36.7% | 32.7% | 12.2% | 83.7% | 75.5% |
| **Computational Research (`N = 158`: method + FM + agent + bench)** | | | | | | | | | | | |
| `T1_CNS主刊` (comp) | 22 | 5.0 (4–6) | 10.0 (4–15) | 2.0 (2–3) | 1.0 (1–1) | 77.3% | **50.0%** | 31.8% | 18.2% | **100.0%** | **81.8%** |
| `T2_CNS旗舰大子刊` (comp) | 51 | 5.0 (3–6) | **12.0 (7–17)** | 3.0 (2–5) | 2.0 (0–3) | 74.5% | 21.6% | 31.4% | **31.4%** | **94.1%** | 76.5% |
| `T3_NC_SA_GB` (comp) | 44 | 5.0 (5–6) | 7.0 (0–15) | 4.0 (2–6) | 2.0 (1–3) | 77.3% | 31.8% | 34.1% | 13.6% | 86.4% | 72.7% |
| `T4_已录用顶刊预印本` (comp) | 19 | 5.0 (3–5) | 0.0 (0–8) | 3.0 (2–4) | 1.0 (0–2) | 47.4% | 5.3% | 31.6% | 26.3% | 63.2% | 31.6% |
| `T5_CNS级前沿预印本` (comp) | 22 | 5.0 (3–6) | 0.5 (0–6) | 3.0 (2–5) | 1.5 (1–3) | 59.1% | 13.6% | **45.5%** | **45.5%** | 86.4% | 54.5% |
| **Pure `method_paper` Slice (`N = 93`)** | | | | | | | | | | | |
| `T1_CNS主刊` (method) | 8 | 5.5 (3–6)* | 6.5 (2–17) | 2.0 (2–3) | 1.0 (1–1) | 62.5% | **37.5%** | 0.0% | 25.0% | **100.0%** | — |
| `T2_CNS旗舰大子刊` (method) | 32 | 5.5 (4–6)* | **14.5 (10–20)** | 3.0 (2–5) | 2.0 (0–3) | 75.0% | 21.9% | 25.0% | **40.6%** | **90.6%** | — |
| `T3_NC_SA_GB` (method) | 37 | 6.0 (5–6)* | 6.0 (0–15) | 3.0 (2–5) | 2.0 (1–3) | 81.1% | 29.7% | 29.7% | **8.1%** | 83.8% | — |
| `T4` / `T5` Preprints (method) | 10 / 6 | 4.5 / 4.5* | 3.0 / 1.0 | 3.0 / 3.5 | 0.0 / 2.5 | 50.0% / 66.7% | 0.0% / 0.0% | 20.0% / 50.0% | 10.0% / 50.0% | 60.0% / 83.3% | — |

*\*Method-only Main Figs column shows card-level `main_figure_count` median (IQR).*

> [!IMPORTANT]
> **Key Empirical Discovery #1 — What Actually Separates T3 (*NC/GB*) $\to$ T2 (*Nat Methods/Biotech/Med*) $\to$ T1 (*Nature/Science/Cell*)?**
> 1. **T3 $\to$ T2 (Method/Tool Jump)** is **NOT** driven by piling on more main figures (both sit at 5–6) or more datasets (both median 3–4). It is driven by **(a) Supplemental stress-testing depth**: `method_paper` ED+SI jumps **2.4×** from `6.0 (0–15)` in T3 to **`14.5 (10–20)`** in T2 (*Nature Methods* orig **`13.0 (10–17)`**, *Nature Biotechnology* orig **`18.0 (16–24)`**); **(b) Scalability/runtime breakthroughs**: `method_paper` scalability benchmarking jumps **5.0×** from **`8.1%`** (T3) to **`40.6%`** (T2); and **(c) Production-grade open code**: **`94.1%`** in T2 comp (**`97.4%`** across *Nat Methods + Nat Biotech + Nat Med* orig) vs. `86.4%` in T3 comp.
> 2. **T2 $\to$ T1 (CNS-Main Jump)** is **NOT** driven by adding more baselines (T1 comp baseline median is actually *lower*: `1.0` vs `2.0`). It is driven by **(a) Wet-lab or prospective clinical causal closure**: jumps from **`21.6%`** (T2 comp; `11.1%` in *Nature Methods*) to **`50.0%`** in T1 comp (`62.2%` across all T1 orig); **(b) Paradigm-creating scale or biological discovery** (e.g., 36M–100M cells, 1.3B pathology tiles, de novo synthesized proteins/nanobodies); **(c) `100.0%` open code/data** across T1 computational papers; and **(d) Assertive positive framing** (`5.0 (4–5)` vs. `4.0` in T2/T3).
> 3. **The Preprint-to-Published Peer-Review Delta (`T4/T5` $\to$ `T1–T3`)**: Top-lab preprints (`T5`) already exceed published papers in raw ML engineering (pages `34.0 (23–64)`, ablation `45.5%`, scalability `45.5%`, code `86.4%`), yet trail published journals sharply in **orthogonal validation** (`47.4%–59.1%` vs. `77.8%–79.6%` published orig), **wet-lab/clinical proof** (`5.3%–13.6%` vs. `30.5%–62.2%`), **statistical testing** (`31.6%–54.5%` vs. `75.5%–84.4%`), and **structured Extended Data/SI stress suites** (`0.0–0.5` vs. `7.0–11.0`). Peer review systematically forces biological orthogonality and statistical rigor—not extra pages.

### 1.3 Table 1C — Venue-Family & High-Priority Domain Benchmarks (`by_venue_family` & `by_domain`)

| Venue Family (Exact Published Orig vs. Full Family) | N | Pages | Main Figs | ED / SI (Det) | ED+SI (Card) | Datasets | Baselines | Orthog. Val. | Wet-lab / Clinical | Ablation | Scalability | Open Code | Stat Tests |
| :--- | ---: | :---: | :---: | :---: | :---: | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ***Nature*** (full family, incl. 2 T4) | 31 | 25.0 (22–33) | 5.0 (4–5) | **9.0** / 1.0 | 10.0 (7–15) | 2.0 (1–3) | 1.0 (0–1) | 77.4% | **54.8%** | 29.0% | 12.9% | 83.9% (det 90.3%) | **83.9%** |
| ***Cell*** (all T1) | 15 | **36.0 (30–46)** | **7.0 (5–7)** | 0.0 / 0.0† | 0.0 (0–4)† | 2.0 (1–3) | 0.0 (0–2) | 53.3% | 46.7% | 0.0% | 6.7% | 80.0% | 66.7% |
| ***Science*** (full family, incl. 3 T4) | 8 | 25.0 (19–54) | 4.5 (4–6) | 0.0 / 0.0† | 0.0 (0–0)† | 2.0 (1–3) | 1.0 (0–1) | **87.5%** | **62.5%** | 25.0% | 12.5% | 50.0% | 50.0% |
| ***Nature Methods*** (T2 orig, excl. 2 rev.) | 27 | 24.0 (20–32) | 5.0 (4–6) | **5.0** / **7.0** | **13.0 (10–17)** | **4.0 (3–5)** | **2.0 (0–4)** | **85.2%** | 11.1% | 22.2% | **25.9%** | **96.3%** | 74.1% |
| ***Nature Biotechnology*** (T2 orig) | 6 | 22.0 (18–27) | 5.0 (3–5) | 3.0 / **13.5** | **18.0 (16–24)** | 3.0 (3–4) | 1.5 (1–2) | **83.3%** | 16.7% | 33.3% | **50.0%** | **100.0%** | **83.3%** |
| ***Nature Medicine*** (T2 orig, excl. 1 rev.) | 6 | **40.0 (31–49)** | 1.0 (0–5)‡ | **6.5** / 0.0 | 7.5 (6–8) | 3.5 (1–7) | 2.5 (0–3) | 66.7% | **83.3%** | **66.7%** | 0.0% | **100.0%** | 66.7% |
| ***Nature Communications*** (T3 orig) | 36 | 16.0 (13–19) | 5.5 (5–6) | 0.0 / **9.0** | 9.0 (6–17) | **4.5 (2–6)** | 2.0 (0–3) | 77.8% | 36.1% | 36.1% | 13.9% | **94.4%** (det 100%) | **83.3%** |
| ***Genome Biology*** (T3 orig, excl. 1 rev.) | 9 | 28.0 (24–32) | **6.0 (5–6)** | 0.0 / 0.0† | 0.0 (0–0)† | 3.0 (2–4) | 2.0 (1–2) | 77.8% | 22.2% | 22.2% | 0.0% | 44.4%† | 55.6% |

*†Separate Supplemental PDF (*Cell*, *Science*) or BMC `Additional file` / back-matter convention (*Genome Biology*).*
*‡Some *Nature Medicine* PDFs in the corpus are accepted-manuscript/early-online layouts whose figure blocks appear in Extended Data or unnumbered image pages (`ED = 6.5 (5–8)`).*

**Key Domain-Specific Shifts (`by_domain`, `N = 212`)**:
- **`spatial_omics` (`n = 70`)**: Heavy supplemental & dataset load—ED+SI **`10.0 (2–17)`**, datasets **`4.0 (3–5)`**, orthogonal validation **`71.4%`**, scalability **`22.9%`**, open code **`87.1%`**, while wet-lab/clinical validation is only **`14.3%`**. Within `spatial_omics`, T2 (`n = 28`) separates from T3 (`n = 23`) via ED+SI (**`14.5 (10–20)`** vs. `10.0 (3–18)`), scalability (**`28.6%`** vs. `17.4%`), wet-lab/clinical (**`21.4%`** vs. `8.7%`), and open code (**`92.9%`** vs. `87.0%`).
- **`pathology_medical_imaging` (`n = 17`)**: Clinical proof and ablations are mandatory—wet-lab/clinical **`70.6%`** (**`100%`** in T1!), component ablation **`52.9%`**, open code **`94.1%`**, ED **`5.0 (0–8)`**, ED+SI **`7.0 (5–15)`** (**`16.0 (14–17)`** in T1).
- **`single_cell_foundation` (`n = 17`)**: Scale- and compute-driven—datasets **`4.0 (2–6)`**, baselines **`2.0 (1–2)`**, scalability **`41.2%`**, wet-lab **`0.0%`** (purely computational/atlas-scale validation; T1 `n = 3` hits `ds` median **`100.0 (51–550)`** and ED+SI **`13.0 (12–14)`**).
- **`genomics_protein_fm` (`n = 23`)**: Orthogonal functional/structural calibration (**`78.3%`**) + ablations (**`39.1%`**) + code (**`82.6%`**); wet-lab synthesis (`8.7%` overall) acts as a T1 differentiator (`J039` RFdiffusion, `J188` ESM3/esmGFP).
- **`ai4science_agent` (`n = 17`)**: Highest transparency & ablation scrutiny—explicit limitations **`94.1%`**, open code **`94.1%`**, ablation **`47.1%`**, orthogonal validation **`70.6%`**, scalability **`29.4%`**; wet-lab proof is the razor-sharp T1 separator (**`75.0%`** in T1 vs. `0.0%` in T2/T3!).
- **`drug_discovery_multiomics` (`n = 10`) & `wetlab_biology_discovery` (`n = 26`)**: Wet-lab/clinical validation is non-negotiable (**`70.0%`** and **`92.3%`**), with **`6.0`** main figures and **`80.0%–92.3%`** statistical test reporting.

---

## 2. Archetype-Specific Workload Bars (`N = 194` Original Research + Real Exemplars)

Every paper archetype obeys a distinct workload contract. Never judge a `biological_discovery_paper` by scalability curves or a `benchmark_paper` by wet-lab validation.

### 2.1 Quantitative Comparison Across All 6 Research Archetypes (`by_archetype`)

| Archetype (`by_archetype`) | N | Pages | Main Figs (Det / Card) | ED+SI (Card) | Datasets / Cohorts | Baselines (Est.) | Orthog. Val. | Wet-lab / Clinical | Comp. Ablation | Scalability / Runtime | Open Code / Pkg | Explicit Limits | Stat Tests | Results Pillars |
| :--- | ---: | :---: | :---: | :---: | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| **`method_paper`** | 93 | 23.0 (16–31) | 5.0 (4–6) / 5.0 (4–6) | **9.0 (0–16)** | 3.0 (2–5) | 2.0 (0–3) | 73.1% | 22.6% | 25.8% | 23.7% | 84.9% | 62.4% | 67.7% | 5.0 (3–5) |
| **`foundation_model_paper`** | 43 | 27.0 (22–46) | 5.0 (3–6) / 5.0 (4–6) | 7.0 (0–11) | 3.0 (2–6) | 1.0 (1–2) | 62.8% | 27.9% | **48.8%** | **27.9%** | **90.7%** | 62.8% | 72.1% | 4.0 (3–5) |
| **`biological_discovery_paper`** | 23 | 27.0 (19–40) | 5.0 (4–6) / **6.0 (5–7)** | 7.0 (0–13) | 2.0 (1–3) | 0.0 (0–1) | **91.3%** | **91.3%** | 8.7% | 0.0% | 73.9% | 39.1% | **95.7%** | **6.0 (5–7)** |
| **`agent_system_paper`** | 14 | **30.0 (22–64)** | 5.0 (4–6) / 5.0 (5–6) | 5.5 (0–13) | 3.0 (2–4) | 1.0 (1–2) | **78.6%** | 35.7% | **57.1%** | **35.7%** | **92.9%** | **92.9%** | 50.0% | 4.5 (4–5) |
| **`resource_atlas_paper`** | 13 | 22.0 (17–35) | **6.0 (5–7)** / 6.0 (5–7) | 7.0 (0–10) | 2.0 (2–3) | 0.0 (0–0) | 76.9% | 53.8% | 0.0% | 0.0% | 84.6% | 61.5% | 84.6% | **6.0 (5–7)** |
| **`benchmark_paper`** | 8 | 23.0 (20–33) | 5.0 (4–6) / 5.5 (5–6) | **9.0 (6–17)** | **4.5 (3–50)** | **10.5 (5–18)** | 62.5% | 25.0% | 12.5% | 25.0% | **100.0%** | **100.0%** | 75.0% | 4.5 (4–5) |

*Note: `review_or_perspective` (`n = 18`: 4 T1, 13 T2, 1 T3) is excluded from research workload calibration (`pages = 18.0 (14–23)`, `main_figs = 3.5 (2–5)`, `ED+SI = 0.0`, `ds = 0.0`, `orth = 0.0%`, `lim = 77.8%`).*

---

### 2.2 Archetype 1 — `method_paper` (`n = 93`)

- **Core Workload Bar**: `5–6` dense multi-panel main figures, `9.0 (0–16)` ED+SI figures (rising to **`14.5 (10–20)`** at T2!), `3–5+` cross-platform/multi-tissue cohorts, **`73.1%`** orthogonal validation, **`84.9%`** open code (`90.6%` T2, `100%` T1).
- **Tier Separation**:
  - **T3 (*NC / GB*)**: Clean multi-dataset accuracy + biological validation + ablations (`29.7%`), modest scalability proof (`8.1%`), `6.0 (0–15)` ED+SI.
  - **T2 (*Nat Methods / Nat Biotech / Nat Med*)**: **5× jump in scalability benchmarking (`40.6%`)**, **2.4× deeper ED+SI (`14.5`)**, multi-platform robustness (imaging + sequencing + proteomics), and installable package (`90.6%`).
  - **T1 (*Nature / Science / Cell*)**: Either **field-redefining order-of-magnitude capability** (`J021` 74M cells reference-free search; `J006` 8M-cell 3D embryo hologram) or **direct wet-lab / clinical proof** (`J039` RFdiffusion wet-lab oligomers; `J034` blinded IF + human IgAN kidney; `J046` in vivo metabolic organellomics).

| `paper_id` | Tier | Venue (Year) | Main / ED+SI | Flags (`O/W/A/S/C`)* | Real `data_scale_summary` Benchmark |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **`J021`** | T1 | *Nature* (2026) | 5 / 13 | `O - - S C` | `~74M cells from thousands of experiments across NCBI GEO, SRA, ENA` (malva v1.0.0) |
| **`J039`** | T1 | *Nature* (2023) | 6 / 18 | `O W - - C` | `5 protein design task regimes spanning monomers, symmetric oligomers, functional/symmetric motif scaffolding, and de novo protein binders` (RFdiffusion + wet-lab oligomers) |
| **`J034`** | T1 | *Nature* (2024) | 5 / 9 | `O W - - C` | `Synthetic benchmarks + targeted & whole-transcriptome ST platforms (adult mouse kidney/Imiquimod cohorts, human IgAN kidney, snRNA-seq, IF)` |
| **`J072`** | T2 | *Nature Medicine* (2026) | 6 / 24 | `O W A - C` | `819,000 histopathology tiles from 382 tumor samples (40 biomarkers) + 6 independent NSCLC cohorts totaling 2,298 patients` (HEX/MICA) |
| **`J094`** | T2 | *Nature Methods* (2024) | 6 / 10 | `O - - S C` | `billions of submicron-resolution spatial coordinates across simulation, Seq-Scope (mouse colon), Stereo-seq (whole mouse embryo), Human Breast Cancer, and MERSCOPE (mouse liver)` (FICTURE) |
| **`J066`** | T2 | *Nature Genetics* (2024) | 6 / 20 | `O - - S C` | `Diverse RNA (imaging, sequencing including 12 Visium DLPFC datasets, mouse brain) & protein imaging (human intestine CODEX); scalable to millions of cells` (BANKSY) |
| **`J083`** | T2 | *Nature Methods* (2025) | 6 / 15 | `O - - S C` | `3 commercial imaging-based ST platforms (MERSCOPE, CosMx, Xenium) on lung cancer + 4 Xenium renal cell carcinoma tumor samples (Tumor 1–4)` (Proseg) |
| **`J058`** | T2 | *Nature Biotechnology* (2022) | 5 / 24 | `O W A - C` | `Semi-simulations from scRNA-seq + 10x Visium & scRNA-seq across murine lymph nodes (naive vs MS-treated) and MCA205 tumor sample` (DestVI + IF validation) |
| **`J093`** | T2 | *Nature Methods* (2024) | 4 / 11 | `O - A - C` | `Simulated spatial multi-omics datasets plus mouse brain (epigenome-transcriptome) and mouse spleen/thymus (transcriptome-proteome) slices` (SpatialGlue, 7 baselines) |
| **`J148`** | T3 | *Nature Communications* (2025) | 6 / 4 | `O - A - C` | `53 ST datasets spanning sequencing- and imaging-based technologies (including breast cancer & NanoString CosMx SMI) + scRNA-seq` (SpaIM, 12 baselines) |
| **`J153`** | T3 | *Nature Communications* (2024) | 6 / 14 | `O - - S C` | `3 brain region datasets, 1 million-level mouse whole-brain spatial atlas, and TNBC breast cancer patient cohorts` (MENDER) |
| **`J123`** | T3 | *Genome Biology* (2026) | 6 / 0† | `O - A - C` | `>4 million cells from MERFISH and CosMx datasets across 7 organs; 1200x1200 pixel manually annotated validation crops` (RNA2seg) |
| **`J172`** | T4 | *Genome Biology* (2024) | 5 / 0† | `O - A - C` | `Simulated and real partially overlapping human DLPFC slices (with histology) plus 16 Stereo-seq slices from E14-16 Drosophila embryo` (PASTE2) |
| **`J206`** | T5 | *bioRxiv* (2025) | 2 / 2 | `- - A S C` | `108 public iST datasets across 4 platforms (63 Xenium v1.0, 11 Xenium Prime, 26 MERSCOPE, 8 CosMx sections) + whole-transcriptome iST` (Segger) |

*\*Flags key across all tables: `O` = Orthogonal validation, `W` = Wet-lab/Clinical validation, `A` = Component ablation, `S` = Scalability/Runtime benchmark, `C` = Open code/package.*

---

### 2.3 Archetype 2 — `foundation_model_paper` (`n = 43`)

- **Core Workload Bar**: `5` main figures, `7.0 (0–11)` ED+SI (`10.0 (9–15)` in T1!), **`48.8%`** component ablation (scaling laws, pretraining-vs-scratch, modality/data-diversity ablations), **`27.9%`** scalability/compute curves, **`90.7%`** open code (**`100.0%`** across all published T1/T2/T3 FMs!).
- **Tier Separation**:
  - **T3 (*NC*)**: Modality-specific or focused-domain FM (`1M–11M` tiles/sequences) with fair fully trained specialist baselines (`J154` MedSAM, 1.57M pairs, 146 tasks; `J143` 11M tiles).
  - **T2 (*Nat Methods / Nat Biotech / Nat Med*)**: Field-wide pretraining corpora (`33M–110M` cells, `2.2M` image-omics patches, or `9B` SNVs) with strict **from-scratch / linear-probe vs. fine-tuning controls** (`J099` scGPT, `J096` Nicheformer, `J082` visual-omics FM, `J074` Virchow clinical pathology).
  - **T1 (*Nature / Science*)**: **Cross-species / cross-domain / billion-scale pretraining + clinical survival or mechanistic biology closure** (`45.5%` wet-lab/clinical, `81.8%` orthogonal validation, `100%` open code): e.g., `J032` Prov-GigaPath (`1.3B` tiles, `>30,000` patients), `J024` MUSK (`50M` pretraining + 16 cancers + NSCLC immunotherapy), `J023` UCE (`36M` cells, 8 species), `J019` Evo 2 (`7B/40B` across 36 model species), `J018` Virtual Cell (`>38M` temporal protein measurements + `501` clinical TNBC FFPE tumors).

| `paper_id` | Tier | Venue (Year) | Main / ED+SI | Flags (`O/W/A/S/C`) | Real `data_scale_summary` Benchmark |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **`J032`** | T1 | *Nature* (2024) | 4 / 15 | `O W A - C` | `1.3 billion 256x256 pathology tiles in 171,189 whole slides from >30,000 patients across 28 cancer centres and 31 major tissue types` (Prov-GigaPath) |
| **`J024`** | T1 | *Nature* (2025) | 5 / 17 | `O W A - C` | `50M pathology pre-training data + 16 cancer types for prognosis + NSCLC immunotherapy clinical cohort` (MUSK) |
| **`J023`** | T1 | *Nature* (2026) | 4 / 15 | `O - A - C` | `36M cells, >1,000 cell types, hundreds of experiments, dozens of tissues, 8 species` (UCE, strict zero-shot) |
| **`J018`** | T1 | *Nature* (2026) | 5 / 9 | `O W - - C` | `>38M temporal protein-abundance measurements across 16 TNBC & 18 BC cell lines (PTDS) + 2,021 independent PTPC samples + 501 treatment-naive TNBC FFPE tumors (TNBC-HUM)` |
| **`J019`** | T1 | *Nature* (2026) | 6 / 11 | `O - A - C` | `Across all domains of life including 20 prokaryotic and 16 eukaryotic model species; 7B and 40B model scales` (Evo 2) |
| **`J096`** | T2 | *Nature Methods* (2024) | 6 / 10 | `O - A - C` | `SpatialCorpus-110M: >57M dissociated + 53M spatially resolved cells across 73 tissues (human and mouse)` (Nicheformer) |
| **`J099`** | T2 | *Nature Methods* (2024) | 6 / 7 | `O - A S C` | `>33 million single cells pretrained; evaluated across annotation, perturbation, multi-batch, and multi-omic tasks` (scGPT) |
| **`J082`** | T2 | *Nature Methods* (2025) | 6 / 17 | `O - - - C` | `2.2M paired H&E tissue image–Visium transcriptomic patches across 32 organs; multi-organ retrieval test benchmarks (heart, kidney, breast, test set)` |
| **`J056`** | T2 | *Nature Biotechnology* (2025) | 2 / 16 | `O - A S C` | `Whole-genome multispecies alignment (human genome); ~9 billion precomputed SNVs; 6 benchmark sources (ClinVar, COSMIC, OMIM, DMS, DepMap, gnomAD)` (GPN-MSA) |
| **`J074`** | T2 | *Nature Medicine* (2024) | 5 / 4 | `O W - - C` | `至少8个tile级基准数据集（如PanMSK n=239,209、WILDS n=85,054、TCGA TIL n=56,275、CRC n=7,180等），覆盖17种组织癌症检测与23种组织TILs识别` (Virchow) |
| **`J154`** | T3 | *Nature Communications* (2024) | 5 / 5 | `O W - S C` | `1,570,263 image-mask pairs across 10 imaging modalities and >30 cancer types; 86 internal + 60 external tasks` (MedSAM) |
| **`J175`** | T4 | *Nature / bioRxiv* (2025) | 8 / 19 | `O - A S -` | `1 Mb DNA sequence inputs; human and mouse functional genomics data across splicing, eQTL expression, chromatin accessibility, and TF binding` (AlphaGenome) |
| **`J198`** | T5 | *bioRxiv* (2026) | 6 / 18 | `O W A - C` | `Pretrained on 112M human spatial transcriptomics cells; 4 zero-shot niche datasets + newly generated developing pancreas, kidney toxicity, blood & cancer survival cohorts` (TERRA) |
| **`J205`** | T5 | *bioRxiv* (2025) | 4 / 0 | `O - A S -` | `>100M perturbed cells across 70 cell contexts (ST) + 167M observational human cells (SE)` (State) |

---

### 2.4 Archetype 3 — `agent_system_paper` (`n = 14`)

- **Core Workload Bar**: Longest pages (`30.0 (22–64)`), **`57.1%`** component ablation (highest of all archetypes!), **`35.7%`** scalability/efficiency benchmarking (highest!), **`92.9%`** open code, **`92.9%`** explicit limitations (second only to benchmarks), **`78.6%`** orthogonal validation (human domain expert scoring, external database verification, or real wet-lab closure).
- **Tier Separation (Sharpest Binary Cut in the Entire Corpus)**:
  - **T3 (*NC*)**: Multi-benchmark accuracy + cost/prompt-length controls (`J134` CASSIA: 970 cell types, 5 public benchmarks, 2,670 runs, ruling out longer-context confounds).
  - **T2 (*Nat Methods / Nat Biomed Eng*)**: **Leakage-proof sandbox benchmarks + external unseen benchmarks + domain-expert / database verification** (`J080` CellVoyager: background-only leakage control on 76 scRNA-seq studies + unseen SVZ cohort + human expert creativity/soundness review; `J054` Dockerized self-evolving multi-agent on BioMed-AQA 327 tasks + external BixBench; `J085` GeneAgent on 1,106 gene sets + 7 novel melanoma gene sets).
  - **T1 (*Nature / Science*)**: **100% (3/3) close the loop with real wet-lab experimental discoveries or physical synthesis**—`J028` Virtual Lab (92 designed & experimentally validated SARS-CoV-2 nanobodies), `J016` Kosmos/multi-agent discovery (ARPE-19 RNA-seq + Bestrophin-1 + in vitro RPE phagocytosis assays), `J045` Biomni/autonomous biomedical agent (10 real open-ended molecular cloning tasks + 3-round protein thermostability optimization).

| `paper_id` | Tier | Venue (Year) | Main / ED+SI | Flags (`O/W/A/S/C`) | Real `data_scale_summary` Benchmark |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **`J016`** | T1 | *Nature* (2026) | 5 / 19 | `O W A S C` | `45 Crow & 30 Falcon literature runs + Finch trajectories + ARPE-19 cell-line RNA-seq + in vitro RPE phagocytosis assays (ripasudil, KL001)` |
| **`J028`** | T1 | *Nature* (2025) | 5 / 7 | `O W A - C` | `92 newly designed SARS-CoV-2 nanobodies computationally generated and experimentally validated` (Virtual Lab) |
| **`J045`** | T1 | *Science* (2026) | 5 / 0† | `O W - - C` | `涵盖通用与专家级生物医学基准、10个真实开放式克隆任务，以及3轮迭代蛋白热稳定性优化轨迹（ΔΔG -4.108 kcal/mol）` |
| **`J080`** | T2 | *Nature Methods* (2026) | 6 / 17 | `O - - - C` | `76 published scRNA-seq studies (CellBench) + 3 real-world case studies (COVID-19 PBMCs, human endometrium, brain aging) + 1 independent mouse SVZ validation dataset` (CellVoyager) |
| **`J054`** | T2 | *Nature Biomed. Eng.* (2026) | 6 / 13 | `O - A - C` | `BioMed-AQA benchmark (327 biomedical data tasks) + external BixBench benchmark + diverse biomedical application tasks` |
| **`J085`** | T2 | *Nature Methods* (2025) | 3 / 5 | `O - A - C` | `1,106 gene sets across benchmark datasets + 7 novel gene sets from mouse B2905 melanoma cell lines` (GeneAgent) |
| **`J134`** | T3 | *Nature Communications* (2026) | 6 / 5 | `- - A - C` | `970 cell types across 5 benchmarks (GTEx, TS, HCL, MCA, Azimuth) + CRC case; 2,670 total runs` (CASSIA) |
| **`J173`** | T4 | *Nature* (2024) | 5 / 0 | `O - A - C` | `45M open-access papers datastore (peS2o); SCHOLARQABENCH with 2,967 expert-written queries and 208 long-form answers across 4 domains` (OpenScholar) |
| **`J208`** | T5 | *bioRxiv* (2025) | 7 / 108 | `O - - S C` | `2 million cells across human brain, heart, and mouse colon colitis model; Xenium 5k pan-tissue + 100 custom genes` (SpatialAgent) |
| **`J191`** | T5 | *arXiv* (2025) | 8 / 0 | `O W - S -` | `GPQA benchmark; 11 expert-curated research goals; 3 real-world biomedicine applications (Table 1)` (AI Co-Scientist) |

---

### 2.5 Archetype 4 — `resource_atlas_paper` (`n = 13`)

- **Core Workload Bar**: **`6.0 (5–7)`** main figures, **`6.0 (5–7)`** results pillars, `0.0%` ablations / `0.0%` scalability benchmarks, **`76.9%`** orthogonal cross-platform/multi-omic triangulation, **`53.8%`** wet-lab/clinical validation, **`84.6%`** open data/code, **`84.6%`** statistical testing.
- **Tier Separation**: Driven by **unprecedented atlas scale or evolutionary/clinical completeness + functional perturbation follow-up**:
  - **T3 (*NC / Sci Adv*)**: Multi-center clinical multi-omics (`J141`: 482 MTC samples / 452 patients / 10 centers / 10,092 proteins) or focused organismal/crop resources (`J162`: 737 global *Echinochloa* accessions + 3 polyploid genomes).
  - **T2 (*Cancer Cell / Dev Cell / Nat Ecol Evol*)**: Million-cell disease atlas **paired with organoid/in vivo causal follow-up** (`J050`: 4.27M CRC cells / 1,670 samples + PDOs + murine orthotopic transplant) or paired spatiotemporal embryo atlases (`J053`: Stereo-seq + scRNA-seq + ISH).
  - **T1 (*Nature / Cell*)**: Field-defining cornerstone atlases (`J002` Tahoe-100M: 100M single-cell perturbation transcriptomes; `J008` LucaProt: 10,487 metatranscriptomes / 161,979 RNA virus species; `J043` BICCN MOp: 380,649 cells triangulated across SMART-seq + 10x + MERFISH; `J014` human developing cortex scRNA+ATAC + ASD cohort).

| `paper_id` | Tier | Venue (Year) | Main / ED+SI | Flags (`O/W/A/S/C`) | Real `data_scale_summary` Benchmark |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **`J002`** | T1 | *Cell* (2026) | 5 / 0† | `- - - - C` | `100 million single-cell transcriptomes across 50 cancer cell lines and 1,100 drug-dose conditions` (Tahoe-100M) |
| **`J008`** | T1 | *Cell* (2024) | 7 / 7 | `O - - - C` | `10,487 metatranscriptomes (10,437 NCBI SRA + 50 collected); 161,979 putative RNA virus species; 180 supergroups` (LucaProt) |
| **`J043`** | T1 | *Nature* (2021) | 4 / 17 | `O - - - C` | `小鼠初级运动皮层（MOp）380,649个细胞：6,160个SMART-seq、280,327个MERFISH、94,162个10x Genomics细胞` |
| **`J050`** | T2 | *Cancer Cell* (2026) | 7 / 0† | `O W - - C` | `4.27 million cells from 1,670 CRC samples + spatial multimodal single-cell profiling + patient-derived organoids + murine orthotopic transplant model` |
| **`J063`** | T2 | *Nat. Ecol. Evol.* (2018) | 6 / 8 | `O W - - C` | `3 early metazoan species: A. queenslandica (23 plates: 13 adult, 10 larvae), M. leidyi (16 plates, 6,144 cells), T. adhaerens (12 plates, 4,224 cells) via 384-well MARS-seq` |
| **`J141`** | T3 | *Nature Communications* (2026) | 6 / 15 | `O W - - C` | `482 MTC samples / 452 patients / 10 Chinese clinical centers / 10,092 proteins / 87.0% mutation rate` |
| **`J162`** | T3 | *Nature Communications* (2022) | 5 / 36 | `O - - - C` | `3 de novo polyploid Echinochloa reference genomes + 737 resequenced accessions from 16 countries + 5 grass outgroups` |

---

### 2.6 Archetype 5 — `biological_discovery_paper` (`n = 23`)

- **Core Workload Bar**: **`91.3%`** wet-lab/clinical validation, **`91.3%`** orthogonal modality validation, **`95.7%`** statistical testing (highest of all archetypes!), **`6.0 (5–7)`** main figures & pillars, `0.0%` scalability, `0.0 (0–1)` baselines.
- **Tier Separation**: Driven by **mechanistic causality + physiological/cross-species sufficiency** (NOT sample/baseline counts):
  - **T3 (*NC*)**: Clean molecular mechanism + cell-line/orthotopic mouse validation (`J167` PDAC fibrillar collagen ECM proteomics + 6 PDAC/2 CAF lines + orthotopic mice; `J157` Afadin BioID + MicroCal ITC200 + KO clones).
  - **T2 (*Nat Immunol / Nat Cell Biol / Nat Genet*)**: Precision quantitative perturbation (optogenetics `J062`; tunable chemical-switch CAR T dosage `J068`; 56-trait GWAS negative-selection architecture `J065`).
  - **T1 (*Nature / Cell*)**: End-to-end causal chain from structure/biophysics or multi-species evolution to **physiological / primate / human validation** (`J035` 4-figure Nature mechanism from in vitro TIR phase separation to native-promoter pathogen-inoculated plants; `J036` cryo-EM + oocyte electrophysiology + liposome reconstitution + in planta inhibition; `J037` cynomolgus monkey spinal cord + human MNs; `J020` in vivo CRISPR screen + B16-OVA melanoma).

| `paper_id` | Tier | Venue (Year) | Main / ED+SI | Flags (`O/W/A/S/C`) | Real `data_scale_summary` Benchmark |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **`J037`** | T1 | *Nature* (2023) | 5 / 13 | `O W - - C` | `Non-human primate (cynomolgus monkey) spinal cord behavioural, neurophysiological & snRNA-seq profiling + primate and human MN assays (44 pages)` |
| **`J036`** | T1 | *Nature* (2023) | 4 / 10 | `O W - - C` | `2 conserved bacterial effectors (DspE, AvrE) assayed by cryo-EM, Xenopus oocytes, liposome reconstitution, and plant infections` |
| **`J020`** | T1 | *Nature* (2026) | 5 / 13 | `O W - - C` | `T cell exhaustion & mitochondrial fitness atlases + targeted in vivo CRISPR screen + B16-OVA mouse melanoma model (2×10^5 cells)` |
| **`J012`** | T1 | *Cell* (2023) | 7 / 0† | `O W - - C` | `Comparative whole-body single-cell genomics & chromatin profiling across 4 placozoan species + outgroup comparison (sponges, ctenophores)` |
| **`J068`** | T2 | *Nature Immunology* (2026) | 6 / 6 | `O W - - C` | `Preinfusion & postinfusion CAR T cells, epigenome/scRNA-seq profiling, leukemia clearance & solid tumor models` |
| **`J065`** | T2 | *Nature Genetics* (2025) | 0‡ / 13 | `O - - - C` | `56 complex traits GWAS summary statistics (average N=101,401), 31 independent traits meta-analysis, 673,779 SNPs (UK10K & 1000G)` |
| **`J167`** | T3 | *Nature Communications* (2021) | 7 / 7 | `O W A - -` | `Published progressive PDAC ECM mass spectrometry data + coexpression cohorts + 6 PDAC & 2 CAF cell lines + orthotopic mouse models` |

---

### 2.7 Archetype 6 — `benchmark_paper` (`n = 8`)

- **Core Workload Bar**: Massive baseline & dataset breadth—**`10.5 (5–18)`** benchmarked methods (up to `28`), **`4.5 (3–50)`** datasets/tasks, **`9.0 (6–17)`** ED+SI, **`100.0%`** open code/pipelines, **`100.0%`** explicit limitations, most balanced/neutral framing (`positive_framing_score = 3.5 (3–4)` vs. `4.0–5.0` elsewhere). Notice **`0` benchmark papers appear in T1**; T2 (*Nature Methods* / *Nature Medicine*) is the effective apex venue!
- **Tier Separation**:
  - **T3 (*NC*)**: Comprehensive multi-method comparison under a standardized pipeline with actionable practitioner decision trees (`J156`: 18 deconvolution methods × 50 ST datasets; `J144`: 11 H&E-to-ST methods × 5 SRT datasets + external TCGA clinical validation).
  - **T2 (*Nat Methods / Nat Med*)**: Either **(a) Community challenge / Registered Report / multi-reader clinical standard** (`J097`: >1,500 images, >50 experiments, 28 algorithms; `J086`: Registered Report across 4 multimodal integration regimes; `J073`: multi-reader clinical expert study) OR **(b) "Beyond benchmarking" constructive consensus / actionable framework** (`J079`: 13 spatially aware clustering methods + expert pathology ranking + consensus algorithm, `20` SI figs).

| `paper_id` | Tier | Venue (Year) | Main / ED+SI | Baselines / Datasets | Flags (`O/W/A/S/C`) | Real `data_scale_summary` Benchmark |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| **`J097`** | T2 | *Nature Methods* (2024) | 4 / 3 | **28 / 50** | `O - - - C` | `>1,500 labeled microscopy images across >50 diverse biological experiments (labeled and label-free), evaluating 28 algorithms` |
| **`J079`** | T2 | *Nature Methods* (2026) | 5 / 20 | **13 / 3** | `O - - - C` | `Multi-platform spatial transcriptomics (Visium/DLPFC, MERFISH adult mouse brain thalamus, colorectal cancer Visium HD, plus Slide/Stereo-seq method configs)` |
| **`J086`** | T2 | *Nature Methods* (2025) | 6 / 17 | **10 / 6** | `- - - - C` | `Multimodal single-cell datasets across RNA+ADT (CITE-seq), RNA+ATAC (multiome), RNA+ADT+ATAC, and multi-batch mosaic/diagonal settings` (Registered Report) |
| **`J073`** | T2 | *Nature Medicine* (2025) | 1 / 6 | **2 / 2** | `O W - - C` | `Clinical text summarization benchmarks including radiology reports, evaluated via multi-reader clinical study (5+ readers shown in excerpt) and NLP metrics` |
| **`J156`** | T3 | *Nature Communications* (2023) | 4 / 7 | **18 / 50** | `- - - S C` | `18 deconvolution methods benchmarked across 50 real-world and simulated ST datasets` |
| **`J144`** | T3 | *Nature Communications* (2025) | 5 / 11 | **11 / 6** | `O W A S C` | `11 benchmarked methods across 5 SRT datasets (ST & Visium, top 1000 HVGs) + external TCGA validation` |
| **`J202`** | T5 | *bioRxiv* (2025) | 6 / 11 | **4 / 2** | `O - - - C` | `TraitGym curated dataset covering 113 Mendelian traits and 83 complex traits with matched control non-coding variants` |

---

## 3. Strengthening the Existing 6-Tier Evidence Ladder (Empirical Mapping)

This section anchors every rung of `references/experimental_evidence_ladder.md` to observed `N = 212` prevalence rates and real reviewer-proofing mechanisms extracted from `journal_cards.jsonl`:

| Existing Ladder Rung (`experimental_evidence_ladder.md`) | Empirical Corpus Prevalence (Published Orig / Target Slice) | Verified Corpus Proofing Mechanisms (`reviewer_proofing` Exemplars) | Calibration Upgrade for Skill Gatekeeping |
| :--- | :--- | :--- | :--- |
| **Ladder Tier 1 — Anti-Circular Core Metric & Clean Data Hygiene** | Stat tests: **`75.5%–84.4%`** (vs. `31.6%` T4 preprints); Zero-shot/leakage hygiene ubiquitous in T1/T2 | Background-only leakage shield (`J080` CellVoyager); zero-shot strict no-fine-tuning splits (`J023` UCE, `J198` TERRA); synthetic ground-truth pre-validation (`J034`, `J058`, `J093`); matched negative controls (`J149` random-peptide pLDDT; `J202` regulatory-context-matched variants). | **Hard Gate**: Any draft lacking explicit leakage checks or statistical testing sits in the `T4 preprint` profile (`31.6%` stat-test rate) and fails T1–T3 review immediately. |
| **Ladder Tier 2 — Controlled Multi-Backbone / Multi-Harness & Peer Matrix** | `baseline_count_est` med **`2.0`** (T2/T3 comp) to **`10.5`** (benchmark); `agent_system` ablation **`57.1%`** | Same-pretraining-corpus comparison (`J032` Prov-GigaPath vs HIPT on Prov-Path); same-backbone agent isolation (`J173` OpenScholar-8B & OpenScholar+GPT-4o); identical-prompt specialist training (`J154` MedSAM giving U-Net/DeepLabV3+ identical bounding boxes + full 500-epoch A100 training); context-length confound check (`J134` CASSIA); default vs. dataset-tuned configs (`J079`). | **Calibration Rule**: T2/T3 reviewers reject *unfair* baselines far faster than *few* baselines. Match prompts, training budgets, cluster count $K$, and LLM backbone across every head-to-head pair. |
| **Ladder Tier 3 — Physically Orthogonal Modality Validation** | **`77.8%–79.6%`** across ALL published orig tiers (`85.2%` *Nat Methods*, `83.3%` *Nat Biotech*, `91.3%` bio discovery) vs. only `47.4%–59.1%` in preprints | Blinded IF staining (`J034`, `J058`); matched 40-biomarker spatial proteomics + H&E (`J072`); 10 PDAC patient-derived organoid RNA-seq (`J084`); same-slice epigenome/proteome (`J093`, `J101` RIBOmap+STARmap); independent pathologist/clinician reader studies (`J030`, `J031`, `J073`, `J079`); wet-lab synthesis/assays (`J016`, `J028`, `J039`). | **Non-Negotiable Universal Bar**: Orthogonal validation is **not** a T1-only luxury—it is already **`~78%–80%`** at T3 (*NC/GB*) and **`85.2%`** at *Nature Methods*. Treat Ladder Tier 3 as **mandatory for Route 1 AND Route 2**. |
| **Ladder Tier 4 — Full-Resolution Scalability & Hardware-Fair GPU Controls** | Method-paper scalability: **`40.6%` (T2)** vs. **`8.1%` (T3)** (**5.0× jump!**); *Nat Biotech* **`50.0%`**, `single_cell_foundation` **`41.2%`** | Submicron billion-coordinate scaling (`J094` FICTURE); million-cell spatial niches (`J066` BANKSY, `J067` CellCharter 8.5M cells, `J153` MENDER 1M whole brain); 74M-cell reference-free index (`J021`); 108-dataset cross-platform iST (`J206` Segger); 1M random-read I/O bench (`J193`). | **Primary Route 1 $\to$ Route 2 Lever**: For computational method papers, proving native mega-scale runtime/VRAM superiority (where prior SOTA OOMs) is the single highest-ROI quantitative separator for *Nature Methods* / *Nature Biotechnology*. |
| **Ladder Tier 5 — Donor-Disjoint Multi-Platform & Stress-Regime Generalization** | `spatial_omics` datasets **`4.0 (3–5)`**; T2 `method_paper` ED+SI **`14.5 (10–20)`** | Multi-platform iST (`J083` MERSCOPE+CosMx+Xenium; `J206` 4 platforms/108 datasets); cross-species & evolutionary OOD (`J023` 8 species; `J019` 36 species; `J201` >685M yr OOD); multi-center clinical cohorts (`J032` 28 centers; `J072` 6 NSCLC cohorts / 2,298 patients; `J141` 10 centers); external unseen benchmarks (`J054` BixBench; `J154` 60 external tasks). | **ED+SI Stress-Test Floor**: Plan **`9–15`** SI figures for *Nature Communications* and **`12–20`** ED+SI figures for *Nature Methods* / *Nature Biotechnology* to absorb perturbation, cross-platform, and sensitivity proofs. |
| **Ladder Tier 6 — Component Ablations & Fair Clinical / Biological Translation** | Ablations: **`48.8%` FM**, **`57.1%` agent**, **`66.7%` *Nat Med***; Wet-lab/Clinical: **`50.0%` T1 comp**, **`83.3%` *Nat Med***, **`31.8%` T3 comp** | Pretrained vs. from-scratch (`J099` scGPT); dissociated-only vs. spatial pretraining (`J096` Nicheformer); unimodal vs. multimodal fusion (`J024` MUSK, `J051`); resolution/length/distillation isolation (`J175` AlphaGenome Fig. 7); clinical subgroup stratification (`J024` PD-L1/EGFR; `J141` RET/RAS). | **Split Gate**: Component ablations are **mandatory** for FMs (`48.8%`), Agents (`57.1%`), and Medical AI (`66.7%`); wet-lab or prospective clinical closure is the **decisive gate** for *Nature Medicine* (`83.3%`) and CNS-Main (`50.0%` comp / `62.2%` orig). |

---

## 4. Empirically Recalibrated Route 1 vs. Route 2 vs. CNS-Main Jump Criteria

Directly supersedes heuristic thresholds in `references/journal_tier_matrix.md` and `references/stop_loss_and_route_planning.md` with corpus-verified quantitative decision gates.

### 4.1 Recalibrated Multi-Route Submission Gate Matrix (Computational, Method, FM & Agent Papers)

| Decision Dimension | **Route 1: T3 Flagship** (*Nature Communications* / *Genome Biology* / *Science Advances*) | **Route 2: T2 CNS Flagship Subjournal** (*Nature Methods* / *Nature Biotechnology* / *Nature Medicine*) | **Route 3: T1 CNS-Main Jump** (*Nature* / *Science* / *Cell*) |
| :--- | :--- | :--- | :--- |
| **Core Editorial Bar** | Complete, bug-free algorithmic/scientific advance with broad benchmark validation and zero unaddressed reviewer holes. | **Field-standard capability or decisive engineering/clinical breakthrough** backed by exhaustive stress tests and production software. | **Paradigm creation or field-wide discovery** backed by either wet-lab/clinical causal closure OR once-in-a-decade scale (30M–100M+ cells / 1B+ tiles). |
| **Main Figures & Results Pillars** | **5–6 Main Figs** (`NC` `5.5 (5–6)`, `GB` `6.0 (5–6)`) · **5 Pillars** | **5–6 Main Figs** (`Nat Methods` `5.0 (4–6)`, `Nat Biotech` `5.0 (3–5)`) · **4–5 Pillars** | **4–6 Main Figs** (*Nature* `5.0`, *Science* `4.5`, *Cell* `7.0`) · **4–7 Pillars** |
| **Extended Data + Supp Figs** | **7–15 SI Figs** (*NC* orig **`9.0 (6–17)`**; T3 method `6.0 (0–15)`) | **12–20 ED+SI Figs** (T2 method **`14.5 (10–20)`**; *Nat Methods* **`13.0`**, *Nat Biotech* **`18.0`**; incl. `5–10` Extended Data Figs) | **10–18 ED+SI Figs** (*Nature* **`10.0 (7–15)`**, det ED **`9.0 (5–10)`**; T1 comp **`10.0 (4–15)`**) |
| **Datasets / Cohorts & Scale** | **3–6 cohorts** (`NC` **`4.5 (2–6)`**), multi-tissue or multi-platform; realistic public/clinical cohorts (`J148`, `J153`). | **3–6+ diverse platforms / multi-center cohorts** (*Nat Methods* **`4.0 (3–5)`**); native full-resolution mega-scale (`1M–110M+` cells or `>2,000` patients). | **Either** unprecedented cross-species/mega-atlas scale (`J021` 74M cells, `J023` 36M/8 species, `J032` 1.3B tiles) **OR** focused `2–3` deeply validated biological/clinical systems (`J028`, `J034`, `J018`). |
| **Head-to-Head Baselines & Fair Controls** | **Mandatory parity**: equal-$K$, same-LLM backbone, fully trained specialist controls (`J154`), `2+` headline baselines (`11–18` for benchmarks). | **Strict anti-leakage & fairness**: from-scratch FM controls (`J099`), background-only agent shields (`J080`), default vs. tuned configs (`J079`), real GPU SOTA profiling. | **Conceptual benchmark parity**: fewer baselines (`med 1.0`) acceptable ONLY if the capability is qualitatively new; every control must be airtight (`J032`, `J024`). |
| **Orthogonal Modality Validation** | **Strongly Expected (`77.3%–81.1%`)**: at least 1 cross-modality readout (H&E, proteomics, atlas anatomy, clinical survival, or external database). | **Mandatory (`82.1%–85.2%` in *Nat Methods*/*Nat Biotech*)**: independent physical modality (IF, spatial proteomics, organoids, H&E, or blinded expert readers). | **Mandatory (`77.3%` comp / `77.8%` orig; `81.8%` T1 FM; `100%` T1 agent)**: multi-layer biological/clinical/structural triangulation. |
| **Scalability & Runtime / VRAM Bench** | **Good-to-have (`8.1%` method / `13.6%` comp)**: clean runtime/memory plot on realistic sizes + honest GPU run. | **Decisive T2 Differentiator (`40.6%` method / `50.0%` *Nat Biotech* / `31.4%` comp)**: native million-/billion-scale scaling curves proving SOTA OOM / speed breakthroughs. | **Archetype-dependent (`18.2%` comp)**: required for infrastructure/FM papers (`J021`, `J006`, `J025`), secondary to wet-lab closure for discovery/agent papers. |
| **Wet-lab / Prospective Clinical Closure** | Optional for spatial/method (`8.7%` spatial T3), **expected for drug/pathology** (`36.1%` *NC* overall). | **Venue-split gate**: optional for *Nature Methods* (`11.1%`) & *Nature Biotech* (`16.7%`), **MANDATORY for *Nature Medicine* (`83.3%`)** & *Cancer Cell* (`66.7%`). | **Primary T2 $\to$ T1 Gate (`50.0%` comp / `62.2%` orig / `100%` T1 agent / `100%` T1 pathology)**: direct wet-lab synthesis, perturbation, or multi-center clinical cohorts. |
| **Component Ablation Matrix** | Expected for ML/FM/Agent (`34.1%` comp; `36.1%` *NC*). | **Mandatory for FM (`54.5%`), Agent (`66.7%`), and *Nat Med* (`66.7%`)**; recommended (`25.0%`) for pure methods. | **Mandatory for FM (`45.5%`) & Agent (`66.7%`)**; isolates scaling, modality fusion, and architecture choices. |
| **Open Code / Installable Package** | **`86.4%` comp (`94.4%–100%` *NC*)**: clean reproducible GitHub repo + scripts. | **`94.1%` comp (`96.3%` *Nat Methods*, `100%` *Nat Biotech*/*Nat Med*)**: installable `pip`/R/Docker package + documentation + tutorials. | **`100.0%` comp**: versioned open-source release + Data/Code availability + Nature/Cell Reporting Summary. |
| **Limitations & Statistical Rigor** | Stat tests **`72.7%–83.3%`** (*NC*); Limitations **`59.5%–63.6%`** (mostly Discussion final paragraphs). | Stat tests **`74.1%–83.3%`**; Limitations **`69.5%–70.8%`** (dedicated section or final Discussion). | Stat tests **`81.8%–84.4%`**; Positive framing **`5.0 (4–5)`**; *Cell* explicit `Limitations of the study` **`93.3%`** (mandatory). |

### 4.2 Decision-Tree Rules for Choosing Route 1 vs. Route 2 vs. CNS-Main (Zero-Cost Gatekeeping)

1. **Stay on Route 1 (T3: *Nature Communications* / *Genome Biology* — 3–5 days polish)** if:
   - Your method beats strong fair baselines cleanly across `3–6` datasets with `1+` orthogonal readout (`≥78%` bar met) and `≥8–12` SI figures, **BUT** does *not* deliver a `10×` full-resolution scalability breakthrough over GPU SOTA (`40.6%` T2 method bar) and lacks prospective clinical cohorts or wet-lab perturbation.
   - *Stop-loss insight*: An airtight *Nature Communications* paper (`16 pp`, `5–6` main figs, `9` SI figs, `100%` code/data availability, `83.3%` stat tests) beats 6 months of speculative revision loops at *Nature Methods*.
2. **Execute Route 2 (T2: *Nature Methods* / *Nature Biotechnology* / *Nature Medicine* — 2–3 weeks targeted build)** ONLY if you can clear the venue-specific T2 bottleneck:
   - **Targeting *Nature Methods* / *Nature Biotechnology***: Unlock **scalability** (`40.6%–50.0%` bar: native 100k–1M+ cells/coordinates + real GPU VRAM/runtime curves), expand **orthogonal cross-platform validation** (`83%–85%` bar), build out **`13–18` ED+SI figures**, and ship a **`pip`/R/Docker installable package** (`96%–100%` bar). *Note*: Wet-lab experiments are **NOT** required for *Nature Methods* (`11.1%` rate)—do not burn 6 months waiting on wet-lab collaborations if computational orthogonality (IF/H&E/proteomics/multi-platform) + scalability are decisive.
   - **Targeting *Nature Medicine***: Do **NOT** submit without **multi-center patient/clinical validation (`83.3%` bar)** + **explicit ablation matrix (`66.7%` bar)** + **`100%` open code**.
3. **Attempt Route 3 (T1: *Nature* / *Science* / *Cell* Jump)** ONLY if you already hold at least ONE of two non-substitutable T1 assets:
   - **Asset A — Wet-lab / Clinical Causal Closure** (`50.0%` T1 comp; `100%` T1 agent & T1 pathology): e.g., synthesized proteins/nanobodies (`J028`, `J039`), cell-line/in vivo perturbation assays (`J016`, `J020`, `J034`), or real-world multi-center clinical outcome validation (`J018`, `J024`, `J032`).
   - **Asset B — Once-in-a-Decade Infrastructure or Cross-Species Scale** (`J021` 74M cells, `J023` 36M cells / 8 species, `J019` 40B Evo 2 / 36 species, `J002` Tahoe-100M, `J008` 10,487 metatranscriptomes).
   - *Hard Brake*: Do **NOT** try to brute-force a T1 jump by adding 10 more public datasets or 5 more baseline columns—the corpus proves T1 comp papers actually use *fewer* datasets (`2.0`) and *fewer* baselines (`1.0`) than T2/T3!
4. **Preprint-to-Published Readiness Gate (`T4/T5` $\to$ Journal Submission)**:
   - Before submitting a high-performing `bioRxiv`/`arXiv` draft (`T4/T5` profile), verify you have closed all 4 empirical preprint gaps: **(1)** raise orthogonal validation from preprint baseline (`47%–59%`) to `≥1` physical/cross-modal readout (`78%–85%` published bar); **(2)** add explicit statistical tests & donor-level mixed-effects/CIs (`31.6%–54.5%` preprint $\to$ `75%–84%` published); **(3)** distill sprawling `34–64`-page ML drafts into `5–6` crisp main figures + **`10–17` structured Extended Data / SI figures**; **(4)** package clean public code + data availability (`94%–100%` published flagship bar).

---

## 5. Empirically Grounded Desk-Reject Red Flags & Stop-Loss Triggers

Audit every manuscript against these **8 corpus-calibrated desk-reject traps** before locking the submission target:

1. **Preprint-Grade Statistical & Orthogonal Deficit (`T4/T5` Trap)**:
   - *Signal*: Reporting only single-modality accuracy (e.g., RNA-only ARI/F1) with point estimates and no formal hypothesis testing or CIs (`T4` preprints sit at `47.4%` orthogonal validation and `31.6%` stat-test reporting vs. `78%–85%` and `75%–84%` across published T1–T3).
   - *Fix*: Add at least one physically orthogonal readout (Ladder Tier 3) and donor-level statistical tests before journal submission.
2. **Venue–Evidence Mismatch (*Nature Medicine* Without Patients / *Nature* Agent Without Wet-Lab)**:
   - *Signal*: Submitting an algorithm-only biomedical paper to *Nature Medicine* (`83.3%` clinical/wet-lab bar) or an in-silico-only LLM agent to *Nature*/*Science* (`100%` [3/3] T1 agent papers include wet-lab/physical experimental validation).
   - *Fix*: Route computationally validated agents to *Nature Methods* (`J080`, `J085`) or *Nature Biomedical Engineering* (`J054`), and pathology tools without multi-center clinical endpoints to *Nature Communications* (`J143`, `J154`).
3. **Incremental-Method Overreach to CNS-Main (`+2%` Benchmark Trap)**:
   - *Signal*: Pitching an incremental method (`method_paper`) with neither wet-lab/clinical validation nor order-of-magnitude scale (`10M–100M+` cells / new physical resolution) to *Nature*/*Science*/*Cell*.
   - *Fix*: Target *Nature Methods* / *Nature Biotechnology* if scalability + cross-platform orthogonality are decisive, otherwise lock Route 1 (*Nature Communications* / *Genome Biology*).
4. **Missing Scalability Proof at *Nature Methods* / *Nature Biotechnology***:
   - *Signal*: Benchmarking only on small/subsampled toy slices while deep baselines are run unfairly on CPU or omitted without GPU VRAM profiling (`T2 method_paper` scalability = `40.6%`, *Nat Biotech* = `50.0%`, vs. `8.1%` at T3).
   - *Fix*: Run hardware-fair GPU VRAM/runtime profiling (Ladder Tier 4) on native unsubsampled `100k–1M+` cell cohorts before attempting Route 2.
5. **Thin Supplemental Stress-Testing (`ED+SI < 6` for Method/FM Papers)**:
   - *Signal*: Submitting a method paper to T2 with only 2–4 SI figures when the empirical T2 `method_paper` median is **`14.5 (10–20)`** (`Nat Methods` `13.0`, `Nat Biotech` `18.0`, `Nat Comm` `9.0`).
   - *Fix*: Populate Extended Data / SI systematically with parameter sensitivity, perturbation/noise stress tests, equal-$K$ controls, and per-cohort breakdowns.
6. **Closed or Unpackaged Code at Computational Flagships**:
   - *Signal*: Withholding code ("available upon reasonable request") or dumping unrunnable scratch scripts when open code/packages reach **`100.0%`** in T1 comp, **`96.3%`** in *Nature Methods*, **`100.0%`** in *Nature Biotechnology*/*Nature Medicine*, and **`94.4%–100%`** in *Nature Communications*.
   - *Fix*: Release a clean, versioned, installable GitHub/`pip`/R/Docker repository with a minimal reproducible example prior to submission.
7. **Missing Component Ablations in FM, Agent, or Medical AI Papers**:
   - *Signal*: Claiming gains from pretraining, multi-agent orchestration, memory, or multimodal fusion without isolating each module (`48.8%` FM, `57.1%` agent, `66.7%` *Nat Med*).
   - *Fix*: Always include `from-scratch vs. pretrained` (`J099`), `single-LLM vs. multi-agent` (`J173`), or `unimodal vs. multimodal` (`J024`) controlled ablations.
8. **Absent Limitations Section in High-Scrutiny Venues & Archetypes**:
   - *Signal*: Omitting explicit failure modes in *Cell* (`93.3%` explicit limitations—mandatory `Limitations of the study` subsection), `agent_system_paper` (`92.9%`), `benchmark_paper` (`100.0%`), or `T2` overall (`70.8%`).
   - *Fix*: Place a crisp, non-defensive Limitations block in the final Discussion paragraphs (98/212 corpus papers) or a dedicated section (35/212, mandatory for *Cell* and strongly expected for agents/benchmarks).

---

## 6. Recommended Live-Skill Integration Plan (When Approved)

Once reviewed, merge this calibration into `academic-writing-figure-skills/skills/top-journal-workload-bar/` via four surgical edits:
1. **`references/journal_tier_matrix.md`**: Replace heuristic Tier 1/2/3 dataset/SI ranges with **Tables 1A–1C** and **Section 4.1**, adding the explicit **CNS-Main (T1)** column and venue-specific splits (*Nature Methods* vs. *Nature Biotechnology* vs. *Nature Medicine* vs. *Nature Communications* / *Genome Biology*).
2. **`references/experimental_evidence_ladder.md`**: Append **Section 3** empirical prevalence badges (`%` rates + exemplar `paper_id`s) to Tiers 1–6, explicitly flagging Ladder Tier 3 (orthogonal validation) as mandatory at **both** Route 1 and Route 2 (`78%–85%`) and Ladder Tier 4 (scalability) as the primary `5×` T3 $\to$ T2 method lever.
3. **`references/stop_loss_and_route_planning.md`**: Integrate **Section 4.2** (Route 1 / Route 2 / CNS-Main decision tree + Preprint-to-Published Readiness Gate) and **Section 5** (8 empirically grounded desk-reject traps).
4. **`SKILL.md`**: Add a concise pointer to this archetype-calibrated reference (`references/journal_tier_workload_calibrated.md`) inside Section 1.4 and Section 2.1 so agents automatically select the right archetype bar (`method_paper` vs. `foundation_model_paper` vs. `agent_system_paper` vs. `resource_atlas_paper` vs. `biological_discovery_paper` vs. `benchmark_paper`) before auditing a manuscript.
