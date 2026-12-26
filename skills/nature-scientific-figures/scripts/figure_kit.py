#!/usr/bin/env python3
"""Reusable Publication-Grade Scientific Figure Kit (Nature / DEVO Editorial Standard).

Provides:
  - Editorial colorblind-conscious pastel palette & domain color cycle
  - Standardized 300 DPI Matplotlib rcParams with TrueType vector font embedding (fonttype=42)
  - Border-connected flood-fill alpha matting for text-free AI scientific sprite sheets
  - Vector arrows, Nature-style lowercase bold panel labels, physical scale bars
  - Cubic Bezier Sankey / bipartite alluvial ribbons
  - Hungarian label alignment for cross-method spatial color consistency
  - Dual PDF + 300 DPI PNG export helper
"""
from __future__ import annotations

import pathlib
from typing import Sequence

import numpy as np
from PIL import Image
from scipy import ndimage
from scipy.optimize import linear_sum_assignment

import matplotlib
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.offsetbox import AnnotationBbox, OffsetImage
from matplotlib.patches import FancyArrowPatch, PathPatch
from matplotlib.path import Path


# ---------------------------------------------------------------------------
# 1. Editorial Pastel Palette & Sequential Colormaps
# ---------------------------------------------------------------------------
PALETTE: dict[str, str] = {
    "blue":   "#4874A6",  # Primary proposed method
    "teal":   "#4A9A8E",  # Secondary proposed / PASS / rescued
    "ochre":  "#D48850",  # Accent arm / GPU control
    "lav":    "#7A69A6",  # Zero-cost verifier / selection control
    "rose":   "#CC6668",  # Alert / ABSTAIN / OOM / regression
    "slate":  "#64748B",  # Secondary text / borders
    "muted":  "#94A3B8",  # Background dots / hairlines
    "ink":    "#1E293B",  # Primary text / star borders
    "sand":   "#E5BE76",  # Partial consensus / highlight fill
    "gpa":    "#98A2AE",  # Neutral general-purpose baseline
    "umber":  "#8E6E5E",  # Classic static baseline
    "pink":   "#B86B8B",  # Peer agent accent
}

DOM_PAL: list[str] = [
    "#4E79A7", "#E18D52", "#59A18E", "#C46D8A", "#8B74A8",
    "#D4B24C", "#6BA6C9", "#A86454", "#76A868", "#B57DA8",
]

CMAP_BLUE = LinearSegmentedColormap.from_list("ed_blue", ["#F2F4F7", "#BDD4EB", "#4874A6", "#16335A"])
CMAP_ROSE = LinearSegmentedColormap.from_list("ed_rose", ["#F5F3F4", "#EABCC0", "#C85A62", "#6E1423"])
CMAP_TEAL = LinearSegmentedColormap.from_list("ed_teal", ["#F2F6F5", "#A8DBD1", "#358A7E", "#0F453E"])
CMAP_GOLD = LinearSegmentedColormap.from_list("ed_gold", ["#F6F4EF", "#F0D18C", "#D48834", "#7A3A0E"])


# ---------------------------------------------------------------------------
# 2. Nature-Standard Matplotlib Configuration
# ---------------------------------------------------------------------------
def apply_nature_rcparams(base_fontsize: float = 7.5) -> None:
    """Configure clean editorial Matplotlib defaults with TrueType font embedding."""
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
        "font.size": base_fontsize,
        "axes.titlesize": base_fontsize + 0.5,
        "axes.titleweight": "bold",
        "axes.labelsize": base_fontsize - 0.3,
        "xtick.labelsize": base_fontsize - 1.2,
        "ytick.labelsize": base_fontsize - 1.2,
        "legend.fontsize": base_fontsize - 1.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.linewidth": 0.65,
        "xtick.major.width": 0.6,
        "ytick.major.width": 0.6,
        "xtick.major.size": 2.5,
        "ytick.major.size": 2.5,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "figure.dpi": 300,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.06,
    })


# ---------------------------------------------------------------------------
# 3. Hybrid AI Sprite-Sheet Border Flood-Fill Alpha Matting
# ---------------------------------------------------------------------------
def crop_sprite_alpha(
    sheet_path: str | pathlib.Path,
    box: tuple[int, int, int, int],
    pad: int = 8,
    white_thresh: float = 241.0,
) -> np.ndarray:
    """Crop an icon from a white-background sprite sheet with border-connected alpha matting.

    Preserves enclosed white interior highlights while smoothly removing outer white background.
    Returns float32 RGBA array in [0, 1].
    """
    im = np.array(Image.open(sheet_path).convert("RGB"))
    h, w, _ = im.shape
    x0, y0, x1, y1 = box
    x0 = max(0, x0 - pad)
    y0 = max(0, y0 - pad)
    x1 = min(w, x1 + pad)
    y1 = min(h, y1 + pad)
    sub = im[y0:y1, x0:x1].astype(np.float32)

    is_white = np.all(sub > white_thresh, axis=2)
    seed = np.zeros_like(is_white)
    seed[0, :] = is_white[0, :]
    seed[-1, :] = is_white[-1, :]
    seed[:, 0] = is_white[:, 0]
    seed[:, -1] = is_white[:, -1]

    bg = ndimage.binary_propagation(seed, mask=is_white)
    dist_bg = ndimage.distance_transform_edt(~bg)
    alpha = np.where(bg, 0.0, np.clip(dist_bg / 1.4, 0.25, 1.0))

    near_bg = ndimage.binary_dilation(bg, iterations=2) & (~bg)
    lum = sub.mean(axis=2)
    alpha = np.where(near_bg & (lum > 235.0), np.clip((252.0 - lum) / 18.0, 0.0, 1.0), alpha)

    rgba = np.zeros((sub.shape[0], sub.shape[1], 4), dtype=np.float32)
    rgba[..., :3] = sub / 255.0
    rgba[..., 3] = alpha
    return rgba


