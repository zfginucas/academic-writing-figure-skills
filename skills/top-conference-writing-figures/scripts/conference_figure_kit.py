#!/usr/bin/env python3
"""Reusable Top-Tier Conference Figure & Diagram Kit (NeurIPS / ICML / ICLR / CVPR / ICCV / ECCV / MICCAI / AAAI / KDD / ACL / COLM).

Empirically calibrated from 430 curated conference & frontier tech-report PDFs (286 v1 + 144 2024-2026 delta)
plus 60 page-by-page visually audited ICML/OT/SSL/Bio-ML papers.

Provides:
  - Exact 1:1 column widths (inches) for flagship conferences (single-col & double-col spanning)
  - 9 named conference visual style palettes loaded from assets/palettes/conference_palettes.json (v3.0.0)
  - Standardized 300 DPI Matplotlib rcParams with TrueType vector font embedding (pdf.fonttype=42)
  - Style 2 modular pastel architecture primitives, Style 1 zoom insets, Style 4 scaling/Pareto helpers
  - Style 7 zero-text-box geometric & statistical helpers (hyperspheres, OT couplings, dumbbells, aligned bars, CI forests)
  - Style 8 Agent-Loop-Schematic primitives (role-coded nodes & inner/outer reflection arcs)
  - Style 9 Frontier-TechReport-Scaling helper (one brand spotlight + stepped cool-gray competitor hero bars)
  - Machine-readable 56-SVG vector element catalog loader
  - Dual vector PDF + 300 DPI PNG export helper
"""
from __future__ import annotations

import json
import math
import pathlib
from typing import Any, Sequence

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle


# ---------------------------------------------------------------------------
# 1. Exact 9-Venue Column Geometry & 6 Visual Style Palettes
# ---------------------------------------------------------------------------
_ASSET_PALETTE_JSON = (
    pathlib.Path(__file__).resolve().parent.parent
    / "assets" / "palettes" / "conference_palettes.json"
)

VENUE_WIDTHS: dict[str, dict[str, float]] = {
    "NeurIPS": {"single": 5.50, "double": 5.50, "body_pt": 10.0},
    "ICLR":    {"single": 5.50, "double": 5.50, "body_pt": 10.0},
    "ICML":    {"single": 3.25, "double": 6.75, "body_pt": 10.0},
    "CVPR":    {"single": 3.25, "double": 6.875, "body_pt": 10.0},
    "ICCV":    {"single": 3.25, "double": 6.875, "body_pt": 10.0},
    "ECCV":    {"single": 4.80, "double": 4.80, "body_pt": 10.0},
    "MICCAI":  {"single": 4.80, "double": 4.80, "body_pt": 10.0},
    "AAAI":    {"single": 3.30, "double": 6.975, "body_pt": 10.0},
    "KDD":     {"single": 3.33, "double": 7.00, "body_pt": 9.0},
}

STYLE_PALETTES: dict[str, dict[str, Any]] = {}
if _ASSET_PALETTE_JSON.exists():
    _raw = json.loads(_ASSET_PALETTE_JSON.read_text(encoding="utf-8"))
    STYLE_PALETTES = {k: v["colors"] for k, v in _raw.get("styles", {}).items()}
else:
    STYLE_PALETTES = {
        "style2_modular_pastel_pipeline": {
            "module_blue_fill": "#DCE9F8", "module_blue_edge": "#4A7BB7",
            "module_lavender_fill": "#EAE3F7", "module_lavender_edge": "#7A63A8",
            "module_mint_fill": "#DCF2E9", "module_mint_edge": "#3D9978",
            "module_peach_fill": "#FDE8D7", "module_peach_edge": "#D97B3E",
            "module_rose_fill": "#FCE2E4", "module_rose_edge": "#C95B67",
            "stage_divider": "#94A3B8", "frozen_blue": "#3B82F6",
            "trainable_fire": "#EA580C", "loss_arrow_red": "#DC2626", "ink": "#1E293B",
        },
        "style4_quantitative_scaling_grid": {
            "ours_highlight": "#E86F1A", "ours_alt_navy": "#1D4A82",
            "baseline_cycle": ["#3E74AA", "#6B96C2", "#9FB9D3", "#7B95AF", "#A8B5C2"],
            "depth_ramp": ["#C6DBEF", "#80B1D3", "#4292C6", "#2171B5", "#084594"],
            "pareto_envelope": "#475569", "grid_hairline": "#E2E8F0", "ink": "#1E293B",
        },
    }


def get_figsize(venue: str = "CVPR", span: str = "double", aspect: float = 0.36) -> tuple[float, float]:
    """Return exact (width_in, height_in) for 1:1 LaTeX inclusion without font shrinkage.

    Args:
        venue: One of NeurIPS, ICLR, ICML, CVPR, ICCV, ECCV, MICCAI, AAAI, KDD.
        span: 'single' (1 column) or 'double' (full-width figure*).
        aspect: height / width ratio (e.g. 0.32-0.42 for full-width banners, 0.70-0.90 for 1-col).
    """
    v = VENUE_WIDTHS.get(venue, VENUE_WIDTHS["CVPR"])
    w = v["double"] if span == "double" else v["single"]
    return (w, round(w * aspect, 3))


