# Empirical Top-Journal Writing & Narrative Benchmarks (N = 212 Corpus Audit)

> **Evidence Basis**: Synthesized from deterministic PDF parsing (`corpus_metrics.jsonl`) and structured narrative/craft extraction (`journal_cards.jsonl`, aggregated in `journal_phase2_stats.json`) across **212 top-tier journal papers and CNS-caliber preprints** (`T1_CNS主刊` n = 49, `T2_CNS旗舰大子刊` n = 72, `T3_综合大刊与生信旗舰_NC_SA_GB` n = 50, `T4_已录用顶刊预印本` n = 19, `T5_顶级机构CNS级前沿预印本` n = 22), alongside 30 visual contact sheets (262 tiles audited, 115 reference crops kept, 43.9% keep rate).
>
> **Scope & Compatibility**: Designed as a strictly incremental, data-grounded companion reference for `nature-paper-writing`. All medians, interquartile ranges (Q1–Q3), counts, and percentages below are traced verbatim to `journal_phase2_stats.json` (or explicitly labeled deterministic counts over the 212 `journal_cards.jsonl` / `corpus_metrics.jsonl` records).

---

## 1. Corpus-Wide Quantitative Benchmarks

### 1.1 Tier-Level Structural & Evidence Calibration (`by_tier`, N = 212)

| Tier Bucket | N | Total Pages Med (IQR) | Main Pages Est. Med (IQR) | Main Figs (Det. / Card) | Main Tables Med (IQR) | Ext. Data Figs Med (IQR) | Supp. Figs Mentioned Med (IQR) | ED + SI Figs Est. Med (IQR) | Abstract Words Med (IQR) | Fig. Title Lead Words* Med (IQR) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `T1_CNS主刊` (*Nature*, *Cell*, *Science*) | 49 | 29.0 (22–38) | 15.0 (15–15) | 5.0 (4–6) / 5.0 (4–6) | 0.0 (0–1) | 5.0 (0–9) | 0.0 (0–1) | 7.0 (0–13) | 205.0 (162–219) | 11.8 (10–13) |
| `T2_CNS旗舰大子刊` (*Nat. Methods*, *Med.*, *Biotech.*, etc.) | 72 | 23.0 (17–29) | 12.0 (10–14) | 5.0 (3–6) / 5.0 (4–6) | 0.0 (0–0) | 0.0 (0–7) | 3.0 (0–12) | 8.5 (0–16) | 202.5 (190–215) | 12.1 (11–14) |
| `T3_综合大刊与生信旗舰_NC_SA_GB` (*NC*, *GB*, *SA*, etc.) | 50 | 17.0 (13–23) | 15.0 (12–18) | 5.5 (5–6) / 6.0 (5–6) | 0.0 (0–1) | 0.0 (0–0) | 7.0 (0–14) | 7.0 (0–15) | 211.0 (191–222) | 14.0 (12–18) |
| `T4_已录用顶刊预印本` (Accepted CNS/Subjournal Preprints) | 19 | 31.0 (24–45) | 15.0 (13–15) | 5.0 (3–5) / 5.0 (3–5) | 0.0 (0–0) | 0.0 (0–0) | 0.0 (0–1) | 0.0 (0–8) | 199.0 (184–269) | 16.0 (12–21) |
| `T5_顶级机构CNS级前沿预印本` (bioRxiv / arXiv Flagships) | 22 | 34.0 (23–64) | 16.5 (15–23) | 5.0 (3–6) / 5.0 (4–6) | 0.0 (0–2) | 0.0 (0–0) | 0.0 (0–2) | 0.5 (0–6) | 214.5 (196–227) | 13.8 (12–17) |
| **`ALL_JOURNALS`** | **212** | **24.0 (17–33)** | **15.0 (11–15)** | **5.0 (4–6) / 5.0 (4–6)** | **0.0 (0–1)** | **0.0 (0–5)** | **0.0 (0–9)** | **6.5 (0–14)** | **206.5 (185–221)** | **12.4 (12–15)** |

| Tier Bucket | N | Results Pillars Med (IQR) | Positive Framing (1–5) | Datasets / Cohorts Med (IQR) | Baselines Med (IQR) | Explicit Limitations % | Code/Data Link % (Open Pkg %) | Stat. Tests % | Orthogonal Valid. % | Wet-Lab / Clinical % | Comp. Ablation % (Det. Abl. %) | Scalability Bench % |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `T1_CNS主刊` | 49 | 5.0 (4–6) | 5.0 (4–5) | 2.0 (1–3) | 0.0 (0–1) | 61.2% | 85.7% (81.6%) | 77.6% | 71.4% | 57.1% | 16.3% (12.2%) | 8.2% |
| `T2_CNS旗舰大子刊` | 72 | 4.5 (3–5) | 4.0 (4–4) | 3.0 (1–5) | 1.0 (0–2) | 70.8% | 83.3% (83.3%) | 68.1% | 63.9% | 25.0% | 22.2% (18.1%) | 22.2% |
| `T3_综合大刊与生信旗舰_NC_SA_GB` | 50 | 5.0 (4–6) | 4.0 (4–4) | 3.0 (2–6) | 2.0 (0–3) | 62.0% | 84.0% (82.0%) | 76.0% | 78.0% | 36.0% | 32.0% (30.0%) | 12.0% |
| `T4_已录用顶刊预印本` | 19 | 4.0 (3–4) | 4.0 (4–5) | 3.0 (2–4) | 1.0 (0–2) | 42.1% | 63.2% (63.2%) | 31.6% | 47.4% | 5.3% | 31.6% (26.3%) | 26.3% |
| `T5_顶级机构CNS级前沿预印本` | 22 | 3.5 (3–5) | 4.0 (4–5) | 3.0 (2–5) | 1.5 (1–3) | 77.3% | 86.4% (86.4%) | 54.5% | 59.1% | 13.6% | 45.5% (45.5%) | 45.5% |
| **`ALL_JOURNALS`** | **212** | **5.0 (3–5)** | **4.0 (4–5)** | **3.0 (2–5)** | **1.0 (0–2)** | **64.6%** | **82.5% (81.1%)** | **67.5%** | **67.0%** | **32.1%** | **26.4% (23.1%)** | **19.3%** |

*\*Note on deterministic PDF metrics*: `avg_caption_words` (`12.4`, IQR `12–15`) reflects the extracted **bold figure title / lead-in sentence** length rather than the full multi-panel legend. `page1_fig1_pct` is **0.5%** across all 212 journals (**0.0%** in T1, T2, T3, T4; **4.5%** in T5 preprints)—a decisive structural boundary separating journals from ML/CV conferences (where Page-1 teasers appear in 28.8% overall and 72.7%–85.7% in CVPR/ICCV). Never force a teaser figure onto Page 1 of a journal manuscript.

---

### 1.2 Venue-Family Writing & Structural Benchmarks (`by_venue_family`, N = 212)

*(Note: `by_venue_family` groups accepted T4 preprints with their target published venue, e.g., `Nature` n = 31 comprises 29 T1 published + 2 T4 accepted preprints; `Nature Methods` n = 33 comprises 29 T2 + 4 T4; `Nature Communications` n = 37 comprises 36 T3 + 1 T4; `Science` n = 8 comprises 5 T1 + 3 T4; `Genome Biology` n = 11 comprises 10 T3 + 1 T4.)*

