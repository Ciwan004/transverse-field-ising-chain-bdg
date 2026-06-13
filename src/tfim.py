"""Numerical helpers for the transverse-field Ising chain.

The functions here are intentionally small.  Each notebook imports only the
pieces it needs, so the calculations remain easy to check line by line.
"""

from __future__ import annotations

import numpy as np


def bdg_vector(k, J: float = 1.0, h: float = 1.0):
    """Return the two non-zero components of the homogeneous BdG vector.

    I use the convention
        R_k = (0, 2 J sin(k), 2(h - J cos(k))).
    """
    k = np.asarray(k, dtype=float)
    y_k = 2.0 * J * np.sin(k)
    z_k = 2.0 * (h - J * np.cos(k))
    return y_k, z_k


def quasiparticle_energy(k, J: float = 1.0, h: float = 1.0):
    """Positive quasiparticle branch epsilon_k."""
    y_k, z_k = bdg_vector(k, J=J, h=h)
    return np.sqrt(y_k**2 + z_k**2)


def antiperiodic_momenta(L: int):
    """Antiperiodic momenta used for a finite even chain."""
    n = np.arange(L)
    return -np.pi + (2.0 * np.pi / L) * (n + 0.5)


def finite_size_gap(g_values, L: int = 64, J: float = 1.0):
    """Estimate the gap by minimizing epsilon_k on a finite momentum grid."""
    k = antiperiodic_momenta(L)
    gaps = []
    for g in np.asarray(g_values, dtype=float):
        gaps.append(np.min(quasiparticle_energy(k, J=J, h=g * J)) / J)
    return np.asarray(gaps)


def open_chain_bdg_matrix(L: int, J: float = 1.0, h: float = 1.0,
                          bonds=None, fields=None):
    """Real-space BdG matrix for an open chain.

    `bonds` may contain L-1 values J_i and `fields` may contain L values h_i.
    If they are omitted, the chain is homogeneous.
    """
    if bonds is None:
        bonds = np.full(L - 1, J, dtype=float)
    else:
        bonds = np.asarray(bonds, dtype=float)

    if fields is None:
        fields = np.full(L, h, dtype=float)
    else:
        fields = np.asarray(fields, dtype=float)

    if len(bonds) != L - 1:
        raise ValueError('bonds must have length L-1')
    if len(fields) != L:
        raise ValueError('fields must have length L')

    A = np.zeros((L, L), dtype=float)
    B = np.zeros((L, L), dtype=float)

    np.fill_diagonal(A, 2.0 * fields)
    for i, J_i in enumerate(bonds):
        A[i, i + 1] = A[i + 1, i] = -J_i
        B[i, i + 1] = -J_i
        B[i + 1, i] = J_i

    upper = np.concatenate([A, B], axis=1)
    lower = np.concatenate([-B.T, -A.T], axis=1)
    return np.concatenate([upper, lower], axis=0)


def positive_bdg_energies(matrix, tol: float = 1e-10):
    """Positive eigenvalues of a BdG matrix."""
    eigvals = np.linalg.eigvalsh(matrix)
    return eigvals[eigvals > tol]


def bdg_gap(matrix):
    """Smallest positive BdG eigenvalue."""
    positive = positive_bdg_energies(matrix)
    if len(positive) == 0:
        return 0.0
    return float(positive[0])


def generate_bond_disorder(L: int, J0: float = 1.0, h0: float = 1.0,
                           WJ: float = 0.4, Wh: float = 0.0, seed=None):
    """Uniform random bond and field disorder.

    J_i = J0(1 + u_i),  u_i in [-WJ, WJ]
    h_i = h0(1 + v_i),  v_i in [-Wh, Wh]
    """
    rng = np.random.default_rng(seed)
    bonds = J0 * (1.0 + rng.uniform(-WJ, WJ, size=L - 1))
    fields = h0 * (1.0 + rng.uniform(-Wh, Wh, size=L))
    return bonds, fields


def disorder_average_gap(L: int, disorder_strengths, samples: int = 30,
                         J0: float = 1.0, h0: float = 1.0, seed: int = 1234):
    """Average the open-chain gap over disorder realizations."""
    rng = np.random.default_rng(seed)
    means, stds = [], []
    for WJ in np.asarray(disorder_strengths, dtype=float):
        gaps = []
        for _ in range(samples):
            bonds, fields = generate_bond_disorder(
                L=L, J0=J0, h0=h0, WJ=WJ, Wh=0.0,
                seed=int(rng.integers(0, 2**31 - 1)),
            )
            H = open_chain_bdg_matrix(L=L, bonds=bonds, fields=fields)
            gaps.append(bdg_gap(H))
        means.append(np.mean(gaps))
        stds.append(np.std(gaps, ddof=1))
    return np.asarray(means), np.asarray(stds)


def analytical_gap(g):
    """Thermodynamic-limit gap in units of J for the homogeneous model."""
    return 2.0 * np.abs(np.asarray(g, dtype=float) - 1.0)


def order_parameter_mx(g):
    """Zero-temperature ferromagnetic order parameter."""
    g = np.asarray(g, dtype=float)
    mx = np.zeros_like(g)
    mask = g < 1.0
    mx[mask] = (1.0 - g[mask]**2)**(1.0 / 8.0)
    return mx


def transverse_magnetization_mz(g, n_k: int = 3000):
    """Numerical integral for the transverse magnetization curve."""
    g = np.atleast_1d(np.asarray(g, dtype=float))
    k = np.linspace(0.0, np.pi, n_k)
    values = []
    for g_i in g:
        numerator = g_i - np.cos(k)
        denominator = np.sqrt((g_i - np.cos(k))**2 + np.sin(k)**2)
        values.append(np.trapz(numerator / denominator, k) / np.pi)
    values = np.asarray(values)
    return values[0] if values.size == 1 else values


def correlation_length_trend(g, cutoff: float = 1e-3):
    """Simple critical trend xi ~ |g-1|^{-1}, capped for plotting."""
    return 1.0 / np.maximum(np.abs(np.asarray(g, dtype=float) - 1.0), cutoff)


def positive_momenta(L: int):
    """Positive antiperiodic momenta for an even chain."""
    n = np.arange(1, L // 2 + 1)
    return np.pi * (2 * n - 1) / L


def landau_zener_probability(k, tau_Q, J: float = 1.0):
    """Landau-Zener estimate for mode excitation in a slow TFIM sweep."""
    k = np.asarray(k, dtype=float)
    return np.exp(-2.0 * np.pi * J * tau_Q * np.sin(k)**2)


def defect_density(tau_Q, L: int = 4096, J: float = 1.0):
    """Average excitation probability over positive momentum modes."""
    k = positive_momenta(L)
    return float(np.mean(landau_zener_probability(k, tau_Q=tau_Q, J=J)))


def fit_power_law(x, y):
    """Fit y = A x^s on a log-log scale."""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    slope, log_A = np.polyfit(np.log(x), np.log(y), 1)
    return float(slope), float(np.exp(log_A))