def apply_conference_rcparams(venue: str = "CVPR", base_fontsize: float | None = None) -> None:
    """Configure crisp, despined, 300 DPI TrueType-embedded conference Matplotlib defaults."""
    body_pt = VENUE_WIDTHS.get(venue, {}).get("body_pt", 10.0)
    fs = base_fontsize if base_fontsize is not None else (7.8 if body_pt >= 10.0 else 7.2)
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
        "font.size": fs,
        "axes.titlesize": fs + 0.8,
        "axes.titleweight": "bold",
        "axes.labelsize": fs,
        "xtick.labelsize": max(7.0, fs - 0.8),
        "ytick.labelsize": max(7.0, fs - 0.8),
        "legend.fontsize": max(7.0, fs - 0.8),
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.linewidth": 0.75,
        "axes.edgecolor": "#334155",
        "xtick.color": "#334155",
        "ytick.color": "#334155",
        "text.color": "#1E293B",
        "grid.color": "#E2E8F0",
        "grid.linestyle": "--",
        "grid.linewidth": 0.6,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "figure.dpi": 300,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.04,
    })


# ---------------------------------------------------------------------------
# 2. Style 2 Primitives: Modular Pastel Architecture Diagrams
# ---------------------------------------------------------------------------
def draw_module_box(
    ax: plt.Axes,
    x: float,
    y: float,
    w: float,
    h: float,
    label: str,
    color_role: str = "blue",
    subtitle: str | None = None,
    status: str | None = None,  # 'frozen' or 'trainable'
    fontsize: float = 8.0,
) -> FancyBboxPatch:
    """Draw a UniAD/ReconVLA-style low-saturation pastel rounded module box with optional status dot."""
    pal = STYLE_PALETTES["style2_modular_pastel_pipeline"]
    fill = pal.get(f"module_{color_role}_fill", "#DCE9F8")
    edge = pal.get(f"module_{color_role}_edge", "#4A7BB7")
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.012,rounding_size=0.03",
        facecolor=fill, edgecolor=edge, linewidth=1.15, zorder=3,
    )
    ax.add_patch(box)
    if subtitle:
        ax.text(x + w / 2, y + h * 0.62, label, ha="center", va="center",
                fontsize=fontsize, fontweight="bold", color=pal["ink"], zorder=4)
        ax.text(x + w / 2, y + h * 0.30, subtitle, ha="center", va="center",
                fontsize=max(6.8, fontsize - 1.2), color="#475569", zorder=4)
    else:
        ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
                fontsize=fontsize, fontweight="bold", color=pal["ink"], zorder=4)

    if status in ("frozen", "trainable"):
        bx, by = x + w - 0.015, y + h - 0.015
        bg = "#EBF5FF" if status == "frozen" else "#FFF3E8"
        ec = pal["frozen_blue"] if status == "frozen" else pal["trainable_fire"]
        txt = "F" if status == "frozen" else "T"
        dot = Circle((bx, by), radius=min(w, h) * 0.16, facecolor=bg, edgecolor=ec, linewidth=1.1, zorder=5)
        ax.add_patch(dot)
        ax.text(bx, by, txt, ha="center", va="center", fontsize=6.5, fontweight="bold", color=ec, zorder=6)
    return box


def draw_stage_divider(
    ax: plt.Axes,
    x: float,
    y0: float,
    y1: float,
    left_title: str | None = None,
    right_title: str | None = None,
    fontsize: float = 7.8,
) -> None:
    """Draw a subtle vertical dashed phase separator (UniAD Style 2)."""
    ax.plot([x, x], [y0, y1], linestyle="--", linewidth=0.9, color="#94A3B8", zorder=1)
    if left_title:
        ax.text(x - 0.02, y0 - 0.03, left_title, ha="right", va="top",
                fontsize=fontsize, fontweight="bold", color="#475569")
    if right_title:
        ax.text(x + 0.02, y0 - 0.03, right_title, ha="left", va="top",
                fontsize=fontsize, fontweight="bold", color="#475569")


def draw_flow_arrow(
    ax: plt.Axes,
    start: tuple[float, float],
    end: tuple[float, float],
    kind: str = "forward",  # 'forward' or 'loss'
    rad: float = 0.0,
) -> FancyArrowPatch:
    """Draw a clean vector arrow (solid slate for forward, dashed red for training loss/grad)."""
    is_loss = kind == "loss"
    arr = FancyArrowPatch(
        start, end,
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle="-|>,head_length=4.5,head_width=2.6",
        linestyle="--" if is_loss else "-",
        linewidth=1.1,
        color="#DC2626" if is_loss else "#334155",
        zorder=4,
    )
    ax.add_patch(arr)
    return arr


def draw_legend_box(
    ax: plt.Axes,
    x: float,
    y: float,
    w: float,
    h: float,
    items: Sequence[tuple[str, str, str]],
    title: str = "Legend",
    fontsize: float = 7.2,
) -> None:
    """Draw a ReconVLA/GxVAEs-style explicit Legend Box inside an architecture diagram.

    Each item is (kind, color, label) where kind in {'dot', 'solid', 'dashed', 'swatch'}.
    """
    card = FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.01,rounding_size=0.02",
        facecolor="#FFFFFF", edgecolor="#CBD5E1", linewidth=0.9, zorder=5,
    )
    ax.add_patch(card)
    ax.text(x + 0.02, y + h - 0.03, title, ha="left", va="top",
            fontsize=fontsize, fontweight="bold", color="#1E293B", zorder=6)
    step = (h - 0.075) / max(1, len(items))
    for i, (kind, color, label) in enumerate(items):
        cy = y + h - 0.075 - (i + 0.5) * step
        sx0, sx1 = x + 0.02, x + 0.065
        if kind == "solid":
            ax.plot([sx0, sx1], [cy, cy], color=color, linewidth=1.3, zorder=6)
        elif kind == "dashed":
            ax.plot([sx0, sx1], [cy, cy], color=color, linewidth=1.3, linestyle="--", zorder=6)
        elif kind == "dot":
            ax.add_patch(Circle(((sx0 + sx1) / 2, cy), radius=min(0.014, step * 0.28),
                                facecolor="#FFFFFF", edgecolor=color, linewidth=1.2, zorder=6))
        else:
            ax.add_patch(Rectangle((sx0, cy - step * 0.22), sx1 - sx0, step * 0.44,
                                   facecolor=color, edgecolor="#475569", linewidth=0.6, zorder=6))
        ax.text(sx1 + 0.018, cy, label, ha="left", va="center",
                fontsize=max(6.6, fontsize - 0.3), color="#334155", zorder=6)


