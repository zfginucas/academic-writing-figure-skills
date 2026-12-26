# The Six-Tier Reviewer-Proof Experimental Evidence Ladder

Design your experimental plan so all six rungs reinforce one another with zero circularity or blind spots.

---

## Tier 1 — Anti-Circular Core Metric & Clean Data Hygiene
- **Physical signal excision**: Delete canonical ground-truth markers (and cognate protein RNAs in cross-modal sets) from the input matrix *before* any algorithm or agent executes; seal ground truth in an offline vault.
- **Strict masking & donor disjointness**: Mask unlabeled points (`gt >= 0`), enforce exact token matching, and programmatically assert `0%` donor-ID overlap between discovery and blind evaluation sets.

## Tier 2 — Controlled Multi-Backbone / Multi-Harness & Peer Matrix
- For AI agent or meta-algorithmic methods, prove gains are **framework-driven, not cherry-picked to one LLM or scaffold**:
  - Test $\ge 3$ distinct harnesses/scaffolds $\times \ge 3$ model families in paired **General-Purpose (unguided) vs. Proposed** head-to-head runs under identical inputs and budgets.
  - Include **2–3 official peer agents** running on the same model and inputs.
  - Always compare same-model pairs directly (`Proposed [Model M]` vs. `General-Purpose [Model M]`).

## Tier 3 — Physically Orthogonal Modality Validation
- Validate predictions against an independent physical measurement modality never seen during inference (e.g., 35-plex fluorescent antibody staining, registered H&E histomorphology via color deconvolution, spatial proteomics, or electrophysiological recordings).
- This single tier neutralizes the #1 computational biology reviewer objection (*"your metric is circular with input RNA"*).

## Tier 4 — Full-Resolution Scalability & Hardware-Fair GPU Controls
- Benchmark on **native unsubsampled large-scale data** (100k–550k+ cells) alongside wall-time and peak memory curves.
- Execute GPU-designed deep learning baselines natively on a real workstation GPU (e.g., 48 GB RTX A6000 / 80 GB A100):
  - Report exact **peak allocated and reserved VRAM** (`torch.cuda.max_memory_allocated/reserved`), runtime, and linear VRAM scaling (`MiB / 1k cells`).
  - Document shared vs. exclusive VRAM honestly, and extrapolate when large slides exceed total card capacity even solo.
  - Crucially, compare paired accuracy on the **exact subset where the GPU baseline completed** — proving your method wins on *accuracy*, not merely because the GPU baseline crashed!

## Tier 5 — Donor-Disjoint Multi-Platform & Stress-Regime Generalization
- Evaluate zero-shot transfer across diverse capture technologies (array, high-definition grid, *in situ* imaging) and systematic perturbations:
  - Technical depth / library-size artifacts
  - Read/UMI downsampling (e.g., 25%)
  - Spatial coordinate jitter
  - Granularity mismatch ($K - 2, K + 2, K + 4$, and unknown-$K$ auto-selection)
  - Marker excision fraction invariance (0%, 50%, 100%, random-gene control)

## Tier 6 — Component Ablations & Fair Clinical / Biological Translation
- **Four-way ablation checklist**:
  1. *Simple zero-LLM consensus ensemble* (proves closed-loop verification & guardrails aren't replaceable by naive fusion).
  2. *Prior / alternative verifier architecture* (e.g., frozen learned neural verifier vs. parameter-free physical critic on the exact same arena).
  3. *Core adaptive mechanism* (e.g., fixed threshold vs. zero-parameter tissue-scale adaptation $\rho_{\mathrm{scale}}$).
  4. *Memory / iterative state module* (`Memory ON` vs. `Memory OFF` in a forensically clean black-box sandbox, reporting both biological reliability AND convergence efficiency + honest cold-start trade-offs).
- **Fair clinical validation**:
  - Supply discovered cluster counts ($k_{\mathrm{sel}}$) directly to official static SOTA (**equal-$k_{\mathrm{sel}}$ controls**) to separate algorithmic quality from granularity choice.
  - Use **donor-level random-intercept REML mixed-effects models** + cluster bootstrap CIs whenever multiple sections come from the same patients (never treat repeated slices from one donor as independent samples!).
