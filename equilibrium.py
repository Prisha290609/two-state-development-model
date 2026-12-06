"""Closed-form equilibrium for the baseline two-state linear model.

Model:
    A[n+1] = (1 - delta_A) * A[n] + alpha * S[n] + a
    S[n+1] = (1 - delta_S) * S[n] + beta  * A[n] + b

The parameters below are illustrative baseline values from the presentation.
This linear model does not enforce A,S in [0,1].
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Parameters:
    delta_A: float = 0.20
    delta_S: float = 0.10
    alpha: float = 0.10
    beta: float = 0.06
    a: float = 0.05
    b: float = 0.05


def equilibrium(p: Parameters = Parameters()):
    """Return (D, A_star, S_star) for D != 0."""
    D = p.delta_A * p.delta_S - p.alpha * p.beta
    if abs(D) < 1e-12:
        raise ValueError(
            "D is zero (or numerically close to zero): "
            "the equilibrium formulas are singular."
        )

    A_star = (p.delta_S * p.a + p.alpha * p.b) / D
    S_star = (p.delta_A * p.b + p.beta * p.a) / D
    return D, A_star, S_star


if __name__ == "__main__":
    params = Parameters()
    D, A_star, S_star = equilibrium(params)

    print("Baseline parameters:", params)
    print(f"D = delta_A*delta_S - alpha*beta = {D:.6f}")
    print(f"A* = {A_star:.6f}")
    print(f"S* = {S_star:.6f}")
    print("Note: these are model equilibrium values, not measured child outcomes.")
    if not (0 <= A_star <= 1 and 0 <= S_star <= 1):
        print("Warning: at least one equilibrium lies outside the intended [0, 1] scale.")
