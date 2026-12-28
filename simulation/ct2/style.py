"""Shared figure style: deep-space background, cyan/amber data, readable type."""
import matplotlib as mpl

PALETTE = {
    "bg": "#070b14",
    "panel": "#0d1424",
    "grid": "#1c2a44",
    "text": "#e8eefc",
    "muted": "#8aa0c2",
    "cyan": "#3ee0ff",
    "amber": "#ffb347",
    "magenta": "#ff4fd8",
    "lime": "#7dffb3",
    "red": "#ff5d73",
    "violet": "#9b8cff",
}


def apply():
    mpl.rcParams.update({
        "figure.facecolor": PALETTE["bg"],
        "axes.facecolor": PALETTE["panel"],
        "savefig.facecolor": PALETTE["bg"],
        "axes.edgecolor": PALETTE["grid"],
        "axes.labelcolor": PALETTE["text"],
        "axes.titlecolor": PALETTE["text"],
        "xtick.color": PALETTE["muted"],
        "ytick.color": PALETTE["muted"],
        "text.color": PALETTE["text"],
        "grid.color": PALETTE["grid"],
        "legend.facecolor": PALETTE["panel"],
        "legend.edgecolor": PALETTE["grid"],
        "legend.labelcolor": PALETTE["text"],
        "font.size": 10,
        "axes.titlesize": 11,
        "axes.labelsize": 10,
        "figure.dpi": 120,
        "savefig.dpi": 140,
        "axes.grid": False,
    })