# ---------------------------------------------------------------------------
# 3. Style 1 Primitive: CV / Medical Zoom-In Inset Callout
# ---------------------------------------------------------------------------
def draw_zoom_inset(
    ax: plt.Axes,
    image: np.ndarray,
    roi: tuple[int, int, int, int],  # (x0, y0, w, h) in pixel coords
    inset_bounds: tuple[float, float, float, float],  # axes-fraction (x, y, w, h)
    color: str = "#DC2626",
    label: str | None = None,
) -> plt.Axes:
    """Attach a Mip-Splatting / CVPR-style crisp colored zoom-in inset to an image axis."""
    x0, y0, rw, rh = roi
    rect = Rectangle((x0, y0), rw, rh, fill=False, edgecolor=color, linewidth=1.8, zorder=5)
    ax.add_patch(rect)
    axins = ax.inset_axes(list(inset_bounds))
    axins.imshow(image[y0:y0 + rh, x0:x0 + rw])
    axins.set_xticks([])
    axins.set_yticks([])
    for sp in axins.spines.values():
        sp.set_edgecolor(color)
        sp.set_linewidth(1.8)
    if label:
        axins.set_title(label, fontsize=7.2, fontweight="bold", color=color, pad=2)
    return axins


# ---------------------------------------------------------------------------
# 4. Style 4 Primitives: Small Multiples, Curve+Bars Hybrid, Pareto Frontier
# ---------------------------------------------------------------------------
def make_small_multiples(
    nrows: int,
    ncols: int,
    venue: str = "NeurIPS",
    span: str = "double",
    aspect: float = 0.52,
    sharex: bool = False,
    sharey: bool = False,
) -> tuple[plt.Figure, np.ndarray]:
    """Create a tight Small-Multiples grid (1000-Layer RL style) leaving bottom room for 1 shared legend."""
    w, h = get_figsize(venue, span, aspect)
    fig, axes = plt.subplots(
        nrows, ncols, figsize=(w, h), sharex=sharex, sharey=sharey,
        gridspec_kw={"wspace": 0.28, "hspace": 0.42},
    )
    return fig, np.atleast_2d(axes)


def add_shared_bottom_legend(
    fig: plt.Figure,
    handles: Sequence[Any],
    labels: Sequence[str],
    ncol: int | None = None,
    y_offset: float = -0.02,
) -> None:
    """Attach a single horizontal legend centered below a Small Multiples grid."""
    fig.legend(
        handles, labels, loc="lower center",
        bbox_to_anchor=(0.5, y_offset),
        ncol=ncol or len(labels),
        frameon=False, handlelength=1.8, columnspacing=1.2,
    )


def plot_curve_plus_bars(
    venue: str = "ICML",
    aspect: float = 0.34,
) -> tuple[plt.Figure, plt.Axes, plt.Axes]:
    """Create the ICML 2026 'Flexibility Trap' 28%-Curve + 70%-Grouped-Bars dual-panel layout."""
    w, h = get_figsize(venue, "double", aspect)
    fig, (ax_left, ax_right) = plt.subplots(
        1, 2, figsize=(w, h), gridspec_kw={"width_ratios": [1.0, 2.45], "wspace": 0.22}
    )
    ax_left.grid(axis="y", alpha=0.65)
    ax_right.grid(axis="y", alpha=0.65)
    return fig, ax_left, ax_right


def annotate_bars(ax: plt.Axes, bars: Any, fmt: str = "{:.1f}", highlight_last: bool = True) -> None:
    """Print crisp exact numerical labels above bars, bolding the final 'Ours' bar."""
    n = len(bars)
    for i, bar in enumerate(bars):
        val = bar.get_height()
        is_ours = highlight_last and (i == n - 1)
        ax.text(
            bar.get_x() + bar.get_width() / 2.0,
            val,
            fmt.format(val),
            ha="center", va="bottom",
            fontsize=7.0 if is_ours else 6.6,
            fontweight="bold" if is_ours else "normal",
            color="#1E293B" if is_ours else "#475569",
            xytext=(0, 1.5),
            textcoords="offset points",
        ) if False else ax.annotate(
            fmt.format(val),
            xy=(bar.get_x() + bar.get_width() / 2.0, val),
            xytext=(0, 2.0), textcoords="offset points",
            ha="center", va="bottom",
            fontsize=7.0 if is_ours else 6.6,
            fontweight="bold" if is_ours else "normal",
            color="#1E293B" if is_ours else "#475569",
        )