| Venue Family | N | Total Pages Med (IQR) | Main Pages Med (IQR) | Main Figs (Det. / Card) | Main Tables Med (IQR) | ED Figs / Supp. Mentioned / ED+SI Est. | Abstract Words Med (IQR) | Results Pillars Med (IQR) | Positive Framing | Explicit Lim. % | Code/Data % (Open %) | Stat. Test % | Ortho. Valid. % | Wet-Lab/Clin % | Comp. Abl. % | Scale Bench % |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ***Nature*** | 31 | 25.0 (22–33) | 15.0 (15–15) | 5.0 (4–5) / 5.0 (4–5) | 1.0 (0–1) | 9.0 (5–10) / 1.0 (0–7) / 10.0 (7–15) | 210.0 (197–226) | 4.0 (4–5) | 5.0 (4–5) | 45.2% | 90.3% (83.9%) | 83.9% | 77.4% | 54.8% | 29.0% | 12.9% |
| ***Cell*** | 15 | 36.0 (30–46) | 15.0 (14–19) | 7.0 (5–7) / 7.0 (6–7) | 0.0 (0–0) | 0.0 (0–0) / 0.0 (0–0) / 0.0 (0–4) | 152.0 (140–158) | 7.0 (6–7) | 5.0 (4–5) | 93.3% | 80.0% (80.0%) | 66.7% | 53.3% | 46.7% | 0.0% | 6.7% |
| ***Science*** | 8 | 25.0 (19–54) | 14.5 (11–15) | 4.5 (4–6) / 4.5 (4–6) | 0.0 (0–0) | 0.0 (0–0) / 0.0 (0–0) / 0.0 (0–0) | 205.0 (196–226) | 4.5 (4–6) | 4.0 (4–5) | 37.5% | 50.0% (50.0%) | 50.0% | 87.5% | 62.5% | 25.0% | 12.5% |
| ***Nature Methods*** | 33 | 24.0 (20–32) | 11.0 (10–13) | 5.0 (4–6) / 5.0 (4–6) | 0.0 (0–0) | 3.0 (0–8) / 5.0 (0–12) / 11.0 (7–15) | 204.0 (190–214) | 4.0 (3–5) | 4.0 (4–4) | 60.6% | 90.9% (90.9%) | 63.6% | 69.7% | 9.1% | 18.2% | 27.3% |
| **Other CNS Flagship Subjournals** | 31 | 27.0 (21–35) | 14.0 (10–16) | 5.0 (0–6) / 5.0 (3–6) | 0.0 (0–0) | 0.0 (0–6) / 3.0 (0–13) / 8.0 (3–17) | 198.0 (178–215) | 5.0 (3–6) | 4.0 (4–4) | 71.0% | 90.3% (90.3%) | 74.2% | 61.3% | 29.0% | 35.5% | 19.4% |
| ***Nature Communications*** | 37 | 16.0 (13–19) | 14.0 (11–16) | 5.0 (5–6) / 6.0 (5–6) | 0.0 (0–1) | 0.0 (0–0) / 9.0 (5–15) / 9.0 (5–15) | 211.0 (192–221) | 5.0 (4–6) | 4.0 (4–4) | 59.5% | 100.0% (94.6%) | 81.1% | 75.7% | 35.1% | 35.1% | 13.5% |
| ***Genome Biology*** | 11 | 25.0 (23–32) | 18.0 (15–27) | 6.0 (5–6) / 6.0 (5–6) | 0.0 (0–0) | 0.0 (0–0) / 0.0 (0–0) / 0.0 (0–0) | 230.0 (179–267) | 5.0 (4–5) | 4.0 (4–4) | 63.6% | 36.4% (45.5%) | 54.5% | 72.7% | 18.2% | 27.3% | 0.0% |
| **Preprint (Accepted / CNS-Caliber)** | 23 | 37.0 (23–66) | 16.0 (15–23) | 5.0 (3–6) / 5.0 (4–6) | 0.0 (0–2) | 0.0 (0–0) / 0.0 (0–3) / 1.0 (0–6) | 214.0 (196–227) | 4.0 (3–5) | 4.0 (4–5) | 78.3% | 82.6% (82.6%) | 52.2% | 60.9% | 13.0% | 47.8% | 47.8% |
| **Other Top Journals** (*SA*, *PNAS*, *Adv. Mater.*, etc.) | 13 | 17.0 (13–26) | 12.0 (10–14) | 4.0 (4–6) / 5.0 (4–6) | 0.0 (0–0) | 0.0 (0–0) / 0.0 (0–0) / 4.0 (0–8) | 213.0 (204–229) | 4.0 (3–6) | 4.0 (4–4) | 61.5% | 84.6% (84.6%) | 76.9% | 84.6% | 69.2% | 7.7% | 30.8% |
| ***Nature Reviews / Trends*** | 10 | 18.0 (15–20) | 14.5 (13–16) | 3.5 (2–5) / 3.5 (2–5) | 1.0 (0–1) | 0.0 (0–0) / 0.0 (0–0) / 0.0 (0–0) | 203.0 (170–215) | 0.0 (0–0) | 4.0 (3–4) | 90.0% | 20.0% (20.0%) | 10.0% | 0.0% | 0.0% | 0.0% | 0.0% |

---

### 1.3 Article-Archetype Quantitative Profiles (`by_archetype`, N = 212)

| Article Archetype | N (% of 212) | Pages Med (IQR) | Main Figs (Card) | ED + SI Est. Med (IQR) | Abstract Words Med (IQR) | Pillars Med (IQR) | Positive Framing | Datasets Med (IQR) | Baselines Med (IQR) | Explicit Lim. % | Open Code % | Stat. Tests % | Ortho. Valid. % | Wet-Lab/Clin % | Comp. Abl. % | Scale Bench % | Dominant Fig. 1 Role |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `method_paper` | 93 (43.9%) | 23.0 (16–31) | 5.0 (4–6) | 9.0 (0–16) | 207.0 (185–222) | 5.0 (3–5) | 4.0 (4–4) | 3.0 (2–5) | 2.0 (0–3) | 62.4% | 84.9% | 67.7% | 73.1% | 22.6% | 25.8% | 23.7% | `method_workflow` (75/93) |
| `foundation_model_paper` | 43 (20.3%) | 27.0 (22–46) | 5.0 (4–6) | 7.0 (0–11) | 207.0 (189–219) | 4.0 (3–5) | 4.0 (4–5) | 3.0 (2–6) | 1.0 (1–2) | 62.8% | 90.7% | 72.1% | 62.8% | 27.9% | 48.8% | 27.9% | `method_workflow` (31/43); `paradigm+results` (7/43) |
| `biological_discovery_paper` | 23 (10.8%) | 27.0 (19–40) | 6.0 (5–7) | 7.0 (0–13) | 205.0 (162–219) | 6.0 (5–7) | 4.0 (4–5) | 2.0 (1–3) | 0.0 (0–1) | 39.1% | 73.9% | 95.7% | 91.3% | 91.3% | 8.7% | 0.0% | `bio_problem+atlas` (11/23) |
| `review_or_perspective` | 18 (8.5%) | 18.0 (14–23) | 3.5 (2–5) | 0.0 (0–0) | 192.5 (140–215) | 0.0 (0–4) | 4.0 (3–4) | 0.0 (0–0) | 0.0 (0–0) | 77.8% | 27.8% | 16.7% | 0.0% | 0.0% | 0.0% | 0.0% | `mechanism_schematic` (6/18) |
| `agent_system_paper` | 14 (6.6%) | 30.0 (22–64) | 5.0 (5–6) | 5.5 (0–13) | 212.5 (205–221) | 4.5 (4–5) | 4.5 (4–5) | 3.0 (2–4) | 1.0 (1–2) | 92.9% | 92.9% | 50.0% | 78.6% | 35.7% | 57.1% | 35.7% | `method_workflow` (14/14, **100%**) |
| `resource_atlas_paper` | 13 (6.1%) | 22.0 (17–35) | 6.0 (5–7) | 7.0 (0–10) | 191.0 (152–227) | 6.0 (5–7) | 4.0 (4–5) | 2.0 (2–3) | 0.0 (0–0) | 61.5% | 84.6% | 84.6% | 76.9% | 53.8% | 0.0% | 0.0% | `bio_problem+atlas` (6/13); `method_workflow` (6/13) |
| `benchmark_paper` | 8 (3.8%) | 23.0 (20–33) | 5.5 (5–6) | 9.0 (6–17) | 206.0 (199–213) | 4.5 (4–5) | 3.5 (3–4) | 4.5 (3–50) | 10.5 (5–18) | 100.0% | 100.0% | 75.0% | 62.5% | 25.0% | 12.5% | 25.0% | `benchmark_summary` (5/8) |

---

### 1.4 Domain-Stratified Writing & Evidence Calibration (`by_domain`, N = 212)

| Domain Tag | N | Pages Med (IQR) | Main Figs (Card) | Pillars Med (IQR) | Datasets Med (IQR) | Baselines Med (IQR) | Explicit Lim. % | Open Code % | Stat. Tests % | Ortho. Valid. % | Wet-Lab / Clin % | Comp. Abl. % | Scale Bench % |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `spatial_omics` | 70 | 23.0 (17–32) | 5.0 (4–6) | 5.0 (4–5) | 4.0 (3–5) | 1.0 (0–3) | 67.1% | 87.1% | 68.6% | 71.4% | 14.3% | 22.9% | 22.9% |
| `wetlab_biology_discovery` | 26 | 28.5 (19–40) | 6.0 (5–7) | 6.0 (5–7) | 2.0 (2–2) | 0.0 (0–1) | 38.5% | 65.4% | 92.3% | 88.5% | 92.3% | 7.7% | 0.0% |
| `genomics_protein_fm` | 23 | 24.0 (18–37) | 5.0 (4–6) | 4.0 (3–5) | 2.0 (1–3) | 1.0 (1–2) | 52.2% | 82.6% | 60.9% | 78.3% | 8.7% | 39.1% | 17.4% |
| `ai4science_agent` | 17 | 29.0 (22–53) | 5.0 (5–6) | 5.0 (4–5) | 3.0 (2–4) | 1.0 (1–2) | 94.1% | 94.1% | 52.9% | 70.6% | 29.4% | 47.1% | 29.4% |
| `single_cell_foundation` | 17 | 25.0 (23–37) | 5.0 (4–6) | 5.0 (4–5) | 4.0 (2–6) | 2.0 (1–2) | 64.7% | 76.5% | 64.7% | 47.1% | 0.0% | 29.4% | 41.2% |
| `pathology_medical_imaging` | 17 | 25.0 (20–35) | 5.0 (4–5) | 4.0 (3–4) | 3.0 (3–8) | 2.0 (0–3) | 70.6% | 94.1% | 70.6% | 64.7% | 70.6% | 52.9% | 11.8% |
| `drug_discovery_multiomics` | 10 | 20.5 (15–30) | 6.0 (5–6) | 6.0 (5–6) | 2.5 (1–3) | 1.5 (0–2) | 70.0% | 90.0% | 80.0% | 70.0% | 70.0% | 30.0% | 0.0% |
| `ml_theory_or_general_ai` | 6 | 19.0 (13–23) | 4.0 (3–6) | 3.5 (2–5) | 2.0 (1–3) | 1.5 (1–3) | 50.0% | 66.7% | 66.7% | 16.7% | 0.0% | 33.3% | 50.0% |
| `neuroscience_bci` | 6 | 16.0 (12–27) | 4.0 (4–5) | 3.5 (0–4) | 1.0 (0–2) | 0.5 (0–1) | 83.3% | 50.0% | 50.0% | 50.0% | 66.7% | 16.7% | 33.3% |
| `other` | 20 | 19.5 (14–27) | 5.0 (3–6) | 4.0 (0–5) | 1.0 (0–2) | 0.0 (0–2) | 70.0% | 70.0% | 50.0% | 45.0% | 20.0% | 5.0% | 10.0% |

