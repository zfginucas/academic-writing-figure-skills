# Top-Tier Conference Figure Design System — Styles 8 & 9 Addendum, Visual Audit Synthesis & v2 SVG Map

> **Empirical Grounding**: Synthesized from our expanded **N = 430** conference & frontier lab corpus (`286` v1 overlap + **`144`** newly deep-audited 2024–2026 delta papers in `conference_phase3_stats.json`) and a visual contact-sheet audit of **`144`** extracted figure tiles across **`16`** contact sheets (`conference_visual_audits.jsonl`), yielding **`65`** kept exemplars (**45.1%** keep rate: `28` score-5, `37` score-4; `79` rejected at score 2–3), **`45`** curated net-new reference crops (`conference_reference_crops_shortlist.json`), and **`56`** newly staged editable vector SVGs (`44` conference + `12` journal; **`68`** total unified SVGs in `svg_elements_v2_manifest.json`).
>
> **Integration Scope**: Live companion reference for `academic-writing-figure-skills/skills/top-conference-writing-figures/` (`references/conference_figure_styles.md`, `SKILL.md`, `assets/vector_elements/`, and `assets/reference_crops/`) plus the 12 companion journal vector primitives for `skills/nature-scientific-figures/assets/vector_elements/`. Preserves all existing Styles 1–7 IDs (including Style 7 `Geometric-Primitive-Overview` from the N=60 ICML/OT/SSL/Bio-ML visual audit), column-width rules, and v1 assets (`CONF_SVG_01`–`12`, 28 v1 crops) without breaking changes.

---

## 0. Why Styles 8 & 9? Empirical Footprint Across the 144-Paper Delta (`delta_by_style`)

In our v1 audit (`N = 348`), seven styles (`Style 1`–`Style 6` + `Style 7: Geometric-Primitive-Overview`) covered classic CV, modular deep learning, theory, quantitative scaling grids, bio-spatial imaging, and compact 7–8 page venues. Across the **`144`** newly audited 2024–2026 papers spanning ICLR, ICML, NeurIPS, ACL/EMNLP/COLM, AAAI/KDD/WWW, UIST/RSS, and **`37`** flagship lab technical reports, **two previously uncodified visual paradigms now dominate frontier AI communication**:

| Style ID (`delta_by_style`) | Delta *n* (%) | Total Pages Med (IQR) | Main Pages Med (IQR) | Main Figs Med (IQR) | Main Tabs Med (IQR) | Page-1 Fig. 1 | Alg. Box | Benchmarks Med (IQR) | Baselines Med (IQR) | Ablations Med (IQR) | Scaling / Efficiency |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Style8_Agent_Loop_Schematic`** *(NEW)* | **59 (41.0%)** | 29.0 (22–38) | 11.0 (10–15) | 6.0 (4–8) | 4.0 (3–6) | 30.5% | 35.6% | 3.0 (2–4) | 3.0 (2–4) | 1.0 (1–2) | 57.6% |
| `Style4_Quantitative_Scaling_Grid` | 22 (15.3%) | 22.0 (17–31) | 11.5 (9–16) | 7.5 (5–11) | 3.0 (1–6) | 40.9% | 40.9% | 3.0 (2–4) | 3.0 (2–4) | 2.0 (1–3) | 95.5% |
| `Style5_Bio_Spatial_Scientific` | 16 (11.1%) | 25.0 (24–28) | 10.0 (10–15) | 4.0 (4–6) | 3.0 (1–5) | 6.2% | 25.0% | 3.0 (2–6) | 3.0 (2–5) | 1.0 (1–2) | 56.2% |
| `Style2_Modular_Pastel_Pipeline` | 16 (11.1%) | 23.0 (19–31) | 10.5 (10–15) | 6.0 (5–9) | 4.0 (2–6) | 31.2% | 18.8% | 2.0 (2–3) | 3.0 (2–3) | 2.0 (1–2) | 75.0% |
| `Style3_Paradigm_Contrast_Minimal` | 13 (9.0%) | 17.0 (15–22) | 10.0 (10–12) | 4.0 (4–9) | 5.0 (1–7) | 76.9% | 30.8% | 3.0 (1–4) | 3.0 (2–4) | 1.0 (0–1) | 76.9% |
| `Style1_CV_Visual_Hero` | 9 (6.2%) | 17.0 (15–23) | 11.0 (10–12) | 10.0 (7–11) | 3.0 (1–4) | 77.8% | 11.1% | 2.0 (1–4) | 2.0 (1–3) | 1.0 (0–2) | 44.4% |
| **`Style9_Frontier_TechReport_Scaling`** *(NEW)* | **8 (5.6%)**\* | **43.5 (32–68)** | **15.0 (12–37)** | **8.0 (5–17)** | **5.0 (4–14)** | **62.5%** | 37.5% | **6.5 (5–12)** | **4.0 (3–7)** | **3.0 (2–5)** | **100.0%** |
| `Style6_Tight_Budget_Compact` | 1 (0.7%) | 12.0 (12–12) | 9.0 (9–9) | 1.0 (1–1) | 2.0 (2–2) | 0.0% | 0.0% | 1.0 (1–1) | 7.0 (7–7) | 1.0 (1–1) | 0.0% |

*\*Note: `Style9_Frontier_TechReport_Scaling` captures the 8 flagship foundation-model technical reports whose primary visual grammar is multi-benchmark scaling/leaderboard synthesis, nested inside the broader `Preprint_顶级实验室标杆技术报告` subbucket (`n = 37`, median `40.0 (25–63)` pages, `51.4%` Page-1 Fig. 1 rate).*

- **Key Takeaway 1**: `Style 9` alone accounts for **41.0% (`59/144`)** of new frontier papers (`24` self-evolving/autoresearch + `24` agent memory/tool/search + `11` RL/world-model/NLP/HCI agents), yet classical Style 2 left-to-right feedforward boxes fail to express **cyclic reflection, episodic memory read/write, execution sandboxes, verifier gates, and evolutionary archives**.
- **Key Takeaway 2**: `Style 9` exhibits the **highest empirical density in the entire 430-paper corpus** (`6.5` benchmarks, `8.0` main figures, `5.0` main tables, `100%` scaling/efficiency plots, `62.5%` Page-1 Fig. 1 hero rate), solving a distinct visual problem: **displaying 7–12 heterogeneous benchmarks (`%`, `Elo`, `$`) alongside 1M-token efficiency or RL post-training gains on Page 1 without axis collision or rainbow clutter**.

---

## 1. Style 9: `Agent-Loop-Schematic`（智能体闭环、记忆与自演化流派）

- **Best For**: **ICLR, NeurIPS, ICML, ACL/EMNLP/COLM, AAAI/WWW, UIST/RSS & Frontier Lab Reports** — autonomous coding & AI-research agents, self-evolving/recursive-improvement systems, agentic RAG & long-term memory, tool-use & web/GUI agents, RLVR/search-interleaved reasoning agents, and multi-agent workflows.
- **Top Audited Benchmarks (`Cxxx`)**:
  - *Score-5 Exemplars*: *Darwin Gödel Machine* (`C071`, ICLR26), *SEAL* (`C410`, MIT 2025), *Search-R1* (`C015`, COLM25), *ADAS* (`C277`, ICLR25), *FLARE* (`C354`, EMNLP23), *AgentPoison* (`C375`, NeurIPS24), *HippoRAG* (`C377`, NeurIPS24), *Hyperagents* (`C415`, Meta 2026), *The AI Scientist* (`C424`, Sakana 2024).
  - *Score-4 Exemplars*: *The AI Scientist-v2* (`C422`, Sakana 2025), *AlphaEvolve* (`C404`, DeepMind 2025), *RISE* (`C330`, NeurIPS24), *Toolformer* (`C382`, NeurIPS23), *MLE-bench* (`C285`, OpenAI/ICLR25), *Memory in the Age of AI Agents* (`C430`, 2025), *EvoTest* (`C093`, ICLR26), *MLAgentBench* (`C367`, ICML24), *ExpeL* (`C004`, AAAI24), *Generative Agents* (`C339`, UIST23).
- **Empirically Dominant Structural Primitives** (counted across `n = 59` Style 8 paper cards):
  `agent_reflection_loop_arc` (`33`), `agent_llm_brain_core` (`29`), `agent_memory_cylinder` (`22`), `agent_tool_call_terminal` (`22`), `agent_verifier_shield` (`13`), `agent_trajectory_tree` (`13`), `rl_grpo_group_rollout` (`5`), `pareto_frontier_inset` (`4`).

### 1.1 Anatomy & Seven Proven Style 8 Recipes

1. **Nested Cognitive & Reflection Loop Arcs** (`agent_llm_brain_core.svg`, `agent_reflection_loop_arc.svg`):
   - **Never flatten an iterative agent into a linear Style 2 pipeline.** Explicitly separate the **inner execution cycle** (Reason → Act → Observe) from the **outer evolutionary / policy-update arc** via line weight and stroke style:
     - *3-Stage Banner + Dotted Outer Feedback Arc* (*The AI Scientist* `C424`): Left `Idea Generation` (`#D8D8F8`) → Center `Experiment Iteration` (`#F2E4CE`, housing a dashed inner `Experiments ↔ Update Plan` cycle) → Right `Paper Write-Up` (`#EFEFEF`) + green `LLM Paper Reviewing` verifier returning via a clean orthogonal dotted outer arc.
     - *Inner Weight/Prompt Edit vs. Outer RL Loop* (*SEAL* `C410`): Panoramic 3-stage swimlane (`W:H ≈ 2.75`) pairing 3-branch inner-loop `Optimize L(SE_i, θ_t)` with parallel downstream test evaluation and a floating **color-locked RL tuple card** `(State, Action, Reward)` whose colors match the diagram's pills 1:1.
     - *Human-vs-Agent Boundary Split* (*AlphaEvolve* `C404`): Top pale-green band `"Human defines 'What?'"` exchanging only `Problem definition ↓` and `Improved solution ↑` with a bottom pale-blue `"Agent figures out 'How?'"` 2×2 clockwise evolutionary flywheel (`Prompt Sampler → LLM Ensemble → Evaluators → Program Database`).
     - *Step-Locked Active Retrieval Arcs* (*FLARE* `C354`): Bind each active-search trigger step to a single pastel hue across the entire figure (Step 2 peach `#FBE2D0` sentence → orange query arc `q_2` → peach retrieved doc stack; Step 3 sage `#DCEFD3` → green arc `q_3` → sage stack), encoding low-confidence draft tokens with gray italic + underline rather than prose explanations.

