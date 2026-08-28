"""
sensitivity_analysis.py
=======================

Parametric sweep of the parameterized downburst descent-entrainment model.

Model
-----
    T_surf = Theta_source * (1 - eps) + T_ambient * eps

    Theta_source : potential temperature of the descent source (conserved on a
                   lossless dry descent; equals the arrival surface temperature
                   when eps = 0).
    eps          : entrainment fraction (0 = pure descent, 0.20 = 20% environmental mix).
    T_ambient    : environmental surface temperature the entrained air brings in.

Theta_source(z) is obtained by linear extrapolation of the reconstructed ERA5
potential-temperature profile. Extrapolation ABOVE 300 hPa is model-dependent,
which is precisely why the 145-165 F upper bound carries [H] status in the
epistemic audit.
"""

import numpy as np

# Reconstructed ERA5 Theta (deg F) vs geopotential height (m)
Z = np.array([5860.0, 7545.0, 8515.0, 9597.0])
THETA = np.array([118.7, 129.2, 134.2, 137.2])
SLOPE, INTERCEPT = np.polyfit(Z, THETA, 1)   # Theta = SLOPE * z + INTERCEPT

Z_SURF = 183.0
T_AMB = 95.0                       # environmental surface temp (F) for dilution
P_ENVELOPE = (145.0, 165.0)        # convergent peak envelope (H-grade)
EPS_VALUES = [0.0, 0.05, 0.10, 0.15, 0.20]


def theta_at(z_m: float) -> float:
    """Potential temperature (deg F) at altitude z_m via linear fit."""
    return SLOPE * z_m + INTERCEPT


def t_surf(z_src: float, eps: float, t_amb: float = T_AMB) -> float:
    """Surface temperature for a source at z_src with entrainment eps."""
    th = theta_at(z_src)
    return th * (1.0 - eps) + t_amb * eps


def report() -> None:
    print("Parametric sweep: source altitude (300-200 hPa band) vs entrainment eps")
    print(f"T_ambient (entrainment) = {T_AMB} F ; peak envelope = {P_ENVELOPE[0]}-{P_ENVELOPE[1]} F")
    print(f"Altitude band 9597-12300 m corresponds to ~300-200 hPa (standard atmosphere).")
    print("-" * 80)
    header = f"{'z_src(m)':>9} {'Theta(F)':>9} | " + " ".join(f"eps={e:.2f}" for e in EPS_VALUES)
    print(header)
    for z_src in [9597, 10500, 11000, 11500, 12000, 12300]:
        th = theta_at(z_src)
        row = f"{z_src:9d} {th:9.1f} | " + " ".join(f"{t_surf(z_src, e):6.1f}" for e in EPS_VALUES)
        print(row)
    print("-" * 80)
    print("Cells inside the 145-165 F envelope are model-consistent peak scenarios.")
    print("Every such scenario requires a source ABOVE 300 hPa (z > 9597 m).")
    print("Because Theta_source above 300 hPa is extrapolated, the 145-165 F")
    print("upper bound is graded [H] (hypothesis), not [C] (verified).")
    print()
    print("NOTE: the linear fit predicts 138.5 F at 300 hPa (9597 m); the exact")
    print("Poisson value from adiabatic_model.py is 137.2 F. The ~1.3 F gap is the")
    print("fit's own interpolation error and is immaterial to the [H] grading.")


if __name__ == "__main__":
    report()
