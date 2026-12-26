#!/usr/bin/env python3
"""Reusable Top-Tier Conference Figure & Diagram Kit (NeurIPS / ICML / ICLR / CVPR / ICCV / ECCV / MICCAI / AAAI / KDD).

Empirically calibrated from 348 accepted & award-winning conference PDFs (2022-2026).

Provides:
  - Exact 1:1 column widths (inches) for all 9 flagship conferences (single-col & double-col spanning)
  - 6 named conference visual style palettes loaded from assets/palettes/conference_palettes.json
  - Standardized 300 DPI Matplotlib rcParams with TrueType vector font embedding (pdf.fonttype=42)
  - Modular pastel architecture primitives: rounded module boxes, vertical dashed stage dividers,
    Snowflake (frozen) / Fire (trainable) status badges, and explicit Legend boxes
  - CV/Medical visual primitives: red/blue Zoom-in ROI inset callouts with leader lines
  - Quantitative plot primitives: Small Multiples grids with single shared bottom legend,
    28%-Curve + 70%-Grouped-Bar hybrids (with top numeric labels), and log-scale Pareto frontiers
  - Dual vector PDF + 300 DPI PNG export helper
"""
from __future__ import annotations

import json
import pathlib
from typing import Any, Sequence

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle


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
# 5. Dual Vector PDF + 300 DPI PNG Export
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