2. **Three-Tier Memory Separation: Cylinder vs. Context Stack vs. Skill Deck** (`agent_memory_cylinder.svg`, `agent_working_context_stack.svg`, `agent_skill_library_cards.svg`, `agent_web_search_node.svg`):
   - Distinguish memory timescales by **geometry, not text labels alone**:
     - **Short-Term Working Context** → stacked horizontal token/turn cards (`agent_working_context_stack.svg`; e.g., *RISE* `C330` expanding `[x] → [x, y_1, f_1]` token strip, *FLARE* `C354` dashed LM window).
     - **Long-Term Episodic / KG Memory** → database cylinder or structured graph index (`agent_memory_cylinder.svg`; e.g., *HippoRAG* `C377` Offline Indexing | Online Retrieval split contrasting Current RAG vs. Human Memory vs. C-shaped hippocampal KG multi-hop activation; *AgentPoison* `C375` counterfactual dual-track inference vs. trigger-optimization memory map; *ExpeL* `C004` Experience Pool cylinder + Insights scroll).
     - **Reusable Code / Skill / Agent Archive** → overlapping deck of spec cards (`agent_skill_library_cards.svg`; e.g., *ADAS* `C277` Meta-Agent writing `def forward(Task)` into an archive with a dashed zoom-out drawer; *Memory Survey* `C430` 3×3 isometric Form × Function matrix).

3. **Abstracted Tool-Call Terminal & Decoupled Sandbox** (`agent_tool_call_terminal.svg`, `agent_web_search_node.svg`):
   - **Rule**: Show *syntax structure and I/O contracts*, never raw screenshots or 30-line stdout dumps.
   - Use compact inline syntax pills (`[API("args") -> output]` in *Toolformer* `C382`), translucent spotlight cones expanding a high-level stage into micro `Codebase + Issue → Coding Agent → Code Diff` tracks (*DGM* `C071`, *Hyperagents* `C415`), or clean 3-box `LLM Agent ↔ Environment/Gym ↔ Execution Sandbox + Local Grader` interfaces (*MLE-bench* `C285`, *MLGym* `C359`, *MLAgentBench* `C367`).

4. **Explicit Verifier Shield & Reward Gate** (`agent_verifier_shield.svg`):
   - Every self-improving or RLVR agent figure MUST visually answer *"Where does the ground-truth signal come from?"* Place a dedicated **Verifier / Evaluator Shield** (`✓`/`✗`, unit-test runner, formal proof checker, benchmark grader, or reward scorer) between rollout generation and memory/policy writeback (`C410`, `C015`, `C285`, `C424`, `C071`).