---

## 2. Empirical Writing & Rhetorical Craft Patterns (Paper-ID Grounded)

### 2.1 Title Architecture & The "Colon Gradient"

Deterministic title auditing across all 212 records (`corpus_metrics.jsonl` + `journal_cards.jsonl`, 0 header artifacts) reveals a stark prestige gradient in **colon usage (`Acronym: subtitle`)**:

- **Colon rate drops 10× from flagship preprints to CNS main journals**:
  - `T5_顶级机构CNS级前沿预印本`: **14/22 (63.6%)** (`bioRxiv (CNS-caliber)`: **14/20, 70.0%**)
  - `T3_综合大刊与生信旗舰_NC_SA_GB`: **19/50 (38.0%)** (`Genome Biology`: **9/11, 81.8%**; `Nature Communications`: **11/37, 29.7%**)
  - `T4_已录用顶刊预印本`: **6/19 (31.6%)**
  - `T2_CNS旗舰大子刊`: **21/72 (29.2%)** (`Nature Methods`: **14/33, 42.4%**; `Nature Medicine`: **1/8, 12.5%**; `Nature Biotechnology`: **0/10, 0.0%**)
  - `T1_CNS主刊`: **3/49 (6.1%)** — and **0/28** published *Nature* primary research articles (`J029` is a Perspective; `J173` is a T4 preprint), **0/8** *Science* papers, and only **1/12** published *Cell* primary research articles (`J002` `Tahoe-100M: ...`, a flagship resource atlas; `J009` is a Review).
- **Actionable Rule**: Before submitting a bioRxiv/arXiv draft to *Nature*, *Science*, *Nature Biotechnology*, or *Nature Medicine*, **remove the colon and fold the acronym either to the end (`... with ModelName`) or into the Abstract**. Keep `Acronym: subtitle` for *Genome Biology*, *Nature Methods* toolboxes, and *Nature Communications* software releases.

#### Six Verified Top-Journal Title Formulas

| Formula | Best Venues & Archetypes | Corpus Exemplars (Paper IDs) |
| :--- | :--- | :--- |
| **1. Declarative Active-Verb Finding** (`Subject + causal verb + biological object`) | *Nature*, *Cell*, *Science*, *Nat. Genet.*, *NC* (Discovery) | `J035` *Substrate-induced condensation activates plant TIR domain proteins*; `J036` *Bacterial pathogens deliver water- and solute-permeable channels to plant cells*; `J037` *CHIT1-positive microglia drive motor neuron ageing in the primate spinal cord*; `J040` *Genome editing of a rice CDP-DAG synthase confers multipathogen resistance*; `J047` *Nucleotide metabolic rewiring enables NLRP3 inflammasome hyperactivation in obesity*; `J001`, `J011`, `J157` |
| **2. Capability Claim + `with ModelName`** (`Task/Scale + with + Acronym`) | *Nature*, *Science*, *Nat. Methods*, *Nat. Biotech.*, *NC* (FM / Method) | `J033` *Accurate structure prediction of biomolecular interactions with AlphaFold 3*; `J019` *Genome modelling and design across all domains of life with Evo 2*; `J048` *Sequence modeling and design from molecular to genome scale with Evo*; `J093` *Deciphering spatial domains from spatial multi-omics with SpatialGlue*; `J160` (*GraphST*); `J198` (*TERRA*); `J205` (*State*) |
| **3. Conceptual Metaphor / Grand-Scale Hook** | *Cell*, *Science*, *Nature* (Paradigm shift / Resource) | `J006` *Spatiotemporal modeling of molecular holograms*; `J188` *Simulating 500 million years of evolution with a language model*; `J201` *A Cross-Species Generative Cell Atlas Across 1.5 Billion Years of Evolution: The TranscriptFormer Single-cell Model*; `J055` *Deep-learning-enabled antibiotic discovery through molecular de-extinction* |
| **4. `Acronym: concise capability scope`** | *Genome Biology*, *Nat. Methods*, *NC*, Preprints (Tool / Agent) | `J140` *MuSpAn: a toolbox for multiscale spatial analysis*; `J153` *MENDER: fast and scalable tissue structure identification...*; `J085` *GeneAgent: self-verification language agent...*; `J080` *CellVoyager...*; `J088` *Space-map...*; `J123` *RNA2seg...*; `J194` *ChatSpatial...*; `J199` *OmicOS...*; `J002` *Tahoe-100M...* |
| **5. Calibrated Humility (`Toward(s) ...` / `An operational ...`)** | *Nature*, *Cell*, *Nat. Methods*, CNS Preprints (FM / Agent / Perspective) | `J099` *scGPT: toward building a foundation model...*; `J007` *Toward a foundation model of causal cell and tissue biology...*; `J018` *An operational perturbation proteomics-based virtual cell model*; `J191` *Towards an AI co-scientist*; `J192` *Towards End-to-End Automation of AI Research* |
| **6. Named System + Active Verb + Concrete Deliverable** | *Nature*, *Science* (AI4Science Agent / Clinical) | `J028` *The Virtual Lab of AI agents designs new SARS-CoV-2 nanobodies*; `J026` *Detecting hallucinations in large language models using semantic entropy*; `J052` *Bevacizumab plus erlotinib in Chinese patients... (ARTEMIS-CTONG1509): A multicenter phase 3 study* |

---

### 2.2 Abstract Rhetorical Moves & Word-Budget Discipline

Across all 212 papers, Abstract length clusters tightly around **206.5 words (IQR 185–221)**, with a **median of 4.0 rhetorical moves (IQR 4.0–5.0)** (`5` moves: 84/212; `4` moves: 67/212; `3` moves: 27/212). Two major venue exceptions demand explicit budgeting:
- ***Cell*** compresses the Summary to **152.0 words (IQR 140–158)** (`J001` 152w, `J002` 152w, `J003` 152w, `J011` 151w, `J012` 152w, `J013` 128w), offloading visual framing and bullet escalation to the mandatory **Highlights (4 bullets) + In brief + Graphical Abstract** triad (`J005`, `J050`).
- ***Genome Biology*** permits longer structured abstracts at **230.0 words (IQR 179–267)** (`J123` 254w, `J127` 267w, `J128` 255w, `J129` 288w).

#### The Canonical 5-Move Top-Journal Abstract Blueprint
1. **Move 1 — Broad Domain Premise (1–2 sentences)**: Establish universal biological, clinical, or scientific stakes—never start with your method name (`J035`, `J036`, `J041`, `J045`).
2. **Move 2 — Sharpened Gap / Structural Tension (1 sentence)**: Pinpoint *why* current paradigms structurally fail (e.g., length vs. resolution trade-off `J175`; data explosion vs. human expert supply `J045`; GWAS linkage disequilibrium + low-throughput experiments `J103`; single-protein sequences missing genomic context `J152`).
3. **Move 3 — Core Contribution Pivot (`Here we ...` / `We present ...`, 1–2 sentences)**: Note the house-style marker shift across tiers: `"Here[,] we ..."` appears in **46.9%** of `T1_CNS主刊` and **44.4%** of `T2_CNS旗舰大子刊` abstracts, declining to **34.0%** in `T3` and **31.6%–31.8%** in `T4–T5` preprints (which favor `"We present/introduce/develop"`).
4. **Move 4 — Quantified Proof & Orthogonal/Biological Payoff (2–3 sentences)**: Pair concrete scale/gain anchors with named biological or clinical findings (`J028`, `J055`, `J154`, `J173`, `J198`).
5. **Move 5 — Field-Level Transferability / Open-Resource Synthesis (1 sentence)**: Close with an outward-facing horizon, ecosystem unlock, or open-science asset (`J002`, `J165`, `J171`, `J173`, `J185`).

#### High-Impact Abstract Craft Devices Verified in the Corpus
- **Time-Horizon Tension**: Anchoring how long a bottleneck has defied solution immediately signals CNS significance—`"recalcitrant to mechanistic understanding for three decades"` (`J036`, *Nature*), `"dominated tabular data for the past 20 years"` (`J025`, *Nature*), `"58% identity / >500 million years of evolution"` (`J188`, *Science*).
- **Funnel Quantification**: Narrowing from universe scale to validated hits in one clean arc—`10,311,899` mined peptides → `37,176` broad-spectrum hits → `11,035` absent in extant organisms → `69` synthesized & wet-lab validated (`J055`, *Nat. Biomed. Eng.*); `1,570,263` image-mask pairs across `10` modalities and `>30` cancers → `86` internal + `60` external tasks (`J154`, *NC*); `45M` papers → `2,967` queries → `78–90%` GPT-4o hallucination eliminated → `+12%` boost when plugged into GPT-4o → `70% vs 32%` expert preference (`J173`, *Nature*).
- **Parallel Multi-Scale Anchors**: Structuring dense foundation-model payoffs with symmetrical signposts—`"At the cell level ... At the gene level ... At the neighborhood level ..."` (`J198`, TERRA) or `"MENDER's identification power ... scalability ... discriminative power"` (`J153`, *NC*).
- **Triple-Negation Zero-Shot Punch**: `"no data labelling, model training or fine-tuning"` (`J023`, *Nature* UCE)—eliminates ambiguity around zero-shot claims in 7 words.
- **Reversal / Contrarian Pivot**: Framing against field orthodoxy—`"not merely correlative ... causally determine"` (`J046`, *Science*); `"Although secreted BMP1 acts on both tumor and stromal cells, only cancer-cell-derived cleavage suppresses malignancy"` (`J167`, *NC*); `"Critically, we show that models trained only on dissociated data fail to recover..."` (`J096`, *Nat. Methods*); questioning whether GNN/Bayesian complexity improves spatial domain accuracy (`J153`, *NC*).
- **Micro-Budget Speed-vs-Accuracy Contrast**: `"In 2.8 s, TabPFN outperforms an ensemble of the strongest baselines tuned for 4 h"` (`J025`, *Nature*); `39%–1,083%` accuracy gain and `4.6–666.0×` speedup (`J091`, *Nat. Methods*); `60×` speedup enabling a `617M`-structure metagenomic atlas (`J189`, *Science*).