def plot_pareto_frontier(
    ax: plt.Axes,
    xs: Sequence[float],
    ys: Sequence[float],
    labels: Sequence[str],
    ours_idx: int,
    xlabel: str = "Compute / Parameters (log scale)",
    ylabel: str = "Accuracy (%)",
    log_x: bool = True,
) -> None:
    """Plot an AgentGym-RL / SCOPE-style Cost-Quality Pareto frontier highlighting Ours as a star."""
    pal = STYLE_PALETTES["style4_quantitative_scaling_grid"]
    xs_a, ys_a = np.asarray(xs, dtype=float), np.asarray(ys, dtype=float)
    for i, (x, y, lbl) in enumerate(zip(xs_a, ys_a, labels)):
        if i == ours_idx:
            ax.scatter([x], [y], s=120, marker="*", color=pal["ours_highlight"],
                       edgecolor="#1E293B", linewidth=0.8, zorder=6, label=lbl)
            ax.annotate(lbl, (x, y), xytext=(5, 4), textcoords="offset points",
                        fontsize=7.5, fontweight="bold", color=pal["ours_highlight"])
        else:
            c = pal["baseline_cycle"][i % len(pal["baseline_cycle"])]
            ax.scatter([x], [y], s=42, marker="o", color=c, edgecolor="#FFFFFF",
                       linewidth=0.6, zorder=4)
            ax.annotate(lbl, (x, y), xytext=(4, -9), textcoords="offset points",
                        fontsize=6.8, color="#475569")

    # Compute upper-left Pareto front (lower x, higher y)
    order = np.argsort(xs_a)
    px, py = [], []
    best_y = -np.inf
    for idx in order:
        if ys_a[idx] > best_y:
            best_y = ys_a[idx]
            px.append(xs_a[idx])
            py.append(ys_a[idx])
    ax.plot(px, py, linestyle="--", linewidth=1.1, color=pal["pareto_envelope"], alpha=0.85, zorder=3)
    if log_x:
        ax.set_xscale("log")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(True, alpha=0.6)


# ---------------------------------------------------------------------------
# 5. Style 7 Primitives: Zero-Text-Box Geometric & Editorial Statistical Helpers
#    (Distilled from N=60 ICML/NeurIPS/ICLR visual audit — eliminates prose boxes!)
# ---------------------------------------------------------------------------
def draw_shaded_hypersphere(
    ax: plt.Axes,
    cx: float,
    cy: float,
    r: float,
    highlight: tuple[float, float] = (-0.32, 0.36),
    zorder: float = 1.0,
) -> Circle:
    """Render a soft monochrome 3D-shaded unit sphere S^{d-1} with wireframe equator (ICML20/ICML24 style)."""
    res = 120
    xs = np.linspace(-1.0, 1.0, res)
    ys = np.linspace(-1.0, 1.0, res)
    X, Y = np.meshgrid(xs, ys)
    R2 = X**2 + Y**2
    Z = np.sqrt(np.clip(1.0 - R2, 0.0, 1.0))
    lx, ly, lz = highlight[0], highlight[1], 0.85
    norm = math.sqrt(lx * lx + ly * ly + lz * lz)
    lam = np.clip((X * lx + Y * ly + Z * lz) / norm, 0.0, 1.0)
    shade = np.clip(0.86 + 0.14 * lam - 0.10 * np.sqrt(np.clip(R2, 0.0, 1.0)), 0.74, 0.995)
    rgba = np.zeros((res, res, 4))
    rgba[..., 0] = shade * 0.985
    rgba[..., 1] = shade * 0.990
    rgba[..., 2] = shade * 1.000
    rgba[..., 3] = np.where(R2 <= 1.0, 1.0, 0.0)
    ax.imshow(rgba, extent=[cx - r, cx + r, cy - r, cy + r],
              origin="lower", zorder=zorder, interpolation="bilinear")
    circ = Circle((cx, cy), r, facecolor="none", edgecolor="#9BA6B2", lw=0.7, zorder=zorder + 2)
    ax.add_patch(circ)
    th = np.linspace(0.0, np.pi, 60)
    ax.plot(cx + r * np.cos(th), cy - 0.28 * r * np.sin(th), color="#9BA6B2", lw=0.55, alpha=0.75, zorder=zorder + 1)
    ax.plot(cx + r * np.cos(th), cy + 0.28 * r * np.sin(th), color="#9BA6B2", lw=0.5, ls="--", alpha=0.5, zorder=zorder + 1)
    ax.plot(cx + 0.28 * r * np.sin(th), cy + r * np.cos(th), color="#B8C2CC", lw=0.45, ls=":", alpha=0.45, zorder=zorder + 1)
    ax.scatter([cx], [cy], s=4, color="#8A95A0", zorder=zorder + 2)
    return circ


def draw_matrix_heatmap_strip(
    ax: plt.Axes,
    x: float,
    y: float,
    w: float,
    h: float,
    data: np.ndarray,
    cmap_colors: Sequence[str] = ("#E8EEF4", "#F9FAFB", "#DF7E66", "#B83B24"),
    top_label: str | None = None,
    bottom_label: str | None = None,
    fontsize: float = 6.5,
) -> Rectangle:
    """Render a miniature data/expression matrix heatmap tile strip instead of a text box."""
    cmap = LinearSegmentedColormap.from_list("strip", list(cmap_colors))
    ax.imshow(data, cmap=cmap, extent=[x, x + w, y, y + h], origin="lower", aspect="auto", zorder=3)
    frame = Rectangle((x, y), w, h, facecolor="none", edgecolor="#7B8794", lw=0.6, zorder=4)
    ax.add_patch(frame)
    if top_label:
        ax.text(x + w / 2, y + h + 0.03 * h, top_label, fontsize=fontsize, fontweight="bold",
                color="#2B333C", ha="center", va="bottom")
    if bottom_label:
        ax.text(x + w / 2, y - 0.05 * h, bottom_label, fontsize=max(5.5, fontsize - 1.0),
                color="#525D68", ha="center", va="top")
    return frame