5. **MCTS / Rollout Search Tree & Phylogenetic Archive** (`agent_trajectory_tree.svg`):
   - Keep historical/pruned branches in **desaturated cool gray (`#CBD5E1` / `#94A3B8`)** and apply saturated semantic color ONLY to active lineage nodes:
     - *Phylogenetic Archive Tree* (*DGM* `C071`, *Hyperagents* `C415`): Gray ancestor tree + high-contrast **Parent** (crimson/caramel) and **Child** (amber gold) nodes feeding a bold `select → Self-modify → Evaluate → add` loop.
     - *Embedded Stage Micro-Trees* (*The AI Scientist-v2* `C422`): Pair numbered stage cards on the left with compact 4-node tree-search state diagrams on the right highlighting the single `[Select Best Node]` survivor.

6. **Multi-Agent Coordinator–Worker Bus & Role-Glyph Legend** (`agent_multiagent_bus.svg`):
   - When `≥ 3` specialized agents interact, place a **minimal geometric Role-Glyph Legend** on the left margin (*Hyperagents* `C415`: single circle = Coding Agent, cap+circle = Task+Meta Hyperagent) and route messages along clean horizontal stadium-pill lanes or a central Coordinator–Worker bus (`agent_multiagent_bus.svg`), or showcase discovered DAG topologies inside a dashed bottom zoom gallery (*ADAS* `C277`: Peer Review / Verified Multimodal / Divide-and-Conquer).

7. **Style 8 Semantic Color & Typography Law**:
   - **Neutral Canvas Backing**: Keep outer containers and archive cards in ultra-light neutral gray (`#F8F9FA`, `#F3F4F6`, `#E6EBF0`) with crisp `0.8–1.2 pt` slate borders (`#475569` / `#1E293B`), zero drop shadows, and zero 3D bevels.
   - **Four-Role Semantic Palette** (empirically distilled from `C015`, `C071`, `C410`, `C415`, `C424`, `C354`):
     - **LLM Policy / Trainable Brain Core**: Warm Gold `#E8D47A` / Soft Lavender `#D8D8F8` (or Coral `#F89B84` for parameter `θ` pills)
     - **Self-Modify / Verifier / Pass Gate**: Emerald `#189858` / Mint `#A8D898` / Sage `#DCEFD3`
     - **Tool / Search / Benchmark Evaluation**: Cobalt `#3878E8` / Sky `#B8D8E8` / Slate Blue `#6878A8`
     - **Reflection / Self-Edit / Active Query / Alert**: Warm Apricot `#FBE2D0` / Amber `#F7CB73` / Counterfactual Crimson `#DC2626`
   - **Micro-Typography Discipline**: Cap module labels at **1–4 concise words** (`≥ 7.5 pt` sans-serif at 1:1 column width), pair clean LaTeX math symbols (`q, o_G, r_G, A_G, θ_t, Δ`) directly inside colored pills, and use **strictly monochrome or matched flat vector icons** — NEVER mix OS emojis, Flaticon clip-art, cartoon mascots, or stock photos.

### 1.2 Real Style 8 Anti-Patterns Caught Across 144 Audited Tiles

| Real Anti-Pattern Caught | Audited `Cxxx` Failure Cases | Why Reviewers Reject It | Style 8 Remedy |
| :--- | :--- | :--- | :--- |
| **Raw Prompt / Trajectory Text Wall** | `C333` (sc=2, 90% monospace `[...]` logs), `C408` (sc=3, 42% tiny gray log wall), `C420` (sc=2, raw HTML + text wall), `C313` (sc=3, ~5 pt PyMC code blocks) | Illegible at print scale; turns Fig. 1 into an appendix trace and hides the system mechanism | Replace raw logs with `agent_working_context_stack.svg` + 1-line highlighted syntax pills (`C382`, `C354`); move full traces to Appendix |
| **Emoji / Clipart / Mascot Soup** | `C405` (sc=3, Flaticon robot antenna colliding with letter `"e"`), `C014` (sc=3, cartoon owl/panda + gift boxes), `C408` (sc=3, crown/thumbs-up emojis on line plot), `C412`/`C296`/`C303`/`C428` (OS emojis + iMessage bubbles + stock photos) | Destroys visual coherence and signals consumer-slide polish rather than archival scholarship | Enforce uniform flat stroke-weight vector SVGs (`CONF_SVG_13`–`22`) + geometric role glyphs (`C415`, `C424`) |
| **Decorative Scene Without Topology** | `C407` (sc=3, pixel-art lab scene lacking agent communication arrows) | Entertaining art that communicates zero architecture or data-flow protocol | Use `agent_multiagent_bus.svg` or numbered 3-stage closed loop (`C424`, `C422`) |
| **Hiding Architecture Behind a Chat Example** | `C333` (sc=2, real loop buried in Fig. 2), `C428` (sc=3, chat dialogue instead of OS memory hierarchy) | Reviewers expect Fig. 1 to state the mechanism within 3 seconds | Lead with the closed-loop architecture (`C071`, `C410`, `C404`) and place a 1-box micro-example inside a spotlight cone if needed |
| **In-Figure Typos & Missing Provenance Arrows** | `C013` (*"Dialgoue State"*, *"Insturction"*), `C402` (*"ATM"* for AWM), `C407` (*"Plan Forumlation"*), `C330` (feedback `f_1` lacks source arrow) | Instant credibility hit during visual skim | Run mandatory spelling + arrow-closure QA on exported 300 DPI PNG before submission |

- **Repo Assets**: `assets/reference_crops/08_agent_loops_and_memory/*` (`15` shortlisted net-new crops), `assets/vector_elements/01_agent_llm_memory/*` (`CONF_SVG_13`–`CONF_SVG_22`).

---

## 2. Style 9: `Frontier-TechReport-Scaling`（前沿大模型技术报告与缩放基准流派）