---

### 2.3 Results Pillar Counts, Subheading Reality & Figure-Title Causality

- **Results Pillar Calibration**: The global median is **5.0 pillars (IQR 3–5)**, mapping almost 1:1 onto **5.0 main figures (IQR 4–6)**. However, venue calibration varies sharply:
  - ***Nature*** (`4.0`, IQR `4–5`) and ***Nature Methods*** (`4.0`, IQR `3–5`) reward tight 4–5 pillar arcs backed by deep Extended Data (`9.0` ED figs median in *Nature*; `11.0` ED+SI est. in *Nature Methods*).
  - ***Nature Communications*** (`5.0`, IQR `4–6`) and ***Genome Biology*** (`5.0`, IQR `4–5`) expect 5–6 main figures (`main_fig_card` median `6.0`) plus substantial Supplementary Figures (`9.0` median in *NC*).
  - ***Cell*** runs longest at **7.0 pillars (IQR 6–7)** and **7.0 main figures (IQR 6–7)** (`J001`, `J003`, `J005`, `J006`, `J008`, `J012`, `J014`, `J015`), delivering full multi-layered biological/mechanistic arcs in the main text.
- **Subheading Style Audit & Critical Methodological Note**:
  - In `journal_phase2_stats.json`, `subheading_styles` across N = 212 records as: `none`: **189 (89.2%)**, `topic_noun_phrase`: **12 (5.7%)**, `mixed`: **7 (3.3%)**, `claim_driven_sentence`: **4 (1.9%)**.
  - **Do NOT misread `none: 89.2%` as "top journals never use subheadings"**: deterministic inspection of `corpus_metrics.jsonl` confirms that published two-column journal PDFs often style Results subheadings as unnumbered bold inline headers that automated PDF heading parsers omit from `section_headings` (whereas *Science* and short *Nature* articles also genuinely run continuous unheaded Results prose, e.g., `J049`). Where Results subheadings were captured verbatim (23 papers across T1/T3/T4/T5), `topic_noun_phrase` (`J020`, `J141`, `J165`, `J171`, `J175`, `J180`, `J185`, `J194`, `J202`) and `mixed` (`J016`, `J018`, `J030`, `J126`, `J184`, `J191`) dominate published/accepted papers, while pure `claim_driven_sentence` subheadings cluster in fast-moving `T5` CNS-caliber preprints (`J196`, `J198`, `J199`, `J200`).
  - **The Universal CNS Backbone — Declarative Main-Figure Titles**: Even when inline subheadings are short noun phrases or absent, top-journal main figures carry **crisp 10–15 word declarative lead sentences** (`avg_caption_words`: `11.8` in T1, `12.1` in T2, `14.0` in T3) that read end-to-end as an unbroken causal argument (`J035` 4-fig causal chain; `J042` *"Geneformer boosted/encoded/revealed..."*; `J019` *"Evo 2 predicts/enables/reveals..."*; `J047`; `J074` *"Virchow enables..."*; `J199` *"establishes/improves/enables/composes/converts"*). **Practical rule**: Every Results subsection heading *and* every Main Figure bold title must independently convey its scientific claim, while matching venue tone (concise noun-phrase or claim-verb hybrid in *Nature*/*NC*/*GB*; pure declarative figure titles across all venues).
- **Main Tables Are Rare and Purpose-Built (`0.0`, IQR `0–1`)**: Only *Nature* (`1.0`, IQR `0–1`), *Nature Reviews/Trends* (`1.0`, IQR `0–1`), and `pathology_medical_imaging` (`1.0`, IQR `0–1`) routinely include a main table. When used, Table 1 serves a surgical trust function—not a raw metric dump: hyperparameter transparency (`J030`), human-vs-agent wall-clock audit (`J016`), supported scientific query catalog (`J021`), clinical trial baseline/AE balance (`J052`), patient dosing log (`J038`), method-to-figure mathematical index (`J140`), or chemical ring-validity audit (`J136`).

---

### 2.4 Positive Framing vs. Limitations Placement

#### Empirical Calibration of Positive Framing (1–5 Scale)

| Tier / Archetype | Positive Framing Med (IQR) | Score = 5 Share | Score = 4 Share | Score = 3 Share | Editorial Interpretation |
| :--- | :---: | ---: | ---: | ---: | :--- |
| `T1_CNS主刊` (n = 49) | **5.0 (4–5)** | 53.1% (26) | 42.9% (21) | 4.1% (2) | Assertive paradigm elevation; every problem is framed as a fundamental field bottleneck |
| `T2_CNS旗舰大子刊` (n = 72) | **4.0 (4–4)** | 15.3% (11) | 68.1% (49) | 16.7% (12) | Strong positive framing tempered by methodical technical scope |
| `T3_综合大刊与生信旗舰` (n = 50) | **4.0 (4–4)** | 8.0% (4) | 72.0% (36) | 20.0% (10) | Balanced, reproducible engineering/biological framing |
| `T4` / `T5` Preprints (n = 19 / 22) | **4.0 (4–5)** | 36.8% / 31.8% | 57.9% / 63.6% | 5.3% / 4.5% | CNS-aspirational framing (watch for overclaiming before peer review) |
| `benchmark_paper` (n = 8) | **3.5 (3–4)** | — | — | — | Deliberately sober, neutral voice builds benchmark authority (`J069`, `J086`, `J202`) |

#### Limitations Prevalence & Exact Structural Placement (`journal_phase2_stats.json`)

| Venue Family / Archetype | N | Explicit Limitations % | `discussion_final_paras` | `dedicated_section` | `methods_or_footnote` | `absent` |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **`ALL_JOURNALS`** | **212** | **64.6%** | **98 (46.2%)** | **35 (16.5%)** | **4 (1.9%)** | **75 (35.4%)** |
| ***Cell*** | 15 | **93.3%** | 2 (13.3%) | **12 (80.0%)** | 0 (0.0%) | 1 (6.7%) |
| ***Nature Reviews / Trends*** | 10 | **90.0%** | 3 (30.0%) | **6 (60.0%)** | 0 (0.0%) | 1 (10.0%) |
| **Preprint (Accepted / CNS-Caliber)** | 23 | **78.3%** | 9 (39.1%) | 7 (30.4%) | 2 (8.7%) | 5 (21.7%) |
| **Other CNS Flagship Subjournals** | 31 | **71.0%** | **19 (61.3%)** | 3 (9.7%) | 0 (0.0%) | 9 (29.0%) |
| ***Genome Biology*** | 11 | **63.6%** | **7 (63.6%)** | 0 (0.0%) | 0 (0.0%) | 4 (36.4%) |
| ***Nature Methods*** | 33 | **60.6%** | **19 (57.6%)** | 1 (3.0%) | 0 (0.0%) | 13 (39.4%) |
| ***Nature Communications*** | 37 | **59.5%** | **21 (56.8%)** | 0 (0.0%) | 1 (2.7%) | 15 (40.5%) |
| ***Nature*** | 31 | **45.2%** | 11 (35.5%) | 3 (9.7%) | 0 (0.0%) | 17 (54.8%) |
| ***Science*** | 8 | **37.5%** | 3 (37.5%) | 0 (0.0%) | 0 (0.0%) | 5 (62.5%) |
| *Archetype*: `benchmark_paper` | 8 | **100.0%** | **8 (100.0%)** | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| *Archetype*: `agent_system_paper` | 14 | **92.9%** | **9 (64.3%)** | 4 (28.6%) | 0 (0.0%) | 1 (7.1%) |
| *Archetype*: `biological_discovery_paper` | 23 | **39.1%** | 3 (13.0%) | 6 (26.1%) | 0 (0.0%) | 14 (60.9%) |

**Key Strategic Takeaway**:
- **Never treat limitations as one-size-fits-all**: *Cell* mandates a dedicated `Limitations of the study` section (**80.0%** dedicated; `J001`, `J002`, `J012`, `J050`, `J053`), whereas *Nature Communications*, *Nature Methods*, *Genome Biology*, and *Nature* subjournals overwhelmingly fold limitations cleanly into the **final 1–2 paragraphs of Discussion** (`56.8%–63.6%`).
- **The "Limitations as Authority" Master Move**: For frontier AI/foundation/agent papers facing intense skepticism, turning limitations into structured empirical evidence disarms reviewers completely—e.g., *AlphaFold 3* elevating **"Model limitations" to Main Fig. 5** (`J033`, *Nature*), *GeneAgent* pairing a dedicated Limitations section with categorized **Error Analysis** distinguishing database-coverage false rejections from tool-mismatch false approvals (`J085`, *Nat. Methods*), and *Cell* `J001` explicitly naming diet-model confounders (insulin resistance, microbiome, organ cross-talk) before converging on causal drivers.

---

### 2.5 Standout Prose Techniques Extracted Across Tiers