def draw_weight_spectrum(
    ax: plt.Axes,
    x: float,
    y: float,
    w: float,
    h: float,
    weights: Sequence[float],
    baseline: float = 1.0,
    hi_count: int = 5,
    lo_count: int = 6,
    hi_color: str = "#C84B31",
    lo_color: str = "#4A6FA5",
    mid_color: str = "#C5CDD5",
) -> None:
    """Plot a miniature ordered feature/gene weight bar spectrum with dashed baseline."""
    vals = np.asarray(weights, dtype=float)
    vmax = max(float(vals.max()) * 1.05, baseline * 1.2)
    ax.plot([x, x + w], [y, y], color="#8E99A4", lw=0.6, zorder=2)
    y_base = y + h * (baseline / vmax)
    ax.plot([x, x + w], [y_base, y_base], color="#A0ACB8", lw=0.5, ls="--", zorder=2)
    xs = np.linspace(x + 0.02 * w, x + 0.98 * w, len(vals))
    bw = (xs[1] - xs[0]) * 0.72 if len(vals) > 1 else w * 0.5
    for idx, (bx, v) in enumerate(zip(xs, vals)):
        col = hi_color if idx < hi_count else (lo_color if idx >= len(vals) - lo_count else mid_color)
        ax.add_patch(Rectangle((bx - bw / 2, y), bw, h * (v / vmax), facecolor=col, edgecolor="none", zorder=3))


def draw_bipartite_attention(
    ax: plt.Axes,
    x_left: float,
    x_right: float,
    y0: float,
    y1: float,
    weights: np.ndarray,
    color: str = "#1F6E7A",
) -> None:
    """Draw a miniature cross-pool / bipartite attention chord diagram."""
    n_l, n_r = weights.shape
    yls = np.linspace(y0, y1, n_l)
    yrs = np.linspace(y0, y1, n_r)
    wmax = max(float(weights.max()), 1e-8)
    for i, yl in enumerate(yls):
        for j, yr in enumerate(yrs):
            wn = float(weights[i, j]) / wmax
            if wn > 0.22:
                ax.plot([x_left, x_right], [yl, yr], color=color, lw=0.35 + 0.9 * wn,
                        alpha=0.16 + 0.48 * wn, zorder=2.5)
    ax.scatter([x_left] * n_l, yls, s=16, facecolor="white", edgecolor=color, lw=0.85, zorder=4)
    ax.scatter([x_right] * n_r, yrs, s=16, facecolor=color, edgecolor="white", lw=0.4, zorder=4)


def draw_eigen_spectrum(
    ax: plt.Axes,
    x: float,
    y: float,
    w: float,
    h: float,
    stabilized: Sequence[float],
    collapsed: Sequence[float] | None = None,
    bar_color: str = "#1F6E7A",
    collapse_color: str = "#C84B31",
) -> None:
    """Plot a miniature backbone singular/eigenvalue bar spectrum with optional dashed collapse curve."""
    ax.plot([x, x + w], [y, y], color="#8E99A4", lw=0.6, zorder=2)
    ax.plot([x, x], [y, y + h], color="#8E99A4", lw=0.6, zorder=2)
    s_arr = np.asarray(stabilized, dtype=float)
    xs = np.linspace(x + 0.05 * w, x + 0.95 * w, len(s_arr))
    bw = (xs[1] - xs[0]) * 0.68 if len(s_arr) > 1 else w * 0.5
    smax = max(float(s_arr.max()), float(np.max(collapsed)) if collapsed is not None else 0.0, 1e-8)
    for bx, v in zip(xs, s_arr):
        ax.add_patch(Rectangle((bx - bw / 2, y), bw, h * (v / smax),
                               facecolor=bar_color, alpha=0.78, edgecolor="none", zorder=3))
    if collapsed is not None:
        c_arr = np.asarray(collapsed, dtype=float)
        ax.plot(xs[:len(c_arr)], y + h * (c_arr / smax), color=collapse_color, lw=0.95, ls="--", zorder=4)


def draw_ot_coupling_with_marginals(
    ax: plt.Axes,
    x: float,
    y: float,
    size: float,
    coupling: np.ndarray,
    row_marginals: Sequence[float] | None = None,
    cmap_colors: Sequence[str] = ("#FFFFFF", "#F9EAE5", "#E49179", "#C84B31"),
    marginal_color: str = "#C48426",
) -> None:
    """Draw a sparse Optimal Transport coupling matrix P(j|i) with optional unequal left marginal mass bars."""
    n = coupling.shape[0]
    cmap = LinearSegmentedColormap.from_list("ot_seq", list(cmap_colors))
    ax.imshow(coupling, cmap=cmap, vmin=0.0, vmax=max(float(coupling.max()), 1e-6),
              extent=[x, x + size, y, y + size], origin="upper", aspect="equal", zorder=3)
    for k in range(n + 1):
        gp = k * (size / n)
        ax.plot([x + gp, x + gp], [y, y + size], color="white", lw=0.45, zorder=3.5)
        ax.plot([x, x + size], [y + gp, y + gp], color="white", lw=0.45, zorder=3.5)
    ax.add_patch(Rectangle((x, y), size, size, facecolor="none", edgecolor="#7B8794", lw=0.65, zorder=4))
    if row_marginals is not None:
        rm = np.asarray(row_marginals, dtype=float)
        rm = rm / max(float(rm.max()), 1e-8)
        rh = (size / n) * 0.66
        max_bar = size * 0.24
        for i, v in enumerate(rm):
            yc = y + size - (i + 0.5) * (size / n)
            blen = max_bar * v
            ax.add_patch(Rectangle((x - 0.04 * size - blen, yc - rh / 2), blen, rh,
                                   facecolor=marginal_color, alpha=0.82, edgecolor="none", zorder=3.5))