- **Best For**: **Flagship Lab Technical Reports** (DeepSeek, Moonshot/Kimi, Zhipu/GLM, MiniMax, Meta, DeepMind, OpenAI, Anthropic, Stanford/NVIDIA/MIT) and **Foundation-Model, RLVR/Post-Training, Long-Context & Scaling-Law Papers** at ICLR, NeurIPS, ICML, and COLM.
- **Top Audited Benchmarks (`Cxxx`)**:
  - *Page-1 Hero & Scaling Exemplars*: *DeepSeek-V4* (`C396`, DeepSeek 2026, sc=5), *TTT-Discover* (`C426`, Stanford-NVIDIA 2026, sc=5), *Scaling Laws* (`C421`, OpenAI 2020, sc=5), *TD-MPC2* (`C295`, ICLR24, sc=5), *MiniMax-01* (`C397`, MiniMax 2025, sc=4), *Kimi K3* (`C398`, Moonshot 2026, sc=4), *GLM-5* (`C400`, Zhipu 2026, sc=4), *Meta-Harness* (`C411`, MIT-Stanford-Meta 2026, sc=4), *IndexCache* (`C429`, Zhipu 2026, sc=4), *MoBA* (`C399`, Moonshot 2025, sc=4), *R-Zero* (`C201`, ICLR26, sc=4).
  - *GRPO / Post-Training & Frontier Agent Exemplars*: *Search-R1* (`C015`, COLM25, sc=5), *SEAL* (`C410`, MIT 2025, sc=5), *DeepSeekMath / GRPO* (`C406`, DeepSeek 2024), *AlphaEvolve* (`C404`, DeepMind 2025, sc=4), *Hyperagents* (`C415`, Meta 2026, sc=5).
  - *Note on Qwen Corpus Footprint*: While the `n = 37` standalone TechReport subbucket features DeepSeek (`C396`, `C406`), Moonshot/Kimi (`C398`, `C399`), Zhipu/GLM (`C400`, `C429`), MiniMax (`C397`), Meta (`C411`–`C417`), DeepMind/Google (`C403`–`C405`, `C408`), and OpenAI (`C419`–`C421`), **Qwen2.5 / Qwen3** serve as the primary open-weight GRPO/RLVR post-training backbones across our audited RL-reasoning & self-evolving agent papers (`C014` *Agent0*, `C015` *Search-R1*, `C045` *ARPO*, `C201` *R-Zero*, `C410` *SEAL*, `C426` *TTT-Discover*).

### 2.1 Anatomy & Four Signature Style 9 Recipes

1. **Page-1 Multi-Benchmark Hero Strip — Four Proven Layout Variants** (`layout_techreport_hero_header.svg`, `jnl_benchmark_scorecard_header.svg`, `layout_ablation_callout_arrow.svg`):
   - **Variant 9A — Asymmetric Capability Bars (65–68%) + Efficiency / Long-Context Curve Sidecar (32–35%)**:
     - *DeepSeek-V4* (`C396`): Left 65% displays 7 core benchmarks grouped under two crisp bottom domain brackets (`Knowledge & Reasoning` | `Agentic Capabilities`) with metric subtitles (`Pass@1 / Rating / Resolved / Acc`); right 35% stacks two 1024K-context scaling plots (`Single-Token FLOPs` & `Accumulated KV Cache`) with translucent shaded savings wedges and bold double-arrow multiplier pills (`3.7× lower`, `9.8× lower`, `9.5× smaller`, `13.7× smaller`).
     - *MiniMax-01* (`C397`): Left 68% stacks (a) 7 Text benchmarks + (b) 7 Multimodal benchmarks (printing top bar numbers **only on `Ours`** to eliminate numeric clutter), paired with a right 32% full-height (c) `8K–1M` RULER long-context retention curve.
   - **Variant 9B — Axis-Free Multi-Domain Sorted Horizontal Leaderboard Matrix (Heterogeneous Metric Solver)**:
     - *Kimi K3* (`C398`): Solves the hardest Style 9 challenge — displaying **12+ benchmarks with incompatible units (`%`, `Elo`, `Pass@1`) on half a page without y-axis collision**. Uses two bold top-ruled domain blocks (`Coding` | `General & Visual Agents`), each housing a `2×3` grid of zero-axis descending horizontal mini-bar scorecards with right-aligned exact scores and tiny circular vendor emblems.
   - **Variant 9C — Symmetric Vertical Bar Capability Cards with In-Bar Logos & Tool-Gain Stacks**:
     - *GLM-5* (`C400`): `2×4` spacious axis-free vertical bar cards with rounded-pill benchmark tags along the bottom, white-backed circular vendor logos embedded cleanly inside the bar stems (eliminating constant eye-jumps to the top legend), direct top values (`%` and `$4,432` seamlessly coexisting), and **two-tone stacked bars** distinguishing base capability vs. `w/ Tools` uplift.
     - *IndexCache* (`C429`): Full-width 10-benchmark paired bar banner with zero axes/gridlines, direct top numeric labels (ours bolded in cobalt `#4878D8`, baseline muted in gray), two bottom super-category underlines (`Long-Context | General & Reasoning`), and a top-centered legend embedding the headline efficiency win (`1.2× E2E Speedup`).
   - **Variant 9D — Dual-Panel Efficiency-to-SOTA Spotlight / Scoreboard + Evolving Policy Ridge**:
     - *TTT-Discover* (`C426`): Top 42% clean 4-domain `booktabs` scoreboard table (ours bolded in cobalt `#2563EB`); bottom 58% single-axis evolving policy KDE ridge strip (`π_{θ0} → π_{θ49}`) with qualitative discoveries (`mixed precision`, `fusing all core operations`) embedded directly inside density peaks and vertical dashed milestone lines comparing `Best-of-N` vs. `Human Record` vs. `TTT-Discover`.
     - *Meta-Harness* (`C411`): 50/50 split pairing a direct-end-labeled step-search progress curve on the left (zero legend box) with a descending coral-vs-navy SOTA spotlight bar chart on the right.
     - *R-Zero* (`C201`): Horizontal 3-zone teaser fusing self-play co-evolution schematic (left), zero-data paradigm contrast (top-right), and multi-benchmark reasoning gain bars (bottom-right).

2. **GRPO / RLVR & Post-Training Pipelines** (`rl_grpo_group_rollout.svg`, `rl_on_policy_distillation.svg`, `loss_objective_pill_set.svg`, `layout_dual_track_train_infer.svg`):
   - *Dashed Comparative RL Track* (*Search-R1* `C015`, rooted in *DeepSeekMath* `C406` GRPO): Split the canvas horizontally with a subtle dashed divider (`Top: PPO` vs. `Bottom: GRPO`) so reviewers immediately see the architectural simplification — dropping the `Value LLM` and `GAE` in favor of a vertical group rollout stack (`o_1..o_G → r_1..r_G → A_1..A_G`), `Group Computation`, and an explicit KL feedback arc from the frozen `Reference LLM`, accompanied by a 3-swatch vertical role legend (`Trainable #E8D47A`, `Frozen #A8D898`, `External Tool #B8D8E8`).
   - *On-Policy Distillation & Outer-Loop RL Tuple* (`rl_on_policy_distillation.svg`, *SEAL* `C410`): Explicitly separate student rollout generation from teacher logit/verifier scoring and bind colored loss pills (`L_GRPO`, `L_KL`, `L_distill`) to matching equation terms.

