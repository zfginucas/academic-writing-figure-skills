# Matplotlib Craft Patterns & Visual Bug Prevention (CNS Print-Edition)

Concrete, battle-tested code patterns distilled from debugging real 300 DPI *Nature* / *Cell* / *Genome Biology* multi-panel figures at exact `7.2 in` (`183 mm`) print width.

---

## 1. Zero Missing-Glyph Warnings, Mathtext Compatibility & Zero Version Tags

Never pass raw code identifiers, unsupported `\text{}` / `\le` mathtext tokens (which break older Matplotlib 3.x parsers!), unsupported Unicode glyphs, or internal engineering version tags into Matplotlib strings:

| Buggy / Amateur Pattern | Clean CNS Publication Pattern |
| :--- | :--- |
| `r"$R^2_{\mathrm{depth}} \le \tau$"` or `r"$N>50\text{K}$"` (fails on Matplotlib 3.8!) | `r"$R^2_{\mathrm{depth}} \leq \tau$"` and `r"$N > 50\mathrm{K}$"` |
| `"Disjoint genes (A ∩ B = ∅)"` (missing `∅` $\to$ `□` box!) | `"Disjoint genes " + r"($A \cap B = \emptyset$)"` |
| `"Clean protein & ρ_scale"` (raw underscore `_`) | `r"Clean protein & $\rho_{\mathrm{scale}}$"` |
| `"Weickert-ATMS v5"`, `"Archival v4"`, `"Prune → v5"` | `"Weickert-ATMS"`, `"Weickert-ATMS+"`, `"− KME/SW2"` |

---

## 2. Exact Geometric Circles on Funkyheatmaps / Scorecards (Zero Stretched Ovals!)

On non-square axes (e.g., `xlim(-0.2, 7.2)` × `ylim(12, -1.8)`), calling `Ellipse((x, y), width=r, height=r)` in data coordinates stretches bubbles into ugly horizontal ovals!

**Deterministic Fix (`figure_kit.add_true_circle`)**: Compute physical inches-per-data-unit along X and Y from the exact axes fraction and `figsize`, then specify circle radii in physical inches (`0.025–0.070 in`):

```python
ax_w_in = ax_pos.width * fig.get_figwidth()
ax_h_in = ax_pos.height * fig.get_figheight()
in_per_x = ax_w_in / abs(xmax - xmin)
in_per_y = ax_h_in / abs(ymax - ymin)
ax.add_patch(Ellipse((xc, yc), width=2*r_in/in_per_x, height=2*r_in/in_per_y, ...))
```

---

## 3. Framed Zoomed ROIs & Avoiding Blank Tissue-Seam Traps

1. **Restoring crisp black frames after `ax.axis("off")`**: Calling `ax.axis("off")` hides all 4 spines even if you later set `sp.set_visible(True)`! On zoomed ROI insets (`ax_roi`), explicitly call:
   ```python
   ax_roi.axis("on")
   ax_roi.set_xticks([]); ax_roi.set_yticks([])
   for sp in ax_roi.spines.values():
       sp.set_visible(True); sp.set_edgecolor("#000000"); sp.set_linewidth(0.65)
   ```
2. **Never pick blind percentile ROIs without visual inspection**: Multi-piece slides (e.g., dual-section Visium HD LUAD) often have a blank white split near `x ∈ [45%, 55%]`! Always visually inspect every ROI crop at high resolution and verify it sits squarely inside dense, biologically informative tissue with zero empty seam.
3. **Avoid crossing zoom lines over sibling panels**: Place the focal method panel immediately adjacent to its zoomed ROI (`GT | Comparator | Proposed → Zoom ROI`) so dashed black zoom lines connect directly without crossing another panel.
4. **Laser-aligned horizontal baselines across multi-frame strips**: When placing `H&E` alongside scatter maps (`draw_he` + `draw_spatial`), pass `adjustable="box"` uniformly to EVERY frame (`ax.set_aspect("equal", adjustable="box")`) and match 1-line vs. 2-line titles across all frames so every title and top edge aligns on one straight horizontal line.

---

## 4. Eliminating Legend, Polyline & Annotation Collisions Deterministically

1. **Unboxed legends (`frameon=False`) in guaranteed whitespace**: Never wrap legends in gray boxes. Place them in structurally empty pockets (`upper right` on short top bars, `center left` on right-clustered dumbbells, or extend `ylim` by `1.2–1.5` empty rows for a single-row bottom legend).
2. **Zero zig-zag on mixed scaling curves**: On 2D log–log scaling landscapes, connect **only** the monotonic synthetic/subsampled ladder (`10K → 50K → 100K → 204K → 400K`) with a polyline; plot distinct native untiled mega-atlases (`339K OvCa`, `484K Liver`) as standalone star markers (`★`)!
3. **Off-scale CI annotations on forest plots**: Never let off-scale text (`+0.06→`, `←-0.02`) sit directly on top of error-bar lines or collide with adjacent fold-enrichment labels; offset vertically (`±0.22`) into clean whitespace and widen `xlim` slightly.
4. **Inline endpoint labels on slopegraphs**: Assign explicit vertical nudges (`dy_left`, `dy_right`) with thin `0.45 pt` leader hairlines whenever two methods share the same endpoint value.

---

## 5. High-Density Scatter Plots Without Bloated 50 MB PDFs

- Always pass `rasterized=True` on scatter clouds with `>10k` points while keeping all text, axes, scale bars, borders, arrows, and legends **100% vector** (keeps full 6-panel figures to `0.4–2.2 MB` PDFs!).
- Subsample panoramic 300k–500k overviews deterministically (`rng.choice(N, 120000, replace=False)`) while rendering zoomed ROIs at full native density.
- Always **Hungarian-align** predicted domain IDs (`figure_kit.align_labels_hungarian`) before color mapping so identical tissue regions share identical colors across Ground Truth and all compared methods.

---

## 6. Dual Export & Two-Pass High-Resolution Visual Audit

Always export **both** `.pdf` (for LaTeX) and `.png` (300 DPI) via `save_dual()`, confirm **0 Matplotlib warnings**, and inspect **100% of PNGs at `high` resolution** before integrating into LaTeX — fixing every single spotted micro-overlap or tissue-framing issue in a dedicated surgical polish pass.