def draw_cell_glyph(
    ax: plt.Axes,
    x: float,
    y: float,
    r: float = 0.06,
    edge: str = "#2B333C",
    fill: str = "#FFFFFF",
    nucleus_color: str = "#1F6E7A",
    lw: float = 0.8,
    zorder: float = 6.0,
) -> None:
    """Draw a crisp CloneOT-style cell-with-nucleus bio glyph."""
    ax.add_patch(Circle((x, y), r, facecolor=fill, edgecolor=edge, lw=lw, zorder=zorder))
    ax.add_patch(Circle((x + r * 0.12, y - r * 0.06), r * 0.44,
                        facecolor=nucleus_color, edgecolor="none", alpha=0.85, zorder=zorder + 0.2))


def draw_fire_badge(ax: plt.Axes, cx: float, cy: float, r: float = 0.055, zorder: float = 7.0) -> None:
    """Draw a pure-vector trainable Fire badge (zero emoji font dependency)."""
    ax.add_patch(Circle((cx, cy), r, facecolor="#FFF1E6", edgecolor="#EA580C", lw=0.75, zorder=zorder))
    outer = [(cx, cy + r * 0.68), (cx + r * 0.42, cy + r * 0.05), (cx + r * 0.28, cy - r * 0.50),
             (cx, cy - r * 0.58), (cx - r * 0.34, cy - r * 0.44), (cx - r * 0.40, cy + r * 0.10)]
    inner = [(cx, cy + r * 0.16), (cx + r * 0.18, cy - r * 0.28), (cx, cy - r * 0.44), (cx - r * 0.18, cy - r * 0.26)]
    ax.add_patch(Polygon(outer, closed=True, facecolor="#EA580C", edgecolor="none", zorder=zorder + 0.2))
    ax.add_patch(Polygon(inner, closed=True, facecolor="#FBBF24", edgecolor="none", zorder=zorder + 0.3))


def draw_snowflake_badge(ax: plt.Axes, cx: float, cy: float, r: float = 0.055, zorder: float = 7.0) -> None:
    """Draw a pure-vector frozen Snowflake badge (zero emoji font dependency)."""
    ax.add_patch(Circle((cx, cy), r, facecolor="#EBF5FF", edgecolor="#2563EB", lw=0.75, zorder=zorder))
    for k in range(3):
        ang = math.radians(k * 60.0 + 30.0)
        dx, dy = r * 0.64 * math.cos(ang), r * 0.64 * math.sin(ang)
        ax.plot([cx - dx, cx + dx], [cy - dy, cy + dy], color="#2563EB", lw=0.75,
                solid_capstyle="round", zorder=zorder + 0.2)
    ax.scatter([cx], [cy], s=4, color="#2563EB", zorder=zorder + 0.3)


def plot_paired_dumbbell(
    ax: plt.Axes,
    labels: Sequence[str],
    ctrl_vals: Sequence[float],
    true_vals: Sequence[float],
    colors: Sequence[str] | None = None,
    sig_flags: Sequence[bool] | None = None,
    ref_line: float | None = None,
    xlabel: str = "Metric (%)",
) -> None:
    """Plot a despined horizontal paired-lift dumbbell chart (hollow control -> solid model)."""
    n = len(labels)
    ys = np.arange(n)[::-1]
    cols = list(colors) if colors is not None else ["#8E99A4"] * n
    sigs = list(sig_flags) if sig_flags is not None else [False] * n
    if ref_line is not None:
        ax.axvline(ref_line, color="#2B333C", lw=0.85, ls="--", zorder=1)
    for y, c_v, t_v, col, sig in zip(ys, ctrl_vals, true_vals, cols, sigs):
        ax.axhline(y, color="#DCE1E6", lw=0.4, zorder=0)
        ax.plot([c_v, t_v], [y, y], color=col, lw=1.5, alpha=0.85, zorder=2)
        ax.scatter([c_v], [y], s=18, facecolor="white", edgecolor="#7B8794", lw=0.8, zorder=3)
        ax.scatter([t_v], [y], s=26, facecolor=col, edgecolor="white", lw=0.45, zorder=4)
        ax.text(max(c_v, t_v) + 0.35, y, f"{t_v:.1f}%" + ("*" if sig else ""),
                fontsize=6.2, va="center", ha="left", color=col, fontweight="bold" if sig else "normal")
    ax.set_yticks(ys)
    ax.set_yticklabels(labels)
    ax.set_xlabel(xlabel)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def plot_aligned_dual_bars(
    ax_left: plt.Axes,
    ax_right: plt.Axes,
    labels: Sequence[str],
    left_vals: Sequence[float],
    right_vals: Sequence[float],
    colors: Sequence[str],
    left_xlabel: str,
    right_xlabel: str,
    left_xlim: tuple[float, float] | None = None,
    right_xlim: tuple[float, float] | None = None,
) -> None:
    """Plot two borderless horizontal bar columns sharing one y-axis (clean replacement for dual y-axes)."""
    ys = np.arange(len(labels))[::-1]
    l_min = left_xlim[0] if left_xlim else 0.0
    r_min = right_xlim[0] if right_xlim else 0.0
    for y, lv, rv, col in zip(ys, left_vals, right_vals, colors):
        ax_left.barh(y, lv - l_min, left=l_min, height=0.56, color=col, alpha=0.85, edgecolor="none", zorder=2)
        ax_right.barh(y, rv - r_min, left=r_min, height=0.56, color=col, alpha=0.85, edgecolor="none", zorder=2)
    ax_left.set_yticks(ys)
    ax_left.set_yticklabels(labels)
    plt.setp(ax_right.get_yticklabels(), visible=False)
    ax_right.tick_params(axis="y", length=0)
    if left_xlim:
        ax_left.set_xlim(*left_xlim)
    if right_xlim:
        ax_right.set_xlim(*right_xlim)
    ax_left.set_xlabel(left_xlabel)
    ax_right.set_xlabel(right_xlabel)
    for ax in (ax_left, ax_right):
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)


