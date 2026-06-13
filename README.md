# Transverse-Field Ising Chain: Lecture Notes, BdG Spectrum, and Kibble--Zurek Scaling

Hello, I am **Civan Yıldırım**, an undergraduate **Physics Engineering** student at **Hacettepe University**.  This repository contains the lecture-note and numerical parts of my graduation project on the one-dimensional transverse-field Ising model (TFIM).

The main goal of this repository is to present the subject in a compact and readable way: starting from the classical one-dimensional Ising model, then moving to the quantum Ising chain, the Jordan--Wigner transformation, the Bogoliubov--de Gennes (BdG) formalism, and finally a simple numerical discussion of observables and Kibble--Zurek scaling.

## Repository map

```text
.
├── lecture_notes/
│   ├── main.tex
│   ├── lecturenotes_eng.tex
│   └── Figures/
├── notebooks/
│   ├── 01_homogeneous_bdg.ipynb
│   ├── 02_disordered_open_chain.ipynb
│   ├── 03_static_observables.ipynb
│   └── 04_kibble_zurek_scaling.ipynb
├── src/
│   ├── tfim.py
│   └── plotting.py
├── figures/
├── results/
├── docs/
├── requirements.txt
└── run_all.py
```

## What each notebook does

| Notebook | Purpose |
|---|---|
| `01_homogeneous_bdg.ipynb` | Builds the homogeneous BdG vector, plots the quasiparticle spectrum, and shows the finite-size gap closing. |
| `02_disordered_open_chain.ipynb` | Constructs an open-chain BdG matrix with random bonds and estimates the disorder-averaged gap. |
| `03_static_observables.ipynb` | Plots the gap, order parameter, transverse magnetization, and correlation-length trend. |
| `04_kibble_zurek_scaling.ipynb` | Uses a Landau--Zener mode estimate to reproduce the expected Kibble--Zurek scaling. |

## Installation

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run everything

From the repository root:

```bash
python run_all.py
```

This executes the notebooks in order and regenerates the PNG/PDF figures in the common `figures/` folder.

## Lecture notes

The `lecture_notes/` folder contains my English lecture notes in LaTeX format.  The notes collect the theoretical background and the main figures used in the report.  The figure files used by the LaTeX document are stored in `lecture_notes/Figures/`.

To compile the lecture notes locally:

```bash
cd lecture_notes
pdflatex main.tex
pdflatex main.tex
```

## Kibble--Zurek result

The last notebook estimates the defect density by averaging independent Landau--Zener mode probabilities over positive momenta.  The log-log fit gives an exponent close to `-0.5`, consistent with the one-dimensional TFIM scaling

$$
n \sim 	au_Q^{-1/2}.
$$

The generated numerical data are written to `results/kibble_zurek_scaling.csv`, and a short text summary is written to `results/kibble_zurek_summary.md`.

## Feedback note

These notes and codes were prepared as part of my undergraduate learning process.  Although I tried to keep the material as clear and consistent as possible, there may still be mistakes, missing details, or unclear points.  If you notice any issue, please feel free to let me know or open an issue in the repository.

In the future, I would like to extend this study toward **quantum optics**, **quantum circuits**, and related quantum-technology applications.
