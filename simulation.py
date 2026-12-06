"""Numerical trajectories and phase portrait for the baseline two-state model.

Requires:
    pip install numpy matplotlib

Run:
    python simulation.py

Creates:
    figures/phase_portrait.png
    figures/state_trajectories.png
"""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

from equilibrium import Parameters, equilibrium


def step(state, p):
    """Advance [A, S] by one discrete time step."""
    A, S = state
    A_next = (1 - p.delta_A) * A + p.alpha * S + p.a
    S_next = (1 - p.delta_S) * S + p.beta * A + p.b
    return np.array([A_next, S_next], dtype=float)


def trajectory(initial_state, p, steps=40):
    """Return an array containing the initial state and each subsequent state."""
    states = [np.array(initial_state, dtype=float)]
    for _ in range(steps):
        states.append(step(states[-1], p))
    return np.vstack(states)


def main():
    p = Parameters()
    _, A_star, S_star = equilibrium(p)
    output = Path("figures")
    output.mkdir(exist_ok=True)

    starts = {
        "low A, low S": (0.10, 0.10),
        "high A, low S": (0.80, 0.10),
        "low A, high S": (0.10, 0.80),
        "high A, high S": (0.80, 0.80),
    }
    paths = {label: trajectory(start, p, 40) for label, start in starts.items()}

    # Phase portrait and nullclines:
    # A-nullcline: delta_A*A = alpha*S + a
    # S-nullcline: delta_S*S = beta*A + b
    A_grid = np.linspace(0, 1, 300)
    S_null_A = (p.delta_A * A_grid - p.a) / p.alpha
    S_null_S = (p.beta * A_grid + p.b) / p.delta_S

    fig, ax = plt.subplots(figsize=(8, 6))
    for label, values in paths.items():
        ax.plot(values[:, 0], values[:, 1], marker=".", markevery=5, label=label)
        ax.scatter(values[0, 0], values[0, 1], marker="s", s=55)

    ax.plot(A_grid, S_null_A, "--", label="A stops changing")
    ax.plot(A_grid, S_null_S, "--", label="S stops changing")
    ax.scatter([A_star], [S_star], marker="*", s=220, label="Equilibrium")
    ax.set(xlim=(0, 1), ylim=(0, 1), xlabel="Academic level A",
           ylabel="Chosen strength S", title="Phase portrait: baseline model")
    ax.grid(alpha=0.25)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(output / "phase_portrait.png", dpi=200)
    plt.close(fig)

    # State trajectories:
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5), sharex=True)
    for label, values in paths.items():
        time = np.arange(len(values))
        axes[0].plot(time, values[:, 0], label=label)
        axes[1].plot(time, values[:, 1], label=label)

    axes[0].axhline(A_star, linestyle=":", color="black", label="Equilibrium")
    axes[1].axhline(S_star, linestyle=":", color="black", label="Equilibrium")
    axes[0].set(title="Academic level A", xlabel="Time step n", ylabel="A")
    axes[1].set(title="Chosen strength S", xlabel="Time step n", ylabel="S")
    for ax in axes:
        ax.grid(alpha=0.25)
    axes[1].legend(fontsize=7, loc="lower right")
    fig.suptitle("Trajectories from four illustrative starting states")
    fig.tight_layout()
    fig.savefig(output / "state_trajectories.png", dpi=200)
    plt.close(fig)

    # Support scenarios shown conceptually on the presentation's support slide.
    # "Barrier" is represented here as lower constant support (a=b=0.02),
    # not as a separately modelled barrier mechanism.
    scenarios = {
        "Baseline": p,
        "More academic support (a=0.08)": Parameters(a=0.08),
        "More strength support (b=0.08)": Parameters(b=0.08),
        "Lower support (a=b=0.02)": Parameters(a=0.02, b=0.02),
    }
    fig, ax = plt.subplots(figsize=(8, 5))
    for label, scenario in scenarios.items():
        values = trajectory((0.20, 0.20), scenario, 40)
        ax.plot(np.arange(len(values)), values[:, 0], label=label)
    ax.axhline(1.0, linestyle=":", color="black", label="Scale limit (1)")
    ax.set(title="Academic trajectories under different support assumptions",
           xlabel="Time step n", ylabel="Academic level A")
    ax.grid(alpha=0.25)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(output / "support_scenarios.png", dpi=200)
    plt.close(fig)

    print(f"Baseline equilibrium: A*={A_star:.6f}, S*={S_star:.6f}")
    print(f"Figures saved in: {output.resolve()}")
    print("Starting states are illustrative, not observations of real children.")
    print("In the support comparison, 'lower support' means a=b=0.02;")
    print("it is not a separately specified barrier term.")


if __name__ == "__main__":
    main()
