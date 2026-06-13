"""Regenerate all figures and result files from the notebooks.

Run from the repository root:
    python run_all.py

This script executes the code cells directly.  It is intentionally simple: the
notebooks remain the readable source, and the figures/results are rebuilt without
starting a separate Jupyter kernel for each notebook.
"""

from __future__ import annotations

import os
from pathlib import Path

import nbformat

os.environ.setdefault('MPLBACKEND', 'Agg')

ROOT = Path(__file__).resolve().parent
NOTEBOOK_DIR = ROOT / 'notebooks'


def run_notebook_code(path: Path):
    print(f'Running {path.name}')
    nb = nbformat.read(path, as_version=4)
    namespace = {'__name__': '__main__'}
    old_cwd = Path.cwd()
    try:
        os.chdir(NOTEBOOK_DIR)
        for idx, cell in enumerate(nb.cells):
            if cell.cell_type != 'code' or not cell.source.strip():
                continue
            source = cell.source.replace('plt.show()', 'pass  # skipped by run_all.py')
            exec(compile(source, f'{path.name}:cell{idx}', 'exec'), namespace)
    finally:
        os.chdir(old_cwd)


def main():
    for notebook in sorted(NOTEBOOK_DIR.glob('*.ipynb')):
        run_notebook_code(notebook)
    print('Done. Updated figures/ and results/.')


if __name__ == '__main__':
    main()