3. **Log-Compute / Long-Context Scaling Laws & Systems Co-Design** (`math_pareto_frontier_mini.svg`, `arch_kv_cache_compression.svg`, `arch_moe_router_experts.svg`, `layout_ablation_callout_arrow.svg`):
   - *Power-Law Triplet* (*Scaling Laws* `C421`): 3 side-by-side log-log panels (`Compute`, `Dataset Size`, `Parameters`) with fitted straight power-law envelopes (`L ∝ C^{-α}`) and zero redundant chrome.
   - *Parameter Scaling + Multi-Suite Hero* (*TD-MPC2* `C295`): Pair a log-parameter scaling curve (`1M → 317M`) directly beside a 6-suite normalized bar comparison on Page 1.
   - *Concept (a) + Kernel Systems Flow (b)* (*MoBA* `C399`, *Mamba* `C017`): Place the mathematical sparsity/state-space intuition on the left and the exact hardware-aware `FlashAttention` / `SRAM↔HBM` memory-hierarchy diagram on the right.

4. **The Style 9 "One Brand Spotlight + Cool-Gray Field" Palette Law**:
   - **Never plot 6 models in 6 rainbow colors.** Reserve **one signature brand color** (optionally with crisp diagonal white hatching as in `C396`) strictly for `Ours`, and compress every competitor baseline into **3–4 stepped cool neutral grays** (or soft low-saturation pastels as in `C397`):

| Audited TechReport Exemplar | Spotlight Brand Accent (`Ours`) | Competitor Neutral Field | Special Visual Device |
| :--- | :--- | :--- | :--- |
| *DeepSeek-V4* (`C396`) | Cobalt `#4F6EF7` + diagonal white hatch | 3-step cool gray (`#94A3B8 → #CBD5E1 → #E2E8F0`) | Shaded savings wedge + solid blue multiplier pills |
| *Kimi K3* (`C398`) | Frontier Azure `#1890FF` | Uniform pale silver-gray `#E2E6EC` | Embedded vendor circle icons + descending rank order |
| *GLM-5* (`C400`) | Tech Blue `#1888F8` (+ sky `#98C8F8` tool stack) | 4-step cool gray gradient | In-bar white-framed vendor logos + pill tags |
| *MiniMax-01* (`C397`) | Brand Vermilion `#EC3B32` (solid line) | Soft blush/lilac/apricot pastels (dashed lines) | Direct value labels on `Ours` bars only |
| *Meta-Harness* (`C411`) | Vivid Coral `#F25C44` | Deep Petrol Navy `#104C64` | Direct curve end-labels (zero legend box) |
| *TTT-Discover* (`C426`) | Editorial Cobalt `#2563EB` (`#88A8E8` fill) | Charcoal Slate `#6B7280` | Qualitative insights printed inside KDE peaks |
| *IndexCache* (`C429`) | Clean Cobalt `#4878D8` | Cool Light Gray `#DCE2EA` | Headline `1.2× E2E Speedup` embedded in top legend |

### 2.2 Real Style 9 Anti-Patterns & Fine-Craft Guardrails Caught Across 144 Tiles

| Anti-Pattern / Risk | Audited `Cxxx` Case | Specific Failure Observed | Style 9 Guardrail |
| :--- | :--- | :--- | :--- |
| **Default Rainbow Lines + Clipped Axis Labels** | `C416` (*LLaMA*, sc=2) | Default saturated blue/orange/green/red lines with no direct curve labels; `"Training Loss"` clipped to `"Tr"` and left prose bleeding in | Apply Spotlight + Neutral-Gray palette, direct end-labels, and `bbox_inches='tight'` with 1:1 column sizing |
| **Merged Multi-Figure Crops + 45% Caption Bleed** | `C417` (*Llama 2*, sc=3) | Fig. 1 and Fig. 2 merged in one vertical strip with nearly half the height consumed by serif caption blocks | Keep Page-1 Hero self-contained as one unified multi-panel `figure*` with a crisp `45–65` word caption |
| **Tickless / Anonymized Compute Axes** | `C419` (OpenAI, sc=3) | Log test-time compute x-axis stripped of all numeric ticks and lacking baseline reference lines or fitted slopes | Always report calibrated compute units (`FLOPs`, `GPU-h`, `tokens`, or normalized `1×–64×`) + baseline reference lines |
| **Uncolored Dual Y-Axes & Linear Rollout Squash** | `C108` (*GEPA*, sc=3) | Left/right Y-axes (`60–80` vs. `36.0–38.5`) uncolored and ambiguous; duplicated subplot legends; linear x-axis crushes first `6k` rollouts into a left sliver | Avoid dual Y-axes (split into 2 aligned panels), use 1 shared legend, and apply `log` x-scale whenever rollout/compute spans `> 1.5` orders of magnitude |
| **Heterogeneous Unit Mixing on One Y-Axis** | `C396` (minor flaw in sc=5) | `Codeforces Rating (3206)` placed beside `%` bars on a shared vertical strip | When units mix (`%`, `Elo`, `$`), switch to independent mini-cards (`C398`, `C400`) or separate sub-axes |
| **Hidden Non-Zero Y-Axis Truncation** | `C014` (`MATH` from `70`), `C364`, `C411` (starts at `20%`) | Inflates perceived gaps on bar charts if readers assume a zero baseline | Keep bar charts zero-based (`C429`); if truncation is unavoidable, add an explicit diagonal axis-break glyph (`//`) and note it in the caption |
| **Micro-Font Density Overreach** | `C398` (12 mini-panels at `5–6 pt`) | Readable on a 4K screen, borderline when printed in two-column PDFs | Cap Page-1 leaderboard strips at **6–10 benchmarks** so every label stays `≥ 7.0 pt` at 1:1 print width |

- **Repo Assets**: `assets/reference_crops/09_frontier_techreport_benchmarks/*` (`7` shortlisted crops), `assets/reference_crops/04_scaling_and_quantitative_plots/*` (`3` shortlisted score-5 crops), `CONF_SVG_30`, `CONF_SVG_33`, `CONF_SVG_34`, `CONF_SVG_40`, `CONF_SVG_52`, `CONF_SVG_56`.

---