def plot_ci_forest(
    ax: plt.Axes,
    labels: Sequence[str],
    ests: Sequence[float],
    los: Sequence[float],
    his: Sequence[float],
    colors: Sequence[str] | None = None,
    sig_flags: Sequence[bool] | None = None,
    xlabel: str = "Effect size (95% CI)",
) -> None:
    """Plot a clean horizontal 95% CI forest plot with shaded positive half-plane."""
    n = len(labels)
    ys = np.arange(n)[::-1]
    cols = list(colors) if colors is not None else ["#1F6E7A"] * n
    sigs = list(sig_flags) if sig_flags is not None else [False] * n
    xmax = max(float(np.max(his)) * 1.25, 0.5)
    xmin = min(float(np.min(los)) * 1.2, -0.3)
    ax.axvspan(0.0, xmax, facecolor="#F5F9F8", alpha=0.75, zorder=0)
    ax.axvline(0.0, color="#2B333C", lw=0.75, ls="--", zorder=1)
    for y, est, lo, hi, col, sig in zip(ys, ests, los, his, cols, sigs):
        ax.plot([lo, hi], [y, y], color=col, lw=1.35, zorder=2.5)
        ax.plot([lo, lo], [y - 0.12, y + 0.12], color=col, lw=0.85, zorder=2.5)
        ax.plot([hi, hi], [y - 0.12, y + 0.12], color=col, lw=0.85, zorder=2.5)
        ax.scatter([est], [y], s=24 if sig else 18, facecolor=col, edgecolor="white", lw=0.45, zorder=3.5)
        ax.text(hi + (xmax - xmin) * 0.025, y, f"{est:+.2f}" + ("*" if sig else ""),
                fontsize=6.0, va="center", ha="left", fontweight="bold" if sig else "normal", color=col)
    ax.set_yticks(ys)
    ax.set_yticklabels(labels)
    ax.set_xlim(xmin, xmax * 1.15)
    ax.set_xlabel(xlabel)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


# ---------------------------------------------------------------------------
# 6. Style 8 & Style 9 Primitives + 56-SVG Vector Catalog Loader
#    (Distilled from N = 144 2024-2026 Delta Audit & Frontier Lab TechReports)
# ---------------------------------------------------------------------------
def draw_agent_loop_node(
    ax: plt.Axes,
    x: float,
    y: float,
    w: float,
    h: float,
    label: str,
    role: str = "policy",  # 'policy', 'verifier', 'tool', 'reflection', 'memory'
    subtitle: str | None = None,
    fontsize: float = 7.6,
) -> FancyBboxPatch:
    """Draw a Style 8 Agent-Loop-Schematic semantic node (clean slate border, zero drop shadows)."""
    pal = STYLE_PALETTES.get("style8_agent_loop_schematic", {})
    role_map = {
        "policy":     (pal.get("policy_gold_fill", "#E8D47A"), "#9A7D1E"),
        "verifier":   (pal.get("verifier_sage_fill", "#DCEFD3"), pal.get("verifier_emerald", "#189858")),
        "tool":       (pal.get("tool_sky_fill", "#B8D8E8"), pal.get("tool_cobalt", "#3878E8")),
        "reflection": (pal.get("reflection_apricot_fill", "#FBE2D0"), "#C26D2D"),
        "memory":     (pal.get("container_slate_bg", "#E6EBF0"), pal.get("border_slate", "#475569")),
    }
    fc, ec = role_map.get(role, ("#F8F9FA", "#475569"))
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.01,rounding_size=0.028",
        facecolor=fc, edgecolor=ec, linewidth=1.1, zorder=3,
    )
    ax.add_patch(box)
    ink = pal.get("ink", "#1E293B")
    if subtitle:
        ax.text(x + w / 2, y + h * 0.63, label, ha="center", va="center",
                fontsize=fontsize, fontweight="bold", color=ink, zorder=4)
        ax.text(x + w / 2, y + h * 0.28, subtitle, ha="center", va="center",
                fontsize=max(6.4, fontsize - 1.2), color="#475569", zorder=4)
    else:
        ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
                fontsize=fontsize, fontweight="bold", color=ink, zorder=4)
    return box


