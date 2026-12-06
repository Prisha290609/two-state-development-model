# Two-State Development Model — Selected Computational Code

By Prisha Dhawan (GD Goenka Public School, Agra) · Mentor: Prof. Padmanabhan Seshaiyer, George Mason University

This repository contains selected Python implementations for a preliminary
two-state mathematical model of academic learning and a personally chosen
strength.

## Model

$$
A_{n+1}=(1-\delta_A)A_n+\alpha S_n+a
$$

$$
S_{n+1}=(1-\delta_S)S_n+\beta A_n+b
$$

Baseline parameters:

| Parameter | Value | Meaning |
|---|---:|---|
| $\delta_A$ | 0.20 | Academic fading per step |
| $\delta_S$ | 0.10 | Strength fading per step |
| $\alpha$ | 0.10 | Strength-to-academics coupling |
| $\beta$ | 0.06 | Academics-to-strength coupling |
| $a$ | 0.05 | Constant academic support |
| $b$ | 0.05 | Constant support for the chosen strength |

## Files

- `equilibrium.py` — calculates the closed-form equilibrium.
- `stability.py` — calculates the Jacobian eigenvalues, spectral radius and
  baseline convergence diagnostics.
- `sensitivity.py` — estimates local equilibrium elasticities and compares
  them with finite +10% parameter changes.
- `simulation.py` — simulates four illustrative initial conditions, creates
  a phase portrait and state-trajectory plots, and compares support scenarios.

## Run

Python 3.10+ is recommended.

Install the plotting/numerical dependencies:

```bash
python -m pip install -r requirements.txt
```

Run individual analyses:

```bash
python equilibrium.py
python stability.py
python sensitivity.py
python simulation.py
```

The simulation script writes figures to a `figures/` directory. Its support
comparison treats the presentation's lower-support case as $a=b=0.02$;
this is a reduced-support scenario, not a separately defined barrier term.

## Scope and limitations

This is a preliminary computational companion to an evolving research
project. It is **not** the complete research paper and does not claim
empirical validation.

The equations are linear and do not mathematically enforce the intended
normalised range $0 \leq A,S \leq 1$. Some parameter choices can produce
equilibrium values outside that range. The baseline values are illustrative
model inputs, not estimates from a longitudinal dataset.

The stability calculations concern the stated linear system and its
assumptions. Numerical simulations illustrate model behaviour; they are
not evidence that the model describes every child.

## Reproducibility

The scripts are deliberately small and readable so that the calculations
can be inspected, rerun and discussed. Please refer to the accompanying
presentation for the research motivation and conceptual framing.