## 3. Empirical Visual Audit Summary (144 Tiles Across 16 Contact Sheets)

### 3.1 Score Distribution & Category Keep Yield

Every newly extracted delta conference figure tile (`N = 144` across `16` contact sheets) was audited on a 1–5 editorial craft scale (`keep_for_reference_library = True` strictly for score `≥ 4`):

- **Score Distribution**: **Score 5**: `28` (**19.4%**) | **Score 4**: `37` (**25.7%**) | **Score 3**: `67` (**46.5%**) | **Score 2**: `12` (**8.3%**) | **Score 1**: `0` (**0.0%**).
- **Overall Keep Rate**: **`65 / 144` (45.1%)** kept -> **`45`** curated into `conference_reference_crops_shortlist.json` (**100%** of all `28` score-5 exemplars + **100%** of all `10` tight-cropped `needs_tight_crop=false` exemplars + `17` highest-craft score-4 exemplars; `0` overlap with live v1 crops, intentionally omitting `C024` VGGT which is already in live v1).

| Target Crop Category | Audited Tiles (144) | Score 2 | Score 3 | Score 4 | Score 5 | Kept (65) | Keep Rate | Curated Shortlist (45) | Live v1 Crops (28) | Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `01_teasers` | 24 | 6 | 9 | 5 | 4 | 9 | 37.5% | **5** | 6 | Excludes `C024` (VGGT already in v1); adds Dreamer, TD-MPC, $\pi_0$, Generative Agents, R-Zero |
| `02_paradigm_comparison` | 10 | 2 | 8 | 0 | 0 | **0** | 0.0% | **0** | 3 | 0/10 reached score ≥4; live v1 covers DPO/AlphaEdit/BioX-Bridge; secondary contrast layouts in `C377`, `C415`, `C015`, `C201` |
| `03_system_architectures` | 18 | 0 | 7 | 5 | 6 | 11 | 61.1% | **8** | 7 | All 6 sc5 (`C017` Mamba, `C328` Brain-JEPA, `C281`, `C288` T-JEPA, `C387` RAG, `C391` Transformer) + `C069`, `C399` MoBA |
| `04_scaling_and_quantitative_plots` | 20 | 1 | 16 | 0 | 3 | 3 | 15.0% | **3** | 3 | All 3 sc5 (`C421` Scaling Laws, `C295` TD-MPC2, `C418` VOYAGER) |
| `05_ai4science_bio_spatial` | 11 | 0 | 4 | 4 | 3 | 7 | 63.6% | **4** | 3 | All 3 sc5 (`C038` PS3, `C028` HI-JEPA, `C297` DiffDock) + `C117` HEIST |
| `06_math_theory_and_algorithms` | 7 | 1 | 3 | 2 | 1 | 3 | 42.9% | **3** | 3 | All 3 kept (`C368` Hyena, `C300` IRIS, `C372` Predictron) |
| `07_master_tables` | 0 | 0 | 0 | 0 | 0 | **0** | — | **0** | 3 | Extractor targeted Fig. 1/2 plates; `C426` also embeds a clean top `booktabs` scoreboard |
| **`08_agent_loops_and_memory`** *(NEW)* | **45** | 2 | 18 | 16 | 9 | **25** | 55.6% | **15** | 0 | All 9 sc5 + 6 cleanest sc4 (`C422`, `C404`, `C330`, `C382`, `C285`, `C430`) |
| **`09_frontier_techreport_benchmarks`** *(NEW)* | **9** | 0 | 2 | 5 | 2 | **7** | **77.8%** | **7** | 0 | **100% of all 7 kept** (`C426`, `C396`, `C397`, `C398`, `C400`, `C411`, `C429`) |
| **Total** | **144** | **12** | **67** | **37** | **28** | **65** | **45.1%** | **45** | **28** | **73 total combined v1+v2 crops** in live `assets/reference_crops/` |

### 3.2 Top Extractable SVG Primitives Across 144 Audited Tiles

From `visual_summary.top_extractable_svg_primitives` (`45` distinct recurring primitives), the top 20 visual motifs directly guided the design of our 44 newly staged conference SVGs:

| Rank | Observed Primitive Tag | Tile Mentions (144) | Staged / Live SVG Realization | Target Style |
| :---: | :--- | :---: | :--- | :--- |
| 1 | `agent_reflection_loop_arc` | **28** | `CONF_SVG_19` (`agent_reflection_loop_arc.svg`) | Style 8 |
| 2 | `agent_llm_brain_core` | **26** | `CONF_SVG_13` (`agent_llm_brain_core.svg`) | Style 8 |
| 3 | `layout_ablation_callout_arrow` | **26** | `CONF_SVG_52` (`layout_ablation_callout_arrow.svg`) | Style 4 / Style 9 |
| 4 | `agent_tool_call_terminal` | **24** | `CONF_SVG_16` (`agent_tool_call_terminal.svg`) | Style 8 |
| 5 | `agent_verifier_shield` | **17** | `CONF_SVG_18` (`agent_verifier_shield.svg`) | Style 8 |
| 6 | `agent_working_context_stack` | **16** | `CONF_SVG_15` (`agent_working_context_stack.svg`) | Style 8 |
| 7 | `math_pareto_frontier_mini` | **16** | `CONF_SVG_40` (`math_pareto_frontier_mini.svg`) | Style 4 / Style 9 |
| 8 | `wm_latent_imagination_rollout` | **15** | `CONF_SVG_35` (`wm_latent_imagination_rollout.svg`) | Style 2 / Style 8 |
| 9 | `layout_3stage_horizontal_banner` | **15** | `CONF_SVG_50` (`layout_3stage_horizontal_banner.svg`) | Style 2 / Style 8 |
| 10 | `agent_web_search_node` | **15** | `CONF_SVG_17` (`agent_web_search_node.svg`) | Style 8 |
| 11 | `agent_memory_cylinder` | **14** | `CONF_SVG_14` (`agent_memory_cylinder.svg`) | Style 8 |
| 12 | `layout_modality_icon_bar` | **13** | `CONF_SVG_55` (`layout_modality_icon_bar.svg`) | Style 1 / Style 2 |
| 13 | `op_concat_add_matmul_set` | **13** | `CONF_SVG_42` (`op_concat_add_matmul_set.svg`) | Style 2 |
| 14 | `layout_techreport_hero_header` | **13** | `CONF_SVG_56` (`layout_techreport_hero_header.svg`) | Style 9 |
| 15 | `agent_skill_library_cards` | **12** | `CONF_SVG_22` (`agent_skill_library_cards.svg`) | Style 8 |
| 16 | `layout_checkmark_matrix_icons` | **11** | `CONF_SVG_54` (`layout_checkmark_matrix_icons.svg`) | Style 6 |
| 17 | `layout_dual_track_train_infer` | **11** | `CONF_SVG_51` (`layout_dual_track_train_infer.svg`) | Style 2 / Style 8 |
| 18 | `agent_trajectory_tree` | **9** | `CONF_SVG_20` (`agent_trajectory_tree.svg`) | Style 8 |
| 19 | `frame_dashed_stage_container` | **9** | `CONF_SVG_09` (`frame_dashed_stage_container.svg`, live v1) | Style 2 |
| 20 | `arch_cross_modal_bridge` / `vision_patch_tokenizer_grid` / `arch_attention_matrix_block` | **8 each** | `CONF_SVG_25`, `CONF_SVG_37`, `CONF_SVG_24` | Style 2 / Style 1 |

