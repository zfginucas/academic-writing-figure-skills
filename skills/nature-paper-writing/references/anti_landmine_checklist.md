# Pre-Submission Anti-Landmine Red-Team Audit Checklist

Run this audit **before** finalizing any manuscript draft or figure. Every item below corresponds to a real desk-rejection or major-revision trigger in *Nature* / *Genome Biology* / *Science Advances* peer review.

---

## Category A: Evaluation & Metric Integrity

- [ ] **Missing / Unlabeled Ground-Truth Masking**: Confirm unlabeled pixels/spots (`-1`, `NaN`, `Unannotated`, `Excluded`) are explicitly masked out (`gt >= 0`) prior to ARI, NMI, Macro-F1, and Boundary F1 computation. Including `-1` as a valid class silently corrupts every headline score.
- [ ] **Substring / Label-Collision Bugs**: Verify label-matching utilities use exact token equality (`==`), never substring matching (e.g., `"Stroma" in "Intratumoral_Stroma"`).
- [ ] **Zero Donor / Patient Leakage**: Programmatically verify `set(train_donors) & set(test_donors) == set()`. Slice-ID disjointness (`18 ∩ 56 = ∅`) is NOT sufficient when multiple tissue sections come from the same donor!
- [ ] **Anti-Circular Evaluation**: Never score unsupervised partitions solely on the same input features used to generate them. Require physical marker excision, held-out cross-view splits, or physically orthogonal modalities (protein / H&E / clinical endpoints).
- [ ] **Non-Spatial Control Framing**: If a non-spatial baseline scores high on cell-type ARI or boundary F1 due to salt-and-pepper fragmentation, explicitly label it as a **non-spatial single-cell lineage control** and report spatial contiguity alongside it.

---

## Category B: Fair Baseline & Hardware Controls

- [ ] **Equal-Granularity ($K$) Controls**: Never compare an auto-$K$ method selecting $K \in [12, 20]$ exclusively against fixed-$K=10$ baselines and claim *"doubles sensitivity"*. Always add an **equal-$k_{\mathrm{sel}}$ control** feeding the exact discovered $k_{\mathrm{sel}}$ into official static SOTA methods to prove algorithmic superiority independent of $K$.
- [ ] **Same-Model & Same-Budget Agent Controls**: When claiming an agent architecture beats unguided agents, compare **identical foundation model + identical token/call budget** (`SpaRSI Agent [Model X]` vs. `General-Purpose Agent [Model X]`). If a stronger model was run historically, label it clearly as a *cross-model reference*, never conflate it with a same-model ablation.
- [ ] **Fair GPU Hardware Controls**: Never claim a GPU-designed deep learning baseline (e.g., GNN/Transformer) "failed / timed out" if you only ran it on CPU! Run it on a real workstation GPU (e.g., RTX A6000 / A100), record real peak allocated & reserved VRAM (`torch.cuda.max_memory_allocated/reserved`), report exact `CUDA_OOM` scaling (MiB per 1k cells), and compare paired accuracy on the **subset where the GPU baseline succeeded**.
- [ ] **Zero-LLM Simple Ensemble Control**: Always include a fast zero-LLM consensus baseline (e.g., Top-3 co-association + Potts/smoothing) to prove why closed-loop verification, boundary preservation, and per-spot uncertainty guardrails cannot be replaced by naive ensembling.

---

## Category C: Agent Sandbox & Forensic Cleanliness

- [ ] **Hard Black-Box Verifier Isolation**: In agent evaluations, verify the coding agent CANNOT read verifier source code, `.pkl` state caches, or ground-truth vaults. Best practice: run the verifier in an isolated parent-process localhost HTTP server with stripped `PYTHONPATH` and pre-scoring AST import blocking.
- [ ] **Post-Hoc Forensic Audit**: Grep/AST-scan 100% of agent-generated scripts and evolving memory entries to verify `0` unauthorized imports, `0` cache reads, and `0` path leaks before quoting results.

---

## Category D: Claim Precision & Numeric Parity

- [ ] **Zero Unverified Superlatives**: Audit every occurrence of `"#1 across all"`, `"outperforms every baseline"`, `"doubles"`, `"zero degradation"`, and `"always"`. If any competing baseline exceeds yours on 1 of 4 metrics, state exact per-metric ranks transparently (e.g., *"beats Critic-Select on all four metrics and ranks #1 in ARI and spatially coherent BF1, while NichePCA attains slightly higher raw B1 at lower ARI/BF1"*).
- [ ] **Single Source of Truth (Raw JSON $\to$ LaTeX)**: Every number in Abstract, Results, Tables, SI Tables, and Figure annotations MUST trace verbatim to a frozen JSON file, verified by `audit_manuscript_consistency.py` with `0` mismatches.
- [ ] **No Cherry-Picked Subsets**: Never quote a subset win (e.g., 36/56 slices) while hiding full-cohort metrics where a peer baseline wins—always report full-cohort numbers first.
- [ ] **Zero Internal Version-Tag & Dev-Log Leakage**: Grep the entire manuscript, all `.tex` tables, Supplementary Information, and every figure script/PDF to confirm **zero** engineering iteration tags (`v4`, `v5`, `Prune -> v5`, `archival v4`, `lean v5`, `round3`, `candidate`, internal filenames). Name the final proposed method cleanly (`Method`) and name any pre-pruning/extended variant by its scientific mechanism (`Method+` or `Method (+Module)`).
