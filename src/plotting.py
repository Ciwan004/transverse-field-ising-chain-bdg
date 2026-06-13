"""Plotting utilities shared by the notebooks."""

from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt


def set_plot_style():
    """Use a clean style that works in papers and GitHub notebooks."""
    plt.rcParams.update({
        'font.family': 'DejaVu Serif',
        'mathtext.fontset': 'dejavuserif',
        'font.size': 10,
        'axes.labelsize': 10,
        'axes.titlesize': 10,
        'legend.fontsize': 8,
        'xtick.labelsize': 9,
        'ytick.labelsize': 9,
        'axes.linewidth': 0.8,
        'figure.dpi': 120,
        'savefig.dpi': 300,
        'savefig.facecolor': 'white',
    })


def format_axes(ax, grid: bool = True):
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.tick_params(direction='out', length=3, width=0.8)
    if grid:
        ax.grid(True, alpha=0.30)


def panel_label(ax, label: str):
    ax.text(-0.10, 1.04, label, transform=ax.transAxes,
            fontsize=11, fontweight='bold', va='bottom', ha='left')


def save_figure(fig, figures_dir: Path, name: str):
    """Save PNG and PDF copies in the common figures directory."""
    figures_dir.mkdir(parents=True, exist_ok=True)
    png_path = figures_dir / f'{name}.png'
    pdf_path = figures_dir / f'{name}.pdf'
    fig.savefig(png_path, bbox_inches='tight')
    fig.savefig(pdf_path, bbox_inches='tight')
    print(f'saved figures/{name}.png and figures/{name}.pdf')