*(Followed closely by `rl_grpo_group_rollout` [7], `agent_multiagent_bus` [7], `layout_algorithm_card_frame` [7], `arch_ssm_recurrent_block` [6], `arch_jepa_predictor_twin` [6], `loss_objective_pill_set` [6], `op_stop_gradient_badge` [5], `gen_diffusion_denoise_strip` [5], `jnl_benchmark_scorecard_header` [4], `arch_gnn_message_passing` [4], `arch_kv_cache_compression` [4], `bio_protein_3d_ribbon_badge` [4], `bio_cell_expression_matrix` [4].)*

### 3.3 Empirical Anti-Pattern Prevalence Across All 144 Audited Tiles

| Anti-Pattern Category | Prevalence in 144 Tiles | Rejected (`n=79`) | Kept (`n=65`) | Representative Audited `Cxxx` Cases | Mandatory QA Action |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **Full-Page / Margin / Watermark Bleed (`needs_tight_crop`)** | **119 / 144 (82.6%)**\* | 59 | 60\* | `C396`, `C398`, `C400`, `C411`, `C415`, `C015`, `C377` | All `45/45` shortlisted v2 crops were vector-tight-cropped at 220 DPI and visually QA'd before live import into `assets/reference_crops/` |
| **PPT / Default Rainbow / Heavy Black Borders / Drop Shadows** | **32 / 144 (22.2%)** | 23 | 9 | `C013`, `C394`, `C416`, `C012`, `C296`, `C303`, `C423` | Zero drop shadows, `0.8–1.2 pt` slate borders, Morandi pastel (Style 2/7) or Spotlight+Gray (Style 9) |
| **Text Wall / Dense Log / Micro-Font (`< 6 pt`)** | **31 / 144 (21.5%)** | 20 | 11 | `C333`, `C408`, `C420`, `C313`, `C360`, `C283`, `C398` | Cap labels at `≤ 4` words, enforce `≥ 7.0 pt` at 1:1 column width, abstract prompt logs into syntax pills |
| **Emoji / Clipart / Mascot / Mixed Icon Media** | **28 / 144 (19.4%)** | 17 | 11 | `C405`, `C014`, `C408`, `C091`, `C296`, `C347`, `C412`, `C428` | Ban system emojis and mixed Flaticon packs; compose strictly from unified flat SVG primitives |
| **Typos / Missing Axis Ticks / Truncated or Clipped Axes** | **27 / 144 (18.8%)** | 14 | 13 | `C013`, `C402`, `C407`, `C416`, `C419`, `C108`, `C014`, `C364` | Spell-check every rendered label, keep bar y-axes zero-based (or mark `//`), never strip log-compute ticks |
| **Raw Unannotated Screenshot / Photo Collage** | **16 / 144 (11.1%)** | 12 | 4 | `C337`, `C342`, `C350`, `C373`, `C420`, `C348` | Redraw UI states as clean vector abstractions or overlay Style 1 zoom-in ROI boxes + directional arrows |
| **Default Neon `hyperref` Citation Borders** | **9 / 144 (6.2%)** | 4 | 5 | `C303`, `C420`, `C367`, `C375`, `C377` | Configure `\hypersetup{colorlinks=true, citecolor=..., linkcolor=...}` so bright green/red boxes never leak into PDFs |
| **Merged Dual-Figure / Long Caption Bleed** | **6 / 144 (4.2%)** | 4 | 2 | `C417`, `C428`, `C394` | Separate distinct figures cleanly and keep captions within the `45–65` word conference sweet spot |

*\*Note: `55/65` kept exemplars carry the explicit boolean flag `needs_tight_crop=true` (and `5` additional kept exemplars mention minor margin/watermark/caption trimming in `anti_patterns_if_any_zh`, totaling `60/65`); `10/65` kept exemplars are already cleanly tight-cropped and ALL `10/10` are included in the 45-crop shortlist.*

---

## 4. Mapping the 56 Newly Staged SVGs (+ 12 Live = 68 Total) Across Styles 1–9 & Journal

Full machine-readable paths, exact `viewBox` dimensions, roles, and disk-verified statuses live in `svg_elements_v2_manifest.json` (`12` `existing_live` conference + `44` `staged_new` conference + `12` `staged_new` journal = **`68`** verified SVGs).

