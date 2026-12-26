# Zero-Cost Gatekeeping, Stop-Loss & Route 1 / Route 2 Execution Playbook

How to avoid wasting weeks of GPU/LLM compute and deliver a rock-solid paper on schedule.

---

## 1. The Three-Step Zero-Cost Gatekeeping Protocol

Whenever proposing a major architectural change (new verifier, new feature family, new training corpus), **NEVER** jump straight into multi-day online LLM/GPU sweeps:

1. **Step 1 — Zero-Cost Signal Check (Minutes, \$0 API)**:
   - Measure rank correlation / metric separation of the proposed signal directly on existing frozen predictions.
   - If the correlation direction doesn't flip or improve, **stop immediately** and diagnose why.
2. **Step 2 — Lightweight Offline / Zero-LLM Gate (Minutes–1 Hour, \$0 API)**:
   - Evaluate pure zero-LLM selection or single-pass execution on both discovery and external cohorts.
   - Define explicit quantitative pass/fail thresholds *before* running (e.g., must beat fixed strong static baselines on zero-leakage splits).
3. **Step 3 — Small-Pilot Online Hard Brake (3–6 Samples, ~30–60 Min)**:
   - Run the full online agent on a compact 3–6 sample pilot inside a **hard black-box sandbox** (localhost HTTP oracle + stripped `PYTHONPATH` + pre-scoring AST import blocker).
   - Run a **100% post-hoc forensic grep/AST audit** confirming `0` unauthorized reads, cache leaks, or reward hacks.
   - **Hard-brake and report exact raw JSON numbers (both wins and trade-offs)** before deciding whether to expand to full cohorts or freeze for manuscript writing.

---

## 2. Two-Route Delivery Strategy (Avoid Scope Creep)

Structure major paper upgrades into two cleanly separated milestones so you always hold a submittable paper in hand:

### Route 1 — Publication Polish & Core Controls (3–5 Days $\to$ *Nature Communications* / *Genome Biology*)
- **Goal**: Elevate an already-solid result set to publication-grade narrative, visual authority, and zero-landmine rigor without re-running massive sweeps.
- **Deliverables**:
  - Complete figure overhaul to DEVO / *Nature* standard (kill all PPT box diagrams and monotonous bar charts).
  - Add high-leverage lightweight controls: missing static SOTA, equal-$K$ controls, GPU VRAM/OOM check on real hardware, $K$-mismatch & scaling curves, concrete gene/L–R biological discovery panels.
  - Refactor narrative around 4 positive pillars, expand Methods, run automated JSON-to-LaTeX parity audit.

### Route 2 — Scale & Orthogonal Modality Expansion (2–3 Weeks $\to$ *Nature Methods* / *Nature Biotechnology*)
- **Goal**: Build on top of a frozen Route 1 milestone to clear Tier-1 scale and non-circularity thresholds.
- **Deliverables**:
  - Expand donor-disjoint blind atlas to 100+ samples / 1,000+ perturbation tasks across 10+ platforms.
  - Add orthogonal physical modality cohorts (e.g., multiplexed antibody protein + registered H&E).
  - Demonstrate native full-resolution mega-scale wins (100k–500k+ cells) where deep SOTA hits GPU OOM.
  - Package reusable open-source CLI / installable Python library.

---

## 3. Branch Isolation & Reproducibility Discipline

1. **Never overwrite sealed milestones**: Freeze each completed route/version on its own git branch (`exp/route1-freeze`, `exp/route2-freeze`, `exp/v6-patch`) and keep new patch deliverables cleanly isolated in a dedicated subfolder.
2. **Respect shared compute budgets & dynamic resource scheduling**: Check hardware slots/locks before launching GPU jobs; on Linux multiprocessing with PyTorch/OpenBLAS, always use `multiprocessing.get_context("spawn")` + bounded `OMP_NUM_THREADS=4` to prevent silent `fork()` spinlock deadlocks.
3. **Keep repository roots spotless**: Keep top-level directories free of stray `.md` notes, `.aux`/`.log` LaTeX detritus, and temporary debug outputs.
