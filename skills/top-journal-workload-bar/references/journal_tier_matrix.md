# Journal Tier Calibration & Experimental Workload Matrix

Concrete workload benchmarks for computational biology, spatial omics, and AI-for-Science method papers (calibrated against recent published papers in *Nature Methods*, *Nature Communications*, *Genome Biology*, and *Briefings in Bioinformatics*).

---

## 1. Comparative Workload Standards by Venue Tier

| Dimension | Tier 1: *Nature Methods* / *Nature Biotechnology* | Tier 2: *Nature Communications* / *Genome Biology* / *Science Advances* | Tier 3: *Bioinformatics* / *Briefings in Bioinformatics* / *NeurIPS D&B* |
| :--- | :--- | :--- | :--- |
| **Core Standard** | Paradigm-defining new capability or field-wide standard; decisive win on problems where prior SOTA fundamentally fails. | Complete, airtight scientific & algorithmic advance with strong multi-cohort evidence, clear biological discovery, and zero major reviewer holes. | Solid methodological improvement, clean benchmark resource, or specialized algorithmic contribution on focused cohorts. |
| **Dataset Scale & Diversity** | Typically **100+ tissue sections / samples** (or **1,000+ standardized tasks**), multi-organ, **5–12+ platforms**, strict **0% donor overlap** between discovery and blind test sets. | **20–100+ samples**, multi-organ, **3–6+ platforms** (or 1–2 deep clinical/biological cohorts + strong multi-cohort generalization), strict donor disjointness. | **5–30 samples**, 1–3 platforms, standard public benchmarks (e.g., DLPFC + 1–2 tumor/organ sets). |
| **Orthogonal Proof** | **Mandatory**: Physically orthogonal modality (e.g., RNA $\to$ multiplexed protein / H&E / spatial proteomics / wet-lab perturbation) eliminating circularity. | **Strongly expected**: At least one orthogonal biological readout (registered histology, independent spatial statistics, L–R signaling, or clinical outcome). | Optional (standard ground-truth ARI/NMI + marker checks often accepted). |
| **Scalability & Hardware Proof** | Native full-resolution breakthrough (**100k–1M+ cells**, zero subsampling) + real GPU VRAM/OOM profiling of competing deep SOTA + linear scaling curves. | Explicit runtime/memory scaling curves across realistic sizes + fair GPU execution of GPU-based baselines (never CPU-timeout excuses). | Runtime comparison on standard dataset sizes. |
| **Ablations & Fair Controls** | Full component ablation matrix + cross-model/cross-harness + peer agents + equal-granularity ($K$) controls + robustness perturbations. | Clean component ablation table proving every module helps + fair same-model, equal-$K$, and simple-ensemble controls. | Basic parameter sensitivity + 2–3 core ablations. |
| **Clinical / Biological Discovery** | Novel biological or clinical insight impossible or missed by prior SOTA, backed by donor-level statistical modeling (REML / survival / pathology). | Concrete gene/pathway/interface biological validation + at least one real clinical/disease cohort with rigorous donor-level statistics. | Illustrative case study on 1–2 datasets. |
| **Visual & Textual Volume** | **6 dense multi-idiom Main Figures** (DEVO / *Nature* editorial craft, 300 DPI) + **6–10+ Extended Data / Supp Figs** + full Methods (~3,500–5,000 words) + installable Python/R package (`pip` / CLI). | **5–6 rich Main Figures** + **4–8 Supp Figs** + complete self-contained Methods (~2,500–4,000 words) + clean reproducible GitHub repository / package. | **3–5 Main Figures** + concise Methods + scripts. |

---

## 2. How to Diagnose a Tier Gap Honestly

Before targeting Tier 1 (*Nature Methods*), ask three brutal referee questions:
1. **The "So What Over Fast Static Selection?" Question**: Does the full system (e.g., online AI agent) beat the zero-cost / simple baseline by a *decisive, statistically robust margin* in at least one high-value regime (e.g., 500k-cell full-resolution biopsies, orthogonal physical modalities, or unknown-$K$ clinical pathology)? If the gap is tiny everywhere, position cleanly for Tier 2 (*Nature Communications* / *Genome Biology*) or build the missing high-headroom testbed first.
2. **The "Fair Controls" Question**: If a reviewer asks *"What happens when you give GraphST the exact same $K$?"*, *"What happens when you run STAGATE on a real 48 GB GPU?"*, or *"What happens when you use the same LLM without your framework?"*, do you already have clean, bug-free JSON results answering every single one?
3. **The "Non-Circularity" Question**: Could a skeptical reviewer dismiss your primary metric as circular with your own objective? If yes, orthogonal physical validation (protein / H&E / pathology / independent read-only toolboxes) is non-negotiable.