| Style / Track | Live v1 (`12`) | Staged New (`56`) | Total (`68`) | Newly Staged SVG IDs & Filenames |
| :--- | :---: | :---: | :---: | :--- |
| **Style 1: `CV-Visual-Hero`** | 1 (`CONF_SVG_10`) | **4** | **5** | `CONF_SVG_31` `gen_diffusion_denoise_strip.svg`, `CONF_SVG_36` `vision_3d_camera_frustum.svg`, `CONF_SVG_37` `vision_patch_tokenizer_grid.svg`, `CONF_SVG_55` `layout_modality_icon_bar.svg` |
| **Style 2: `Modular-Pastel-Pipeline`** | 9 (`CONF_SVG_01`–`07`, `09`, `11`) | **13** | **22** | `CONF_SVG_23` `arch_moe_router_experts.svg`, `CONF_SVG_24` `arch_attention_matrix_block.svg`, `CONF_SVG_25` `arch_cross_modal_bridge.svg`, `CONF_SVG_26` `arch_lora_adapter_bypass.svg`, `CONF_SVG_27` `arch_gnn_message_passing.svg`, `CONF_SVG_29` `arch_ssm_recurrent_block.svg`, `CONF_SVG_30` `arch_kv_cache_compression.svg`, `CONF_SVG_35` `wm_latent_imagination_rollout.svg`, `CONF_SVG_41` `op_stop_gradient_badge.svg`, `CONF_SVG_42` `op_concat_add_matmul_set.svg`, `CONF_SVG_43` `loss_objective_pill_set.svg`, `CONF_SVG_50` `layout_3stage_horizontal_banner.svg`, `CONF_SVG_51` `layout_dual_track_train_infer.svg` |
| **Style 3: `Paradigm-Contrast-Minimal`** | 1 (`CONF_SVG_12`) | **6** | **7** | `CONF_SVG_28` `arch_jepa_predictor_twin.svg`, `CONF_SVG_32` `gen_flow_matching_field.svg`, `CONF_SVG_34` `rl_on_policy_distillation.svg`, `CONF_SVG_38` `math_latent_manifold_surface.svg`, `CONF_SVG_39` `math_contrastive_pull_push.svg`, `CONF_SVG_53` `layout_algorithm_card_frame.svg` |
| **Style 4: `Quantitative-Scaling-Grid`** | 0 | **2** | **2** | `CONF_SVG_40` `math_pareto_frontier_mini.svg`, `CONF_SVG_52` `layout_ablation_callout_arrow.svg` |
| **Style 5: `Bio-Spatial-Scientific`** | 1 (`CONF_SVG_08`) | **6** | **7** | `CONF_SVG_44` `bio_dna_sequence_ribbon.svg`, `CONF_SVG_45` `bio_protein_3d_ribbon_badge.svg`, `CONF_SVG_46` `bio_cell_expression_matrix.svg`, `CONF_SVG_47` `bio_wsi_patch_pyramid.svg`, `CONF_SVG_48` `bio_spatial_niche_graph.svg`, `CONF_SVG_49` `bio_perturbation_trajectory.svg` |
| **Style 6: `Tight-Budget-Compact`** | 0 | **1** | **1** | `CONF_SVG_54` `layout_checkmark_matrix_icons.svg` |
| **Style 9: `Agent-Loop-Schematic`** *(NEW)* | 0 | **10** | **10** | `CONF_SVG_13` `agent_llm_brain_core.svg`, `CONF_SVG_14` `agent_memory_cylinder.svg`, `CONF_SVG_15` `agent_working_context_stack.svg`, `CONF_SVG_16` `agent_tool_call_terminal.svg`, `CONF_SVG_17` `agent_web_search_node.svg`, `CONF_SVG_18` `agent_verifier_shield.svg`, `CONF_SVG_19` `agent_reflection_loop_arc.svg`, `CONF_SVG_20` `agent_trajectory_tree.svg`, `CONF_SVG_21` `agent_multiagent_bus.svg`, `CONF_SVG_22` `agent_skill_library_cards.svg` |
| **Style 9: `Frontier-TechReport-Scaling`** *(NEW)* | 0 | **2** | **2** | `CONF_SVG_33` `rl_grpo_group_rollout.svg`, `CONF_SVG_56` `layout_techreport_hero_header.svg` *(paired closely with `CONF_SVG_30`, `34`, `40`, `52`, `JNL_SVG_11`)* |
| **`Nature_Editorial_Journal`** *(Companion Skill)* | 0 | **12** | **12** | **Spatial Bio (`01_journal_spatial_bio`, 6)**: `JNL_SVG_01` `jnl_tissue_slice_roi_frame.svg`, `JNL_SVG_02` `jnl_multiomics_stack_layers.svg`, `JNL_SVG_03` `jnl_cohort_funnel_diagram.svg`, `JNL_SVG_04` `jnl_cell_lineage_bifurcation.svg`, `JNL_SVG_05` `jnl_ligand_receptor_interface.svg`, `JNL_SVG_06` `jnl_perturbation_screen_plate.svg`; **Editorial Stats (`02_journal_editorial_stats`, 6)**: `JNL_SVG_07` `jnl_cell_graphical_abstract_grid.svg`, `JNL_SVG_08` `jnl_nature_6panel_gridspec.svg`, `JNL_SVG_09` `jnl_significance_bracket_set.svg`, `JNL_SVG_10` `jnl_legend_colorbar_dock.svg`, `JNL_SVG_11` `jnl_benchmark_scorecard_header.svg`, `JNL_SVG_12` `jnl_orthogonal_validation_badge.svg` |

---

## 5. Drop-In Quick Style Router Rows (Integrated into `SKILL.md`)

Integrated directly beneath Style 7 (`Geometric-Primitive-Overview`) in `skills/top-conference-writing-figures/SKILL.md`:

| Style ID | Visual Archetype | Best Venues & Roles | Signature Visual Elements | Reference Crops (`assets/reference_crops/`) |
| :--- | :--- | :--- | :--- | :--- |
| **Style 9: `Agent-Loop-Schematic`** | Autonomous agent loops, episodic memory, tool sandboxes & self-evolution | ICLR, NeurIPS, ICML, ACL/EMNLP/COLM, AAAI/WWW, UIST/RSS, Frontier Agent Reports | Nested inner/outer reflection arcs, 3-tier memory separation (working stack vs. cylinder vs. skill deck), abstracted CLI/code-diff sandbox, Verifier shield (`✓`/`✗`), gray-ancestor MCTS/phylogenetic tree, geometric role-glyph legend (zero emojis/text walls) | `08_agent_loops_and_memory/*` (`C071` DGM, `C410` SEAL, `C015` Search-R1, `C277` ADAS, `C354` FLARE, `C377` HippoRAG, `C415` Hyperagents, `C424` AI Scientist, `C404` AlphaEvolve) |
| **Style 9: `Frontier-TechReport-Scaling`** | Page-1 multi-benchmark hero strips, GRPO/RLVR post-training & log-compute scaling | Frontier Lab TechReports (DeepSeek, Kimi, GLM, MiniMax, Meta, DeepMind, OpenAI) & ICLR/NeurIPS/ICML Scaling papers | One brand spotlight accent + stepped cool-gray competitors, grouped bars + 1M-context efficiency curves (`3.7×–13.7×` pills), axis-free sorted leaderboard cards (`%`/`Elo`/`$` safe), in-bar vendor badges + tool-gain stacks, dashed PPO-vs-GRPO rollout pipeline, log-log power laws | `09_frontier_techreport_benchmarks/*`, `04_scaling_and_quantitative_plots/*` (`C396` DeepSeek-V4, `C426` TTT-Discover, `C398` Kimi K3, `C400` GLM-5, `C397` MiniMax-01, `C411` Meta-Harness, `C429` IndexCache, `C421` Scaling Laws) |
