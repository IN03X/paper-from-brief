"""Reusable publication-grade Matplotlib styling (Rougier / Nature craft + unified Times).

Import and call `apply_pub_style()` before creating any empirical plot.
Always set `figsize=(exact_latex_width_in, height_in)` so LaTeX includes the PDF at `scale=1.0`
without rescaling fonts or line weights.
"""

from __future__ import annotations

import matplotlib as mpl
import matplotlib.pyplot as plt

# Restrained, colorblind-safe publication palette (muted jewel tones + desaturated structural grays)
PALETTE = {
    "ink": "#111827",       # primary text & strong emphasis
    "chrome": "#4A5568",    # axes, ticks, secondary annotations (never harsh #000000)
    "grid": "#CBD5E1",      # subtle background hairlines
    "slate": "#1F3A52",     # primary series 1
    "teal": "#157A6E",      # primary series 2 / gain
    "ochre": "#C26128",     # contrast / highlight / degradation
    "steel": "#4A78A8",     # secondary series
    "plum": "#6B5B95",      # auxiliary series
    "muted": "#94A3B8",     # baseline / reference
    "tint_blue": "#EEF4FA",
    "tint_teal": "#EAF5F2",
    "tint_warm": "#FDF2EC",
}

# Exact LaTeX widths (inches) for zero post-scaling
WIDTHS_IN = {
    "a4_single_col": 6.53,     # A4 (210mm) - 2*22mm margins = 166mm
    "ieee_1col": 3.45,         # ICASSP / IEEEtran single column (~88mm)
    "ieee_2col": 7.00,         # ICASSP / IEEEtran full width (~178mm)
}


def apply_pub_style(base_pt: float = 8.5) -> None:
    """Configure Matplotlib globally for unified Times typography and Rougier/Nature micro-aesthetics."""
    mpl.rcParams.update({
        # Unified Times typography (matches LaTeX Times New Roman + newtxmath)
        "font.family": "serif",
        "font.serif": ["Times New Roman", "Times", "Nimbus Roman", "DejaVu Serif"],
        "mathtext.fontset": "stix",
        "font.size": base_pt,
        "axes.titlesize": base_pt + 0.5,
        "axes.titleweight": "bold",
        "axes.titlepad": 6.0,
        "axes.labelsize": base_pt,
        "axes.labelcolor": PALETTE["ink"],
        "xtick.labelsize": base_pt - 0.5,
        "ytick.labelsize": base_pt - 0.5,
        "legend.fontsize": base_pt - 0.5,
        "text.color": PALETTE["ink"],

        # Desaturated structural chrome (0.5 pt L-shaped axes, outward ticks)
        "axes.edgecolor": PALETTE["chrome"],
        "axes.linewidth": 0.55,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "xtick.color": PALETTE["chrome"],
        "ytick.color": PALETTE["chrome"],
        "xtick.direction": "out",
        "ytick.direction": "out",
        "xtick.major.size": 3.0,
        "ytick.major.size": 3.0,
        "xtick.major.width": 0.5,
        "ytick.major.width": 0.5,
        "xtick.major.pad": 3.5,
        "ytick.major.pad": 3.5,

        # Subtle hairlines only when grid is enabled
        "grid.color": PALETTE["grid"],
        "grid.linewidth": 0.4,
        "grid.alpha": 0.75,
        "axes.axisbelow": True,

        # Crisp foreground data curves & markers
        "lines.linewidth": 1.3,
        "lines.markersize": 4.8,
        "patch.linewidth": 0.5,

        # Clean borderless legends
        "legend.frameon": False,
        "legend.handlelength": 1.6,
        "legend.handletextpad": 0.45,
        "legend.columnspacing": 1.0,

        # TrueType vector PDF export
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "savefig.transparent": False,
        "savefig.facecolor": "white",
        "figure.facecolor": "white",
    })


def style_axes(ax: plt.Axes, grid_axis: str = "y") -> None:
    """Apply clean L-shaped axes and subtle hairlines to an axes object."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(PALETTE["chrome"])
    ax.spines["bottom"].set_color(PALETTE["chrome"])
    ax.spines["left"].set_linewidth(0.55)
    ax.spines["bottom"].set_linewidth(0.55)
    ax.tick_params(colors=PALETTE["ink"], which="both", direction="out", length=3.0, width=0.5)
    if grid_axis in ("x", "y", "both"):
        ax.grid(True, axis=grid_axis, color=PALETTE["grid"], linewidth=0.4, alpha=0.75)
    else:
        ax.grid(False)
