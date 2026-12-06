"""Eigenvalue and local/global stability calculations for the linear model."""

import numpy as np
from equilibrium import Parameters, equilibrium


def stability_analysis(p: Parameters = Parameters()):
    """Return Jacobian, eigenvalues, loop threshold and convergence diagnostics."""
    J = np.array([
        [1.0 - p.delta_A, p.alpha],
        [p.beta, 1.0 - p.delta_S],
    ], dtype=float)

    eigenvalues = np.linalg.eigvals(J)
    spectral_radius = float(np.max(np.abs(eigenvalues)))
    D = p.delta_A * p.delta_S - p.alpha * p.beta

    denominator = p.delta_A * p.delta_S
    R0 = np.sqrt(p.alpha * p.beta / denominator) if denominator > 0 else np.nan

    # Half-life and 90%-decay time of the dominant modal factor.
    if 0 < spectral_radius < 1:
        half_life = np.log(0.5) / np.log(spectral_radius)
        t90 = np.log(0.1) / np.log(spectral_radius)
    else:
        half_life = np.inf
        t90 = np.inf

    return J, eigenvalues, spectral_radius, D, R0, half_life, t90


if __name__ == "__main__":
    p = Parameters()
    J, eig, rho, D, R0, half_life, t90 = stability_analysis(p)

    print("Jacobian:")
    print(J)
    print("Eigenvalues:", np.sort(eig)[::-1])
    print(f"Spectral radius = {rho:.6f}")
    print(f"D = {D:.6f}")
    print(f"R0 = {R0:.6f}")
    print(f"Stable (spectral radius < 1): {rho < 1}")
    print(f"Dominant-mode half-life = {half_life:.2f} time steps")
    print(f"Dominant-mode 90% decay time = {t90:.2f} time steps")
    print(
        "Interpretation: these times describe asymptotic decay of the dominant "
        "linear mode, not a guaranteed identical path for every coordinate."
    )
