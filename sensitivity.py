"""Local equilibrium elasticities and finite +10% parameter experiments.

Elasticity is estimated by a central difference on log(parameter):
    E = d(log equilibrium) / d(log parameter)

A local elasticity is not exactly the same as the outcome of a finite +10%
parameter change.
"""

from dataclasses import replace
from equilibrium import Parameters, equilibrium


def elasticities(p: Parameters = Parameters(), h: float = 1e-5):
    """Return local elasticities of A* and S* for each positive parameter."""
    names = ("delta_A", "delta_S", "alpha", "beta", "a", "b")
    results = {}

    for name in names:
        value = getattr(p, name)
        if value <= 0:
            raise ValueError(f"{name} must be positive for log-elasticity.")

        p_plus = replace(p, **{name: value * (1 + h)})
        p_minus = replace(p, **{name: value * (1 - h)})

        _, A_plus, S_plus = equilibrium(p_plus)
        _, A_minus, S_minus = equilibrium(p_minus)

        e_A = (A_plus - A_minus) / (2 * h * value) * value / (
            equilibrium(p)[1]
        )
        e_S = (S_plus - S_minus) / (2 * h * value) * value / (
            equilibrium(p)[2]
        )
        results[name] = (e_A, e_S)

    return results


def finite_change(p: Parameters, name: str, proportion: float = 0.10):
    """Return percentage changes in A* and S* after a finite parameter change."""
    _, A0, S0 = equilibrium(p)
    changed_value = getattr(p, name) * (1 + proportion)
    p_new = replace(p, **{name: changed_value})
    _, A1, S1 = equilibrium(p_new)
    return 100 * (A1 / A0 - 1), 100 * (S1 / S0 - 1)


if __name__ == "__main__":
    p = Parameters()
    base = equilibrium(p)

    print(f"Baseline equilibrium: A*={base[1]:.6f}, S*={base[2]:.6f}")
    print("\nLocal elasticities:")
    print(f"{'Parameter':<12}{'A* elasticity':>18}{'S* elasticity':>18}")
    for name, (e_A, e_S) in elasticities(p).items():
        print(f"{name:<12}{e_A:>18.3f}{e_S:>18.3f}")

    print("\nFinite +10% parameter changes:")
    print(f"{'Parameter':<12}{'Change in A*':>18}{'Change in S*':>18}")
    for name in ("delta_A", "delta_S", "alpha", "beta", "a", "b"):
        change_A, change_S = finite_change(p, name, 0.10)
        print(f"{name:<12}{change_A:>17.2f}%{change_S:>17.2f}%")