def place_sprite(
    ax: plt.Axes,
    rgba: np.ndarray,
    xy: tuple[float, float],
    zoom: float = 0.14,
    zorder: int = 5,
) -> AnnotationBbox:
    """Composite an alpha-matted RGBA sprite onto a Matplotlib axis with Lanczos resampling."""
    ab = AnnotationBbox(
        OffsetImage(rgba, zoom=zoom, interpolation="lanczos"),
        xy,
        frameon=False,
        box_alignment=(0.5, 0.5),
        zorder=zorder,
    )
    ax.add_artist(ab)
    return ab


# ---------------------------------------------------------------------------
# 4. Vector Layout & Geometry Primitives
# ---------------------------------------------------------------------------
def panel_label(ax: plt.Axes, label: str, x: float = -0.08, y: float = 1.08, fontsize: float = 11.0) -> None:
    """Place a Nature-style lowercase bold panel letter at top-left of an axis."""
    ax.text(
        x, y, label,
        transform=ax.transAxes,
        fontsize=fontsize,
        fontweight="bold",
        va="top",
        ha="left",
        color="#000000",
    )


def draw_arrow(
    ax: plt.Axes,
    p0: tuple[float, float],
    p1: tuple[float, float],
    color: str = PALETTE["slate"],
    lw: float = 0.95,
    ls: str = "-",
    rad: float = 0.0,
    ms: float = 8.5,
    zorder: int = 6,
) -> None:
    """Draw a clean vector editorial connector arrow."""
    ax.add_patch(FancyArrowPatch(
        p0, p1,
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle="-|>,head_length=0.50,head_width=0.27",
        mutation_scale=ms,
        lw=lw,
        linestyle=ls,
        color=color,
        zorder=zorder,
    ))


def add_scale_bar(
    ax: plt.Axes,
    bar_len: float,
    label: str,
    color: str = PALETTE["ink"],
    fontsize: float = 5.0,
) -> None:
    """Draw a crisp bottom-right physical scale bar handling both normal and inverted y-axes."""
    xmin, xmax = ax.get_xlim()
    ymin, ymax = ax.get_ylim()
    xspan = abs(xmax - xmin)
    yspan = abs(ymax - ymin)
    y_inv = ymin > ymax
    x1 = xmax - 0.04 * xspan
    x0 = x1 - bar_len
    y0 = (ymin - 0.06 * yspan) if y_inv else (ymin + 0.06 * yspan)
    ty = (y0 - 0.03 * yspan) if y_inv else (y0 + 0.03 * yspan)
    ax.plot([x0, x1], [y0, y0], color=color, lw=1.5, solid_capstyle="butt", zorder=10)
    ax.text(
        0.5 * (x0 + x1), ty, label,
        ha="center", va="bottom", fontsize=fontsize, fontweight="bold", color=color, zorder=10,
        bbox=dict(boxstyle="square,pad=0.06", fc="white", ec="none", alpha=0.78),
    )


def draw_bezier_ribbon(
    ax: plt.Axes,
    x0: float, y0_lo: float, y0_hi: float,
    x1: float, y1_lo: float, y1_hi: float,
    color: str,
    alpha: float = 0.45,
    zorder: int = 2,
) -> None:
    """Draw a smooth cubic Bezier ribbon for Sankey and bipartite alluvial diagrams."""
    xm = 0.5 * (x0 + x1)
    verts = [
        (x0, y0_lo), (xm, y0_lo), (xm, y1_lo), (x1, y1_lo),
        (x1, y1_hi), (xm, y1_hi), (xm, y0_hi), (x0, y0_hi), (x0, y0_lo),
    ]
    codes = [
        Path.MOVETO, Path.CURVE4, Path.CURVE4, Path.CURVE4,
        Path.LINETO, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CLOSEPOLY,
    ]
    ax.add_patch(PathPatch(Path(verts, codes), fc=color, ec="none", alpha=alpha, zorder=zorder))


def align_labels_hungarian(pred: np.ndarray, ref: np.ndarray) -> np.ndarray:
    """Optimal Hungarian alignment of predicted cluster IDs to reference IDs for color parity."""
    pred = np.asarray(pred, dtype=np.int64)
    ref = np.asarray(ref, dtype=np.int64)
    ru, ri = np.unique(ref, return_inverse=True)
    pu, pi = np.unique(pred, return_inverse=True)
    cm = np.bincount(pi * len(ru) + ri, minlength=len(pu) * len(ru)).reshape(len(pu), len(ru))
    r_ind, c_ind = linear_sum_assignment(-cm)
    mp = {int(pu[r]): int(ru[c]) for r, c in zip(r_ind, c_ind)}
    next_id = int(ru.max() + 1)
    out = np.zeros_like(pred)
    for pv in pu:
        if int(pv) not in mp:
            mp[int(pv)] = next_id
            next_id += 1
        out[pred == pv] = mp[int(pv)]
    return out


def save_dual(
    fig: plt.Figure,
    stem_path: str | pathlib.Path,
    exts: Sequence[str] = ("pdf", "png"),
    dpi: int = 300,
) -> list[pathlib.Path]:
    """Save figure cleanly in both vector PDF and 300 DPI PNG formats and close."""
    stem = pathlib.Path(stem_path)
    stem.parent.mkdir(parents=True, exist_ok=True)
    saved: list[pathlib.Path] = []
    for ext in exts:
        p = stem.with_suffix(f".{ext.lstrip('.')}")
        fig.savefig(p, dpi=dpi)
        saved.append(p)
    plt.close(fig)
    return saved
