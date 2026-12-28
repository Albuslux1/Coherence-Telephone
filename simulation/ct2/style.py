"""Shared figure style: void background, cyan/violet data, readable type."""
import matplotlib as mpl

PALETTE = {
    "bg": "#04060d",
    "panel": "#0a1020",
    "grid": "#1a2744",
    "text": "#eaf3ff",
    "muted": "#93a8c9",
    "cyan": "#3ee8ff",
    "amber": "#ffba5c",
    "magenta": "#d46bff",
    "lime": "#7dffb3",
    "red": "#ff5d73",
    "violet": "#b48cff",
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
        "font.size": 11,
        "axes.titlesize": 12,
        "axes.labelsize": 11,
        "figure.dpi": 120,
        "savefig.dpi": 140,
        "axes.grid": False,
        "axes.linewidth": 0.8,
        "xtick.major.width": 0.7,
        "ytick.major.width": 0.7,
    })
