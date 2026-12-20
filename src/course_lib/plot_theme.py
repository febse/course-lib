"""Plot style shared by the figures of the courses (colours, shapes, lines).

The colours are those of the animations (Okabe-Ito based, readable on white). Importing the
module sets matplotlib's defaults; use the names below instead of literal colours:

    from course_lib.plot_theme import *
    plt.axvline(mu, **MEAN)          # expected value or sample mean
    plt.axvline(limit, **REF)        # threshold, bound or true value
    plt.bar(x, y, **BAR)

Vermillion marks emphasis (mean, model curve, highlighted area) and is therefore not part of
the colour cycle of the data series.
"""
import matplotlib as mpl
import matplotlib.pyplot as plt
from cycler import cycler
from matplotlib.colors import LinearSegmentedColormap

# neutrals
INK = "#1A1A1A"        # text, axes, outlines
MUTED = "#555555"      # axis labels, tick labels
FAINT = "#8A8A8A"      # de-emphasised items
GRID = "#D0D0D0"

# data series, in this order
C_BLUE = "#0072B2"
C_ORANGE = "#E69F00"
C_GREEN = "#009E73"
C_SKY = "#56B4E9"
C_PURPLE = "#CC79A7"
CATEGORICAL = [C_BLUE, C_ORANGE, C_GREEN, C_SKY, C_PURPLE]
# emphasis only
C_VERMILLION = "#D55E00"

# magnitude
SEQ = LinearSegmentedColormap.from_list("stat_seq", ["#EEF4FA", C_BLUE])

# shapes and lines
MARKERS = ["o", "s", "^", "D"]
FILL_ALPHA = 0.3
BAR = dict(alpha=0.8, edgecolor="white", linewidth=1.5)
SCATTER = dict(alpha=0.7, linewidths=0)
MEAN = dict(color=C_VERMILLION, linestyle="--", linewidth=1.5)
REF = dict(color=INK, linestyle="--", linewidth=1.5)

if "stat_seq" not in mpl.colormaps:
    mpl.colormaps.register(SEQ)

plt.rcParams.update({
    "axes.prop_cycle": cycler(color=CATEGORICAL),
    "image.cmap": "stat_seq",
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "text.color": INK,
    "axes.edgecolor": INK,
    "axes.labelcolor": MUTED,
    "axes.titlecolor": INK,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "axes.grid.axis": "y",
    "axes.axisbelow": True,
    "grid.color": GRID,
    "grid.linewidth": 0.8,
    "lines.linewidth": 2,
    "lines.markersize": 7,
    "legend.frameon": False,
})

__all__ = [
    "INK", "MUTED", "FAINT", "GRID", "C_BLUE", "C_ORANGE", "C_GREEN", "C_SKY", "C_PURPLE",
    "CATEGORICAL", "C_VERMILLION", "SEQ", "MARKERS", "FILL_ALPHA", "BAR", "SCATTER", "MEAN", "REF",
]