1. **Physical / Geometric Intuition Metaphors**: Translate opaque math into immediate scientific intuition—spatial gene expression as a **topographic elevation map** with **isodepth** contours and **slope gradients** (`J184`, *Nat. Methods*); 3D spatial reconstruction as **molecular holograms** and **morphometric vector fields** (`J006`, *Cell*); single-cell spatial alignment as **search and match** (`J101`, *Nat. Methods*); software boilerplate as **implementation tax** (`J194`, bioRxiv); cross-species foundation models as a **virtual instrument** (`J201`, bioRxiv).
2. **Problem-First Motivation Figures**: Open with an empirical diagnosis of *why* existing pipelines fail before showing your architecture—`J129` (*GB*) dedicates **Fig. 1** to noisy public segmentation labels to justify recursive training; `J079` (*Nat. Methods*) uses **Figs. 1–2** to expose reporting inconsistencies and biased manual ground truth before proposing consensus clustering; `J040` (*Nature*) quantifies the `~20-fold` yield penalty of the natural `rbl1` mutant to motivate precision allele editing (`RBL1Δ12`).
3. **Reframing Objective Constraints as Principled Advantages**:
   - Limited proprietary WSI access → prove long-tail morphological redundancy defeats brute-force data scaling, positioning public-data curation as superior data efficiency (`J196`, bioRxiv).
   - Non-optimal theoretical keyboard layout (QWERTY vs. DVORAK) → leverage pre-injury touch-typing muscle memory for fast calibration and eyes-free typing (`J108`, *Nat. Neurosci.*).
   - Modest clinical BCI sample size → highlight superior decoding under modest training data and compute (`J170`, *Sci. Adv.*), or pair `n = 10` patients with 24-week dense longitudinal LFP + MRI + facial-expression triangulation (`J038`, *Nature*).
4. **Pre-Emptive Methodological Candor**:
   - Explicitly declare `"unadjusted, should be interpreted as a prognostic association"` on univariate Cox survival models (`J198`, TERRA).
   - Reject combinatorial p-hacking openly: *"avoiding exhaustive screening"* in favor of 6 literature-grounded dual-marker pairs (`J072`, *Nat. Med.*).
   - Report global null stability before zooming into hits: out of `4,148` quantified phosphoproteins, no global shift occurs—only `250` up / `126` down specific peptides (`J011`, *Cell*).
   - Disclose exact context of evaluations: noting human preference is subjective rather than ground truth (`J191`, arXiv) and disclosing a workshop's `70%` acceptance rate (`J192`, arXiv).
5. **Ecosystem-Unlock & Beyond-Original-Study Hooks**:
   - Position a core module as **"unlocking existing scRNA-seq downstream tools"** (`J165`, *NC*) or porting legacy external packages into reusable agent skills (`J199`, OmicOS).
   - Demonstrate **"resolving finer cortical layers than the original study"** (`J093`, *Nat. Methods*), **"correcting ambiguous historical single-omics clusters"** (`J059`, *Nat. Biotech.*), or **"uncovering biological signals masked in gene-level analysis"** (`J043`, *Nature*).

---

### 2.6 Reviewer-Proofing Signals: Fair Controls & Statistical Rigor Matrix

Across all 212 cards, **533 fair-control signals** (present in 212/212 cards) and **466 statistical-rigor signals** (present in 210/212 cards) cluster into six recurring reviewer-proofing defenses:

| Reviewer Attack Vector | Empirical Prevalence (All / Key Segment) | Gold-Standard Defense Pattern (Paper-ID Cited) |
| :--- | :--- | :--- |
| **1. Unfair Baseline / Prompt / Compute Budget** | `baselines` Med `1.0` (`2.0` NC/GB/Nat. Methods; `10.5` Benchmarks) | Give specialist U-Net/DeepLabV3+ identical bounding-box prompt masks and full 500-epoch A100 training (`J154`, *NC*); compare 2.8 s inference against 4 h tuned SOTA ensemble + publish full search spaces (`J025`, *Nature*); enforce identical MECN/resolution grids (`J164`, *NC*) and community-standard platform KNN (`k=6/8/15`, `J126`, *GB*); unify MSA depth metric across AF3 and AF-M 2.3 (`J033`, *Nature*); leave inapplicable method-dataset cells blank instead of penalizing (`J144`, *NC*). |
| **2. "Did Pretraining / Agent / Architecture Actually Help?"** | `component_ablation`: **26.4%** overall (**57.1%** Agents, **48.8%** FMs, **35.1%** NC) | Include matched-architecture **`from scratch`** control (`J099`, *Nat. Methods*; `J069`, *Nat. Mach. Intell.*); isolate framework gains by plugging your retrieval/loop onto a commercial flagship (`OPENSCHOLAR-8B` + `GPT-4o + OPENSCHOLAR` `+12%`, `J173`, *Nature*); compare against **Best-of-N same-compute sampling** (`J017`, *Nature*), **dissociated-only pretraining** (`J096`), **unimodal ablations** (`J024`, `J051`), **non-spatial Seurat control** (`J160`), and **perturbation-mean baseline** (`J205`); elevate full engineering ablations to a dedicated Main Figure (`J175`). |
| **3. Data Leakage / Benchmark Circularity** | `orthogonal_validation`: **67.0%** overall (**87.5%** *Science*, **77.4%** *Nature*, **75.7%** *NC*, **91.3%** Discovery) | Zero-leakage benchmark construction: agent sees **only paper Background** to predict analyses (`CellBench`, `J080`, *Nat. Methods*); **rolling temporal validation** (`J017`); **held-out genes/chromosomes** (`J103`, `J175`); **strict zero-shot unseen tissues/species** (`J023`, `J198`, `J201`, `J205`); **external third-party benchmark** (`BixBench`, `J054`); **non-circular physical/wet-lab orthogonality** (H&E/IF/IHC `J058`, `J060`, `J165`; correlative 3D FIB-SEM `J049`; ITC buffer-control binding `J157`; cell-free liposome reconstitution `J036`; clinical reader studies `J030`, `J073`). |
| **4. Weak Statistical Hygiene & Metric Gaming** | `stat_test_mention`: **67.5%** overall (**83.9%** *Nature*, **81.1%** *NC*, **95.7%** Discovery) | **1,000× bootstrapping CIs** (`J074`, *Nat. Med.*); **100× spatial coordinate permutations** for empirical Type I error null (`J105`, *Nat. Methods*); **two-sided log-rank + HR + 95% CI** (`J024`, `J198`); **Wilcoxon signed-rank + ICC inter-rater reliability** (`J073`); **independent-trait meta-analysis** (`31/56` traits, `J065`); **blinded operator quantification** (`J034`); **domain-specific anti-gaming metrics** (RNA-IoU + 5th-percentile spurious-cell threshold `J123`; bad-ring chemical sanity Table 2 `J136`; citation-hallucination Table 3 `J173`; critiquing PAS/LISI/CHAOS limits `J153`). |
| **5. Scalability, Runtime & Failure Opacity** | `scalability_bench`: **19.3%** overall (**45.5%** T5, **35.7%** Agents, **27.3%** *Nat. Methods*) | Dedicate a numbered Results section or Main Figure to **runtime, memory, and cost efficiency** (`J185` Sec 2.4; `J153` Fig. 4 million-cell scaling; `J199` Fig. 2 accuracy × cost × robustness; `J208` Fig. 3 reasoning efficiency); report exact compute/GPU specs (`J025`, `J152`, `J196`) and containerization (`Docker` per tool, `J054`). |
| **6. Reproducibility, Exclusion & Biosafety Transparency** | `code_or_data_link`: **82.5%** overall (**100.0%** *NC*, **90.9%** *Nat. Methods*, **90.3%** *Nature*) | Explicitly report **excluded files/clusters** (`689` low-ID raw files `J018`; Leiden clusters `20–25` `J140`; sample flow diagram `J141`); document **biosafety/corpus decontamination checklists** (`19` viral families / `12` orders excluded, `J048`); disclose **exact software versions** (`J021`) and **antibody RRIDs/doses** (`J020`); provide Source Data + Nature Reporting Summary (`J035`, `J040`, `J041`). |

---

## 3. Venue-Specific Writing Playbooks

### Playbook A: *Nature* (`n = 31` in venue family)
- **Empirical Spec**: `25.0 (22–33)` total pages | `15.0 (15–15)` main pages | `5.0 (4–5)` main figs | `1.0 (0–1)` main table | **`9.0 (5–10)` Extended Data figs** (`10.0` ED+SI est.) | `210.0 (197–226)` abstract words | `4.0 (4–5)` results pillars | Positive framing **`5.0 (4–5)`** | Stat tests **83.9%** | Orthogonal validation **77.4%** | Wet-lab/clinical **54.8%** | Code/data **90.3%** | Explicit limitations **45.2%** (`35.5%` Discussion final paras, `9.7%` dedicated).
- **Editorial Voice & Title**: Zero colons in published primary research titles (`0/28` T1 research articles). Lead with a bold declarative biological finding (`J035`, `J036`, `J037`, `J040`) or broad capability + `with ModelName` (`J019`, `J033`).
- **Structural Rhythm**: Keep the main story ultra-tight (**4–5 figures**) and offload every secondary cohort, subgroup breakdown, hyperparameter table, and mechanistic control into **Extended Data (5–10 figs)** (`J030` 4 main + 10 ED; `J023` 4 main + 10 ED; `J036` 4 main + 9 ED).
- **Abstract Signature**: Classic *Nature* 4-move arc pivoting on `"Here we show/present ..."` (`~200–225` words), anchoring a macro problem (30-year mystery `J036`, global food security `J041`, 20-year tabular dominance `J025`, clinical pathology copilot `J030`) directly to concrete empirical deliverables.
- **High-Leverage Moves**: Pair computational/AI systems with a **physical/clinical proof** (wet-lab 92 nanobodies `J028`, in vitro RPE phagocytosis `J016`, pathologist reader study `J030`, clinical PFS stratification `J024`). For flagship models, consider elevating limitations to a dedicated evidence pillar (`J033` Fig. 5).

