---
name: top-journal-workload-bar
description: >-
  Calibrates target journal tier (Nature/Cell/Science vs. Nature Methods/Biotech/Med vs. Nature
  Communications/Genome Biology vs. top ML/CV conferences), audits experimental workload gaps using
  an empirically verified N = 212 top-journal corpus + N = 642 cross-track database, designs
  reviewer-proof control matrices, and enforces zero-cost gatekeeping & stop-loss execution plans.
  Works across Antigravity (AGY), Claude Code, and Codex. Use whenever planning paper experiments,
  diagnosing why a draft is below target journal bar, deciding whether to run new GPU/LLM
  experiments, or designing Route 1 vs. Route 2 vs. CNS-Main submission strategies (期刊工作量标准、
  投稿档位评估、补实验规划、审稿人预审).
---

# Journal Workload Standards & Experimental Gatekeeping (`top-journal-workload-bar`)

Objectively calibrate what separates *Nature Methods*, *Nature Communications* / *Genome Biology*, and specialty venues—and avoid burning weeks of compute on low-ROI experiments that do not move the submission bar.

---

## 1. Core Strategic Principles

1. **Fix Metric Bugs & Fair Controls BEFORE Running New Compute**:
   - Before launching expensive LLM or GPU sweeps, audit existing evaluation code for silent metric bugs (unlabeled `-1` class leakage, substring label collisions, donor overlap across splits, mismatched cluster count $K$, CPU-vs-GPU unfairness).
   - Never let inflated buggy scores trick you into over-investing in a weak foundation—and never abandon a genuinely strong story just because one secondary slice underperforms.
2. **Zero-Cost Gatekeeping (Hard Gate Before Expensive Runs)**:
   - Always test the **zero-LLM / lightweight core signal** first on a clean diagnostic slice/cohort. Only unlock multi-day LLM or GPU batches once the underlying verifier/model clears predefined quantitative acceptance gates.
3. **Small-Pilot Hard Brake + Forensic Audit**:
   - When adding a new agent module (e.g., black-box sandbox, evolving memory, adaptive scale matching), run a **3–6 sample pilot first**, perform a full AST/log forensic audit and raw-JSON check, and **hard-stop for review** before scaling to full cohorts or rewriting the manuscript.
4. **Match Claims to Evidence Tier (Zero Overclaiming — Empirically Calibrated `N = 212`)**:
   - Calibrate the target venue honestly using [references/journal_tier_matrix.md](./references/journal_tier_matrix.md), the 6-tier evidence ladder in [references/experimental_evidence_ladder.md](./references/experimental_evidence_ladder.md), and the confound-corrected **`N = 212` empirical workload calibration** in [references/journal_tier_workload_calibrated.md](./references/journal_tier_workload_calibrated.md) (plus cross-track conference vs. journal pivot rules in [references/journal_vs_conference_translation.md](./references/journal_vs_conference_translation.md)).
   - **Empirical Tier Separators (`N = 212`, excl. reviews)**:
     - **T3 (*NC/GB*) $\to$ T2 (*Nat. Methods / Biotech*)**: Driven by **2.4× deeper ED+SI stress suites** (`method_paper` `6.0` $\to$ `14.5`), **5.0× scalability benchmarking** (`8.1%` $\to$ `40.6%`), and production-grade open code (`94.1%–97.4%`) — NOT extra main figures.
     - **T2 $\to$ T1 (*Nature/Cell/Science*)**: Driven by **wet-lab / prospective clinical causal closure** (`21.6%` $\to$ `50.0%` comp / `62.2%` orig; `100%` for T1 AI agents!) OR **once-in-a-decade atlas/model scale** (`36M–100M` cells, `1.3B` tiles) — NOT adding extra algorithmic baselines.
     - **Preprint (`T4/T5`) $\to$ Published (`T1–T3`)**: Peer review forces **orthogonal validation** (`47%–59%` $\to$ `78%–80%`), **statistical testing** (`32%–55%` $\to$ `76%–84%`), and **structured ED+SI stress plates** (`0.0–0.5` $\to$ `7.0–11.0`). An airtight, zero-landmine *Nature Communications* / *Genome Biology* paper is vastly superior to an overclaimed *Nature Methods* draft that triggers desk rejection.

---

## 2. Diagnostic Workflow When Auditing a Paper Project

1. **Audit Current Evidence Against the 6-Tier Ladder**:
   Score the project (`PASS / PARTIAL / MISSING`) across:
   - Tier 1: Anti-circular evaluation & bug-free masking
   - Tier 2: Controlled same-model / cross-harness / peer-method comparisons
   - Tier 3: Physically orthogonal external modality validation (e.g., protein, H&E, clinical outcome)
   - Tier 4: Full-resolution scalability vs. hardware-fair GPU SOTA controls
   - Tier 5: Donor-disjoint multi-platform / perturbation generalization
   - Tier 6: Component ablation matrix + fair equal-parameter clinical/biological translation
2. **Choose Between Route 1 and Route 2** ([references/stop_loss_and_route_planning.md](./references/stop_loss_and_route_planning.md)):
   - **Route 1 (3–5 days, high-ROI polish)**: Existing core results are solid; close light reviewer gaps (missing static SOTA, equal-$K$ controls, sensitivity curves, hardware-fair GPU check, DEVO-grade figure overhaul, narrative refactor) $\to$ target *Nature Communications* / *Genome Biology*.
   - **Route 2 (2–3 weeks, tier jump)**: Explicitly add decisive breakthroughs required for *Nature Methods* / *Nature Biotechnology* (100+ donor-disjoint samples / 1,000+ stress tasks, orthogonal physical modality proof, native 100k–500k+ full-resolution wins where deep SOTA OOMs, installable open-source CLI/PyPI package).
3. **Freeze Branches Before Every Major Pivot**:
   - Seal completed milestones on dedicated git branches (never overwrite frozen v1/Route-1 outputs) so every historical number remains 100% reproducible and auditable.

---

## 3. Pre-Submission Workload Bar Checklist

- [ ] Target journal tier matches the actual evidence depth across all 6 tiers (no unbridged reviewer traps).
- [ ] Every baseline is compared under fair parity: equal $K$ where applicable, same LLM backbone for agent ablations, real GPU execution for GPU-designed deep baselines.
- [ ] At least one completely orthogonal validation modality (or real clinical cohort with donor-level mixed-effects statistics) corroborates primary benchmark gains.
- [ ] Every architectural component claimed as a contribution appears in an explicit ablation table + figure.
- [ ] Code/data packaging is reproducible and cleanly separated from scratch experiment logs.