def draw_reflection_arc(
    ax: plt.Axes,
    start: tuple[float, float],
    end: tuple[float, float],
    label: str | None = None,
    outer: bool = True,
    rad: float = 0.32,
    color: str = "#475569",
    fontsize: float = 6.8,
) -> FancyArrowPatch:
    """Draw a Style 8 curved inner-execution (solid) or outer-reflection/evolution (dashed) feedback arc."""
    arr = FancyArrowPatch(
        start, end,
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle="-|>,head_length=4.5,head_width=2.6",
        linestyle="--" if outer else "-",
        linewidth=1.15,
        color=color,
        zorder=4,
    )
    ax.add_patch(arr)
    if label:
        mx = 0.5 * (start[0] + end[0])
        my = 0.5 * (start[1] + end[1])
        dx, dy = end[0] - start[0], end[1] - start[1]
        # Perpendicular offset matching arc3 curvature direction
        nx, ny = dy * rad * 0.52, -dx * rad * 0.52
        ax.text(
            mx + nx, my + ny, label,
            ha="center", va="center", fontsize=fontsize, fontweight="bold", color=color,
            bbox=dict(boxstyle="round,pad=0.18", facecolor="#FFFFFF", edgecolor=color, linewidth=0.7),
            zorder=6,
        )
    return arr


def plot_techreport_hero_bars(
    ax: plt.Axes,
    benchmarks: Sequence[str],
    scores_by_model: dict[str, Sequence[float]],
    ours_model: str,
    spotlight_color: str | None = None,
    hatch_ours: bool = True,
    value_fmt: str = "{:.1f}",
    ylabel: str = "Score (%)",
) -> None:
    """Plot a Style 9 Frontier-TechReport-Scaling grouped hero bar chart (1 spotlight accent + cool-gray field)."""
    pal = STYLE_PALETTES.get("style9_frontier_techreport_scaling", {})
    spot = spotlight_color or pal.get("spotlight_cobalt", "#4F6EF7")
    grays = pal.get("competitor_gray_ramp", ["#64748B", "#94A3B8", "#CBD5E1", "#E2E8F0"])
    models = list(scores_by_model.keys())
    n_bench = len(benchmarks)
    n_mod = len(models)
    xs = np.arange(n_bench, dtype=float)
    total_w = 0.78
    bw = total_w / max(1, n_mod)

    g_idx = 0
    for m_i, m_name in enumerate(models):
        vals = np.asarray(scores_by_model[m_name], dtype=float)
        offs = xs - total_w / 2.0 + (m_i + 0.5) * bw
        is_ours = (m_name == ours_model)
        if is_ours:
            bars = ax.bar(
                offs, vals, width=bw * 0.90, color=spot,
                edgecolor="#FFFFFF" if hatch_ours else "none",
                hatch="///" if hatch_ours else None,
                linewidth=0.4 if hatch_ours else 0.0,
                label=m_name, zorder=4,
            )
            for b, v in zip(bars, vals):
                ax.annotate(
                    value_fmt.format(v),
                    xy=(b.get_x() + b.get_width() / 2.0, v),
                    xytext=(0, 2.2), textcoords="offset points",
                    ha="center", va="bottom", fontsize=6.8, fontweight="bold", color=spot,
                )
        else:
            col = grays[g_idx % len(grays)]
            g_idx += 1
            ax.bar(offs, vals, width=bw * 0.90, color=col, edgecolor="none", label=m_name, zorder=3)

    ax.set_xticks(xs)
    ax.set_xticklabels(benchmarks)
    ax.set_ylabel(ylabel)
    ax.set_ylim(0, max(float(np.max(v)) for v in scores_by_model.values()) * 1.16)
    ax.grid(axis="y", alpha=0.55, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.14), ncol=min(4, n_mod), frameon=False)


def load_vector_element_catalog(family: str | None = None, style: str | None = None) -> list[dict[str, Any]]:
    """Load the 56 live conference SVG primitives with resolved absolute file paths."""
    svg_dir = pathlib.Path(__file__).resolve().parent.parent / "assets" / "vector_elements"
    man_path = svg_dir / "elements_manifest.json"
    if not man_path.exists():
        return []
    elements = json.loads(man_path.read_text(encoding="utf-8")).get("elements", [])
    out: list[dict[str, Any]] = []
    for el in elements:
        if family and el.get("family") != family:
            continue
        if style and style.lower() not in str(el.get("style", "")).lower():
            continue
        rec = dict(el)
        rec["abs_path"] = str(svg_dir / el["relative_path"])
        out.append(rec)
    return out


# ---------------------------------------------------------------------------
# 7. Dual Vector PDF + 300 DPI PNG Export
# ---------------------------------------------------------------------------
def save_conference_fig(fig: plt.Figure, out_stem: str | pathlib.Path, dpi: int = 300) -> tuple[pathlib.Path, pathlib.Path]:
    """Save both vector PDF (TrueType embedded) and 300 DPI PNG for mandatory visual QA."""
    stem = pathlib.Path(out_stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    pdf_path = stem.with_suffix(".pdf")
    png_path = stem.with_suffix(".png")
    fig.savefig(pdf_path, format="pdf", bbox_inches="tight", pad_inches=0.04)
    fig.savefig(png_path, format="png", dpi=dpi, bbox_inches="tight", pad_inches=0.04)
    return pdf_path, png_path