### Playbook B: *Cell* (`n = 15`; plus Cell Press Flagships *Cancer Cell* / *Developmental Cell*)
- **Empirical Spec**: **`36.0 (30–46)`** total pages | `15.0 (14–19)` main pages | **`7.0 (6–7)` main figs** | `0.0 (0–0)` main tables | **`152.0 (140–158)` abstract words** | **`7.0 (6–7)` results pillars** | Positive framing **`5.0 (4–5)`** | **Explicit limitations 93.3% (80.0% dedicated `Limitations of the study` section!)** | Graphical abstract present in `13.3%` of parsed digests (mandatory at Cell Press production alongside Highlights + In brief).
- **Editorial Voice & Package**: Compress the Summary ruthlessly to **~150 words** (`J001`, `J002`, `J003`, `J011`, `J012`), and engineer the **4-bullet Highlights + In brief + Graphical Abstract** as an escalating narrative hook (`J005`, `J050`).
- **Structural Rhythm**: Unlike *Nature*'s 4–5 fig sprint, *Cell* rewards **6–7 deeply developed main figures** tracing a complete mechanistic, evolutionary, or translational arc (e.g., Target → Small molecule → Small animal → Lethal pig model → Phase I FIH trial `J005`; Cross-species multi-omics → Human prognosis → Epigenetic/genetic validation → Human TMA spatial niche `J001`; 8M-cell 3D atlas → Alignment SOTA → ZLI signaling → Heart vector fields → Interactive viewer `J006`).
- **Mandatory House Element**: Always write a crisp, dedicated **`Limitations of the study`** subsection immediately before STAR Methods / Resource Availability—candidly bounding model confounders (`J001`), phylogenetic sampling (`J012`, `J013`), or in vitro-to-tissue gaps (`J007`), while reiterating why core causal conclusions hold.
- **Computational Tools at *Cell***: Pure benchmark scores will desk-reject; beat SOTA by Figs. 2–3, then spend Figs. 4–7 answering flagship developmental, evolutionary, or clinical biology questions (`J006`, `J008`, `J050`).

### Playbook C: *Science* (`n = 8`)
- **Empirical Spec**: `25.0 (19–54)` total pages | `14.5 (11–15)` main pages | `4.5 (4–6)` main figs | `0.0 (0–0)` main tables | `205.0 (196–226)` abstract words | `4.5 (4–6)` results pillars | Positive framing `4.0 (4–5)` | **Orthogonal validation 87.5%** | **Wet-lab/clinical 62.5%** | Explicit limitations `37.5%` (embedded in Discussion, `0%` dedicated section).
- **Editorial Voice & Title**: **0/8** *Science* papers use colons. Favor razor-sharp causal statements (`J047`), grand-scale claims (`J048`, `J188`, `J189`), or compact conceptual actions (`J045`, `J046`, `J049`).
- **Structural Rhythm**: Highest information density per page (`J049`: 6 pages carrying 6 main figures + 28+ Supp Figs; `J188`: 131-word abstract + 4 main figures). Minimize prose scaffolding and let **unbroken causal figure progression** carry the argument.
- **High-Leverage Moves**:
  - Translate computational numbers into **universal biological currency** (58% sequence identity → *"500 million years of evolution"* + synthesized esmGFP spectroscopy `J188`; 60× folding speedup → *617M-structure metagenomic atlas* `J189`).
  - Pre-empt "merely correlative" critiques in the very first sentences (`"not merely correlative ... causally determine"`, `J046`).
  - Anchor discovery/tool claims with **multi-scale physical orthogonality** (3D FIB-SEM ultrastructure `J049`; human primary CD14+ rescue + 24-week HFD conditional KO `J047`; 3-round autonomous ΔΔG optimization + real cloning benchmarks `J045`).

### Playbook D: *Nature Methods* (`n = 33`; plus *Nat. Biotech.* / *Nat. Med.* / *Nat. Biomed. Eng.*)
- **Empirical Spec (*Nature Methods*)**: `24.0 (20–32)` total pages | **`11.0 (10–13)` main pages (tightest main text!)** | `5.0 (4–6)` main figs | `0.0 (0–0)` main tables | `3.0 (0–8)` ED figs + `5.0 (0–12)` Supp figs (**`11.0 (7–15)` ED+SI est.**) | `204.0 (190–214)` abstract words | `4.0 (3–5)` pillars | Datasets **`4.0 (3–5)`** | Baselines **`2.0 (0–3)`** | Code/data **90.9%** | Orthogonal validation **69.7%** | **Scalability bench 27.3%** | Wet-lab/clinical **9.1%** (pure computational methods thrive here when rigorously benchmarked!) | Explicit limitations **60.6%** (`57.6%` Discussion final paras).
- **Editorial Voice & Title**: `Acronym: capability` is well accepted (**42.4%** colon rate in *Nature Methods*, e.g., `J080`, `J085`, `J088`, `J099`, `J185`), though *Nature Biotechnology* (`0/10` colons, `J056`–`J060`) and *Nature Medicine* (`1/8` colons, `J072`–`J074`) prefer colon-free prose titles.
- **Structural Rhythm**: Keep main prose lean (**10–13 pages**, **4–5 pillars**), pushing exhaustive multi-parameter sweeps, sensitivity grids, and secondary tissue slices into **10+ Extended Data / Supplementary Figures** (`J091`, `J093`, `J101`, `J103`).
- **Four-Bar Evidence Standard for *Nature Methods***:
  1. **Cross-axis generality**: Benchmark across multiple technologies, tissues, species, or resolutions (`J091` 4-axis 6-dataset matrix; `J093` 7 baselines across epigenome/proteome + transcriptome).
  2. **Algorithmic attribution**: `from scratch` control (`J099`), dissociated-only ablation (`J096`), spatial permutation null (`J105`), or explicit runtime/memory section (`J185` Sec 2.4).
  3. **Concrete biological increment**: Show a discovery *impossible* with prior methods or finer than the original study (`J093` finer cortical layers; `J101` RIBOmap+STARmap `scRTE`; `J080` independent mouse SVZ replication `P < 0.001`; `J088` 7.5M-cell 3D reconstruction vs 2D histology).
  4. **Usability & openness**: Clean installable package/repo (**90.9%** open code), dual input support (`J088`), or containerized pipeline (`J106`).
- **Sibling Subjournal Delta**: *Nature Medicine* / *Nature Biomedical Engineering* elevate clinical/wet-lab validation (`70.6%` in `pathology_medical_imaging`, `J072` 6 NSCLC cohorts / 2,298 patients, `J074` 0.95 specimen-level AUC + 1,000× bootstrap, `J055` 69 peptides + animal model + HEK293T MTT toxicity, `J054` Dockerized agent + internal/external benchmarks).

### Playbook E: *Nature Communications* (`n = 37`) & *Genome Biology* (`n = 11`)
- **Empirical Spec Comparison**:
  - ***Nature Communications***: `16.0 (13–19)` total pages (compact!) | `14.0 (11–16)` main pages | `5.0 (5–6)` det. / **`6.0 (5–6)` card main figs** | `0.0` ED figs / **`9.0 (5–15)` Supp figs** | `211.0 (192–221)` abstract words | `5.0 (4–6)` pillars | Datasets `4.0 (2–6)` | Baselines `2.0 (0–3)` | **Code/Data Link 100.0% (Open Pkg 94.6%)** | **Stat Tests 81.1%** | **Orthogonal Valid. 75.7%** | **Comp. Ablation 35.1%** | Explicit limitations **59.5%** (`56.8%` Discussion final paras).
  - ***Genome Biology***: `25.0 (23–32)` total pages | `18.0 (15–27)` main pages (generous prose room!) | **`6.0 (5–6)` main figs** | **`230.0 (179–267)` abstract words** | `5.0 (4–5)` pillars | Datasets `3.0 (2–4)` | Baselines `2.0 (0–2)` | Orthogonal Valid. **72.7%** | Explicit limitations **63.6%** (`63.6%` Discussion final paras) | Colon titles **81.8%** (`9/11`).
- **Structural Rhythm**: Neither venue uses Extended Data; both rely on **5–6 main figures** backed by deep **Supplementary Information / Additional file 1** (`J130` Supp Figs S33–S34; `J165` 40 Supp Figs; `J136` 21 Supp Figs).
- **Winning Formula for *NC* & *GB***:
  - **Fair, task-matched baseline matrices**: Match baselines per subtask (`J160`: 7 clustering + 4 integration + 5 deconvolution + non-spatial Seurat control), enforce equal prompts/epochs (`J154`), or run systematic parameter-sensitivity Main Figures (`J126` Fig. 3).
  - **Pair benchmark wins with 1–2 "new eyes" biological/clinical figures**: Do not stop at ARI/IoU—finish with brain aging + TNBC survival stratification (`J153`), HER2 tumor 7-zone TLS analysis (`J165`), 440k-cell skin atlas (`J125`), or interactive viewer/platform delivery (`J127`, `J132`).
  - **100% Reproducibility Hygiene (*NC* gold standard)**: Every *NC* paper in the corpus (`37/37`) includes code/data availability, and top papers pair it with explicit sample-exclusion logs (`J140`, `J141`) and transparent metric critiques (`J153`).

