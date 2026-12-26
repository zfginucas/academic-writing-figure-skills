# Matplotlib Craft Patterns & Visual Bug Prevention

Concrete code patterns distilled from debugging real 300 DPI multi-panel publication figures.

---

## 1. Zero Missing-Glyph Warnings & Zero Raw Underscores

Never pass raw code identifiers or unsupported Arial Unicode symbols directly into Matplotlib strings:

| Buggy Pattern (Triggers Warnings or Looks Amateur) | Clean Publication Pattern |
| :--- | :--- |
| `"Disjoint genes\n(A ∩ B = ∅)"` (Arial lacks `∅` $\to$ renders `□`!) | `"Disjoint genes\n" + r"($A \cap B = \emptyset$)"` |
| `"Clean protein & ρ_scale"` (raw underscore `_`) | `r"Clean protein & $\rho_{\mathrm{scale}}$"` |
| `"Equal-k_sel official controls"` | `r"Equal-$k_{\mathrm{sel}}$ official controls"` |
| `Peer_SpatialAgent_Qwen`, `Spatial_AnisoMod` on y-axis | Clean display names: `Peer SpatialAgent (Qwen4)`, `Spatial AnisoMod` |

---

## 2. Eliminating Legend & Annotation Overlaps Deterministically

Never hope `loc="best"` will behave nicely across dense multi-panel grids. Use deterministic spatial budgeting:

1. **Bottom/top headroom trick for horizontal dot/dumbbell charts**:
   Extend `ylim` by `1.3–1.6` empty rows (`ax.set_ylim(-1.55, n_rows - 0.35)`) and place a sleek horizontal 1-row legend (`loc="lower center", ncol=3, frameon=False`) directly inside the reserved empty band. **Guarantees 0% data occlusion.**
2. **Shaded cliff annotations**:
   When plotting high-y OOM `X` markers on log-scale runtime curves, place the warning label text block *below* the `X` markers and *above* the linear CPU curve inside the shaded zone—never at the same y-level as the markers.
3. **Inline endpoint labels on paired slopegraphs**:
   When multiple lines converge near the right edge, compute small vertical nudges (`dy = +0.006 / 0.0 / -0.006`) explicitly per series and place reference-line labels (e.g., peer agents) centered in open whitespace rather than stacked on top of left-axis numbers.
4. **Bar value labels near `x = 0`**:
   When plotting `0.00` horizontal bars or lollipops, add a `+0.035` offset from `x = 0` so the text never touches the y-axis spine.

---

## 3. High-Density Scatter Plots Without Bloated 50 MB PDFs

Spatial transcriptomics slides often have 50k–550k points. Plotting them as unrasterized vector circles creates 40–100 MB PDFs that freeze PDF viewers!

**Fix**:
- Always pass `rasterized=True` to high-point-count `ax.scatter(...)` calls while keeping all axes, scale bars, borders, titles, arrows, and legends **100% vector**.
- On 500k+ cell panoramic panels, deterministically subsample display points (e.g., `rng = np.random.default_rng(42); idx = np.sort(rng.choice(N, 75000, replace=False))`) for the whole-slide overview, and plot the zoomed ROI at **native unsubsampled resolution** so every micro-anatomical boundary is razor sharp while keeping each figure PDF at ~1–2 MB.
- Always **Hungarian-align** predicted domain IDs (`figure_kit.align_labels_hungarian(pred, gt)`) before mapping to `DOM_PAL` so identical biological compartments render in identical colors across ground truth and all compared methods!

---

## 4. Dual Export & Mandatory Post-Render Visual Audit

Always export **both** `.pdf` (vector text + rasterized dense scatters for LaTeX) and `.png` (300 DPI for direct vision inspection):

```python
save_dual(fig, figs_dir / "fig3_megascale_and_atlas")
```

After running the script:
1. Confirm **0 Matplotlib warnings** in stdout/stderr.
2. Visually inspect **every single `.png`** at high resolution before proceeding to LaTeX compilation. Never assume a layout looks clean from coordinates alone!