### Bridging Note: CNS-Caliber Preprints (`T4` n = 19, `T5` n = 22) → Journal Submission
Preprints average `31.0–34.0` pages (up to `64–110` pages, `J199`, `J208`), use colon titles heavily (`63.6%` in T5), report high ablations (`45.5%`) and scalability (`45.5%`), and frequently use claim-driven Results subheadings (`J196`, `J198`, `J199`, `J200`). When converting a preprint for journal submission:
1. Strip colons from titles if targeting *Nature*, *Science*, *Nat. Biotech.*, or *Nat. Med.*;
2. Tighten main text to `11–15` pages and route auxiliary ablations/benchmarks to Extended Data (*Nature*/*Nat. Methods*) or Supplementary Information (*NC*/*GB*/*Science*);
3. Upgrade statistical testing (`T4 31.6%` / `T5 54.5%` → `75–84%` in published *Nature*/*NC*) and align Limitations placement (`dedicated` for *Cell*, `Discussion final paras` for *Nature*/*NC*/*GB*).

---

## 4. Article-Archetype Narrative & Figure Templates

### Template 1: Method Paper (`method_paper`, n = 93, 43.9%)
- **Empirical Target**: `23.0 (16–31)` pages | `5.0 (4–6)` main figs | `9.0 (0–16)` ED+SI figs | `207.0 (185–222)` abstract words | `5.0 (3–5)` pillars | `3.0 (2–5)` datasets | `2.0 (0–3)` baselines | Open code **84.9%** | Orthogonal valid. **73.1%** | Stat tests **67.7%** | Explicit lim. **62.4%** | Comp. ablation **25.8%** | Scalability **23.7%**.
- **Fig. 1 Role**: `method_workflow_plus_overview` (**75/93, 80.6%**)—or problem-first diagnosis (`J129`).
- **Canonical 5-to-6-Figure Progression**:
  1. **Fig. 1 — Conceptual Workflow & Core Mathematical/Physical Principle** (clear inputs → mechanism → outputs; `J088`, `J140`, `J160`, `J165`).
  2. **Fig. 2 — Controlled Simulation / Synthetic Ground-Truth & Parameter Robustness** (isolates failure modes without annotation noise; `J034`, `J058`, `J060`, `J126`, `J130`).
  3. **Fig. 3 — Multi-Dataset, Multi-Baseline Quantitative Benchmark** (task-matched SOTA + non-spatial/naive control + spatial/domain metrics; `J091`, `J093`, `J123`, `J160`, `J164`).
  4. **Fig. 4 — Scalability, Cross-Platform Generalization, or Component Ablation** (million-cell runtime/VRAM `J153`, input degradation stress test `J123`, cross-platform Visium/Slide-seq/Stereo-seq/imaging `J126`, `J178`).
  5. **Fig. 5–6 — Orthogonal Validation & "Old-Tools-Missed-It" Biological/Clinical Discovery** (paired H&E/IF/IHC `J058`, `J165`; finer anatomy than original study `J093`; TNBC/cancer survival `J153`, `J164`; interactive viewer `J006`, `J132`).
- **Reviewer-Proofing Must-Haves**: Equal hyperparameter/input fairness (`J164`, `J126`), domain-grounded metrics beyond raw clustering ARI (CHAOS/PAS `J165`, RNA-IoU + spurious cells `J123`), and transparent limitations in final Discussion paragraphs (`49/93`).

### Template 2: Foundation Model Paper (`foundation_model_paper`, n = 43, 20.3%)
- **Empirical Target**: `27.0 (22–46)` pages | `5.0 (4–6)` main figs | `7.0 (0–11)` ED+SI figs | `207.0 (189–219)` abstract words | `4.0 (3–5)` pillars | `3.0 (2–6)` datasets | `1.0 (1–2)` baselines | Open code **90.7%** | Stat tests **72.1%** | Orthogonal valid. **62.8%** | **Comp. ablation 48.8%** | **Scalability 27.9%** | Wet-lab/clinical **27.9%** | Explicit lim. **62.8%**.
- **Fig. 1 Role**: `method_workflow_plus_overview` (**31/43, 72.1%**) or `paradigm_plus_headline_results` (**7/43, 16.3%**, favored by flagship iterations like AlphaFold 3 `J033`, AlphaGenome `J175`, Enformer `J103`, ESMFold `J189`, ESM3 `J188`).
- **Canonical 5-Figure Progression**:
  1. **Fig. 1 — Pretraining Corpus Scale + Architecture Overview (or Paradigm + Headline Gains)** (anchor exact corpus tokens/cells/species: `112M` cells `J198`, `1.57M` pairs `J154`, `100M` cells `J180`).
  2. **Fig. 2 — Scaling Laws & Zero-Shot / Controlled Broad Benchmarks** (parameter/FLOPs/data scaling curve `J186`, `J189`, `J154`; matched-prompt or `from scratch` comparison `J099`, `J154`; paired 7B vs 40B `J019`).
  3. **Fig. 3 — Downstream Transfer Across Diverse Tasks / Clinical Cohorts** (pan-cancer + rare cancers `J074`; internal + external unseen cohorts `J154`; cell/gene/neighborhood tri-scale `J198`).
  4. **Fig. 4 — Mechanistic Interpretability (Proving It Learned Biology, Not Memorization)** (attention maps capturing operons `J152`, regulatory motifs/codons `J019`, enhancer ranking `J103`, GRNs `J099`, latent tissue organization `J023`).
  5. **Fig. 5 — Perturbation / Controllable Design / Clinical Validation + Systematic Ablations or Limitations** (in silico KO validated in real clinical drug-exposed tissue `J198`; de novo esmGFP wet-lab spectroscopy `J188`; clinical PFS/reader study `J024`, `J030`; dedicated ablation Fig. 7 `J175` or limitations Fig. 5 `J033`).
- **Reviewer-Proofing Must-Haves**: Matched-architecture `from scratch` or dissociated-only ablation (`J099`, `J096`); strict unseen zero-shot splits (`J023`, `J198`, `J201`); full compute transparency (`J025`, `J152`, `J196`); biosafety/data-decontamination disclosure when training on genomic sequences (`J048`).

### Template 3: Resource / Atlas Paper (`resource_atlas_paper`, n = 13, 6.1%)
- **Empirical Target**: `22.0 (17–35)` pages | **`6.0 (5–7)` main figs** | `7.0 (0–10)` ED+SI figs | `191.0 (152–227)` abstract words | **`6.0 (5–7)` pillars** | `2.0 (2–3)` cohorts | `0.0 (0–0)` baselines | Open code/data **84.6%** | Stat tests **84.6%** | Orthogonal valid. **76.9%** | **Wet-lab/clinical 53.8%** | Explicit lim. **61.5%**.
- **Fig. 1 Role**: Evenly split between `biological_problem_plus_atlas` (**6/13**) and `method_workflow_plus_overview` (**6/13**).
- **Canonical 6-to-7-Figure Progression** (Anti-"Data Catalog" Blueprint):
  1. **Fig. 1 — Cohort / Multiplexing Design & Technical Safeguards** (low-batch cell villages `J002`, single-animal multiplexed indexing `J171`, public+new data flow `J050`, multi-center exclusion diagram `J141`).
  2. **Fig. 2 — Global Multi-Scale Atlas & Quality/Authenticity Audit** (whole-organism/organ cell map `J013`, `J015`; gene-vs-isoform contrast `J043`; AI-discovery authenticity validation `J008` Fig. 4).
  3. **Fig. 3–4 — Lineage Trajectories, Spatial Niches, or Comparative Phylogenetic Contrasts** (adult vs larva `J015`; multi-species comparative + outgroup `J012`, `J013`; temporal 6–48 HAI gradients `J053`; immune stratification `J050`).
  4. **Fig. 5–6 — Counter-Intuitive Discovery Proof** (same-MOA drugs causing divergent cell-cycle fates vs. different-MOA convergence `J002`; novel unreported cell types confirmed by ISH `J053`; hidden isoform specificity `J043`; confocal/ATAC validation `J015`, `J171`).
  5. **Fig. 7 (Optional Capstone) — Translational / AI-Ready Downstream Value** (base-pair neural network linking atlas cis-REs to ASD noncoding mutations `J014`; bone-marrow-to-tumor orthotopic organoid model `J050`; positioning the atlas as training fuel for virtual-cell AI `J002`).

### Template 4: AI4Science Agent System Paper (`agent_system_paper`, n = 14, 6.6%)
- **Empirical Target**: **`30.0 (22–64)` pages** | `5.0 (5–6)` main figs | `5.5 (0–13)` ED+SI figs | `212.5 (205–221)` abstract words | `4.5 (4–5)` pillars | Positive framing **`4.5 (4–5)`** | `3.0 (2–4)` benchmarks/datasets | `1.0 (1–2)` baselines | **Explicit limitations 92.9%** | **Open code 92.9%** | **Orthogonal valid. 78.6%** | **Comp. ablation 57.1%** | **Scalability/cost 35.7%** | **Wet-lab/clinical 35.7%**.
- **Fig. 1 Role**: `method_workflow_plus_overview` (**14/14, 100.0%**—universal across every agent paper in the corpus!).
- **Canonical 5-to-6-Figure Progression**:
  1. **Fig. 1 — Agent Architecture, Tool/Action Space & Verification/Isolation Protocol** (PI+scientist+human loop `J028`; Dockerized tool API `J054`; schema-enforced orchestration `J194`; database self-verification `J085`; unified action space `J045`).
  2. **Fig. 2 — Controlled Quantitative Benchmarks vs. Frontier LLMs & Peer Agents** (same-model & frontier baselines GPT-4o/o3-mini/PaperQA2 `J080`, `J173`; accuracy × cost × robustness triad `J199`; zero-leakage background-only benchmark `J080`; human-vs-agent timing Table 1 `J016`).
  3. **Fig. 3 — Component Ablations, Error Calibration & Reasoning Efficiency** (IE & MR memory modules `J054`; standalone 8B vs augmented GPT-4o `J173`; confidence calibration & ruling out longer-prompt artifacts `J134`; reasoning efficiency `J208`; multi-run stability `45 Crow / 30 Falcon` `J016`).
  4. **Fig. 4 — External Generalization or End-to-End Scientific Execution** (third-party `BixBench` `J054`; 10 open-ended cloning protocols `J045`; 1:1 reproduction of published studies `J194`; porting external H&E packages into agent skills `J199`).
  5. **Fig. 5–6 — Real Scientific Discovery, Expert Blind Review, or Wet-Lab Closed Loop + Transparent Trajectory/Error Audit** (wet-lab validation of 92 nanobodies + team-meeting transcripts `J028`; dAMD drugs ripasudil/KL001 in vitro `J016`; independent external mouse SVZ notebook replication + blind expert ratings `J080`; 3-round autonomous ΔΔG optimization `J045`; categorized failure-mode Error Analysis `J085`).
- **Reviewer-Proofing Must-Haves**: Explicit human-in-the-loop boundary (`J028`), hallucination/citation audit (`J173`, `J085`), leak-proof benchmark splits (`J080`), token/cost/crash reporting (`J199`, `J208`), and mandatory Limitations (`92.9%`).

### Template 5: Biological Discovery Paper (`biological_discovery_paper`, n = 23, 10.8%)
- **Empirical Target**: `27.0 (19–40)` pages | **`6.0 (5–7)` main figs** | `7.0 (0–13)` ED+SI figs | `205.0 (162–219)` abstract words | **`6.0 (5–7)` pillars** | `2.0 (1–3)` cohorts | `0.0 (0–1)` baselines | **Stat tests 95.7%** | **Orthogonal valid. 91.3%** | **Wet-lab/clinical 91.3%** | Open code/data **73.9%** | Explicit lim. **39.1%** (highest in *Cell* `dedicated_section`, often concise/absent in *Nature*/*Science*).
- **Fig. 1 Role**: `biological_problem_plus_atlas` (**11/23, 47.8%**)—anchor the physiological/clinical phenotype *first*, before molecular dissection.
- **Canonical 4-to-7-Figure Causal Ladder**:
  1. **Phenotype / Clinical / Discovery Anchor (Fig. 1)**: Establish in vivo functional decline (`J037`), paired human/mouse pathology (`J047`), published MS re-mining (`J167`), BioID proximity screen (`J157`), or genetic mutant discovery (`J040`).
  2. **Molecular Target & Structural/Biochemical Mechanism (Figs. 2–3)**: Cryo-EM/X-ray crystal structure (`J036`, `J011`), ITC direct binding with buffer control (`J157`), cell-free liposome sufficiency (`J036`), interface mutagenesis (`J035`), or cross-species evolutionary conservation (`J047`, `J012`).
  3. **Necessity, Sufficiency & Specificity Perturbations (Figs. 3–5)**: Bidirectional KO/overexpression/cleavage-site point mutations (`J167`), conditional knockout mice on 24-week HFD (`J047`), native-promoter physiological expression (`J035`), or global-vs-specific phosphoproteome control (`J011`).
  4. **Translational / In Vivo / Cross-Species Rescue Capstone (Final Fig.)**: Chemical channel blocker stopping plant disease (`J036`), precision genome editing removing the 20× yield penalty (`J040`), primate-to-human motor neuron causal bridge (`J037`), human primary CD14+ rescue (`J047`), or FIH Phase I clinical safety (`J005`).

> **Bonus Archetype Note — Benchmark & Reusability Papers (`benchmark_paper`, n = 8, 3.8%)**:
> Median `23.0 (20–33)` pages | `5.5 (5–6)` main figs | `9.0 (6–17)` ED+SI figs | **`4.5 (3–50)` datasets** | **`10.5 (5–18)` baselines** | **Explicit lim. 100.0%** (100% in Discussion final paras) | **Open code 100.0%** | Positive framing **`3.5 (3–4)`** (deliberately neutral authority). Always open with `benchmark_summary` Fig. 1 (`5/8`), adopt standardized protocols (`Registered Report` `J086`, uniform HVGs & blank inapplicable cells `J144`, `funkyheatmap` overview), and **conclude with an actionable Decision Tree / User Selection Guide as the final Main Figure** (`J086` Fig. 6, `J156` Fig. 4, `J051` Fig. 8).

---

## 5. Incremental Integration Notes for `nature-paper-writing`

This section specifies **strictly incremental, non-destructive** merge points into `academic-writing-figure-skills/skills/nature-paper-writing/` so all existing craft, checklists, LaTeX rules, and consistency scripts remain 100% intact.

### 5.1 What to Preserve Verbatim (Zero Regressions)
- **`SKILL.md`**: Keep all 4 Non-Negotiable Principles (Positive-Pillar Framing, Honest Rigor Without Self-Sabotage, Unified Code-Free Naming, Zero-Error/Zero-Overflow Visual Proof), the 5-step LaTeX+Audit workflow, and the 7-item Pre-Submission Checklist.
- **`references/narrative_and_storytelling.md`**: Preserve the defensive-vs-proactive framing comparison table, the 4-pillar spatial/agent computational spine, trade-off placement rules, and the Terminology Hygiene table.
- **`references/anti_landmine_checklist.md`**: Preserve all 4 domain-battle-tested categories (Metric Integrity, Fair Baseline/Hardware Controls, Agent Sandbox Forensics, Claim Precision & Numeric Parity).
- **`references/latex_publication_guide.md`**, **`scripts/audit_manuscript_consistency.py`**, and **`templates/`**: Preserve every TeX Live rule (`tabularx`, `\resizebox`, blank-line-before-footnote, BibTeX `{Acronym}` bracing, 4-pass compile, 0-overflow log gate) untouched.

### 5.2 Exact Incremental Edits to Apply Upon Merge

| Target File in `nature-paper-writing/` | Incremental Addition (Minimal Diff) | Why It Adds Value Without Bloat |
| :--- | :--- | :--- |
| **`references/journal_empirical_benchmarks.md`** *(NEW FILE)* | Copy this document verbatim into `references/journal_empirical_benchmarks.md`. | Gives agents a single source of verified N = 212 empirical targets across 5 tiers, 10 venue families, 7 archetypes, and 10 domains. |
| **`SKILL.md`** | 1. Broaden frontmatter `description` and intro line to mention *Nature*, *Cell*, *Science* alongside *Nature Methods*, *Nature Communications*, and *Genome Biology*.<br>2. Under Section 2 Step 2 (*Narrative Architecture & Outline*), add a 2-line routing bullet: *"Before outlining, load [references/journal_empirical_benchmarks.md](./references/journal_empirical_benchmarks.md) to calibrate title style (colon gradient), abstract word budget (150w Cell vs. ~205–210w Nature/NC vs. 230w GB), figure/pillar count, limitations placement, and archetype template (Method / Foundation Model / Resource Atlas / Agent / Discovery / Benchmark)."* | Upgrades the skill from a single-archetype *NC/GB* computational playbook to multi-venue, multi-archetype top-journal coverage while adding < 6 lines to `SKILL.md`. |
| **`references/narrative_and_storytelling.md`** | 1. Add a short pointer at the top of Section 2 (*The Four-Pillar Narrative Spine*) noting that the 4-pillar spine is the computational-method specialization, and link to Section 4 of `journal_empirical_benchmarks.md` for Foundation Model, Resource Atlas, Agent System, Biological Discovery, and Benchmark progressions (plus *Cell*'s 7-pillar norm).<br>2. In Section 3 (*Handling Trade-Offs*), add one bullet noting venue-specific limitations placement (**80.0%** dedicated `Limitations of the study` in *Cell* vs. **56.8%–63.6%** Discussion final paragraphs in *NC*/*Nat. Methods*/*GB*). | Eliminates accidental one-size-fits-all guidance (e.g., writing a dedicated Limitations section for *NC* or omitting it for *Cell*, or putting colons in *Nature*/*Science* titles). |
| **`references/anti_landmine_checklist.md`** | Append 4 concise cross-archetype audit bullets to Category B/D (cross-referencing Section 2.6 of `journal_empirical_benchmarks.md`):<br>- **Foundation Model `from scratch` & Unseen Zero-Shot Controls** (`J099`, `J023`, `J198`).<br>- **Matched-Prompt / Matched-Compute Specialist Parity** (`J154`, `J025`, `J173`).<br>- **Explicit Exclusion & Biosafety/Data-Hygiene Logs** (`J018`, `J048`, `J140`).<br>- **Venue Title & Page-1 Layout Compliance** (0% Page-1 Fig. 1 in T1–T4 journals; strip colons for *Nature*/*Science*/*Nat. Biotech.*). | Extends red-team auditing beyond spatial-omics/agents to foundation models, clinical AI, atlases, and wet-lab discovery without cluttering existing items. |
| **`references/latex_publication_guide.md`** | Add a 3-line note in Section 1/4 reminding authors that published journals have **0.0%** Page-1 Fig. 1 (`0.5%` overall across N = 212) and distinguishing **Extended Data** (*Nature* med `9.0`, *Nature Methods* med `3.0`) vs. **Supplementary Information** (*NC* med `9.0`, *GB* Additional files). | Prevents conference-trained habits (Page-1 teaser figures, dumping tables into main text) from leaking into journal LaTeX layouts. |

### 5.3 Non-Breaking Compatibility Check
- No existing file paths, template macros, or `audit_manuscript_consistency.py` CLI flags are altered.
- Every numerical threshold in the new reference is anchored strictly to `journal_phase2_stats.json` (N = 212) with explicit caveats on PDF-digest extraction boundaries (`subheading_styles`, `avg_caption_words`), preventing over-extrapolation during automated manuscript drafting or auditing.
