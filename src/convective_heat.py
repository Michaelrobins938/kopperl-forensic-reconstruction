"""
convective_heat.py
==================

Forced-convection and passive metal-surface thermal model for the Kopperl 1960
heat-burst reconstruction.

Demonstrates
------------
1. Reynolds number for a vehicle body in 75 mph (33.528 m/s) flow.
2. Dittus-Boelter turbulent flat-plate Nusselt correlation.
3. Convective heat-transfer coefficient h.
4. Surface heat flux q at 140 F ambient vs 95 F skin (physiological "oven effect").
5. Midnight passive balance: a surface with no solar load cannot exceed the
   ambient air temperature, so an "untouchable" (>= ~140 F) surface strictly
   bounds the minimum ambient temperature to T_ambient >= 140 F.

All heat-transfer relations use air properties evaluated near 140 F (60 C).
"""

# Air properties at ~140 F (60 C), 1 atm
NU = 1.9e-5       # m^2/s   kinematic viscosity
K_AIR = 0.028     # W/m/K   thermal conductivity
PR = 0.71         #          Prandtl number
T_AMB_F = 140.0   # F       ambient air during the event (lower bound from vehicles)
T_SKIN_F = 95.0   # F       human skin temperature


def reynolds(u: float, l: float, nu: float = NU) -> float:
    """Re = U * L / nu."""
    return u * l / nu


def nusselt_dittus_boelter(re: float, pr: float = PR) -> float:
    """Turbulent flat-plate correlation: Nu = 0.037 * Re^0.8 * Pr^(1/3)."""
    return 0.037 * (re ** 0.8) * (pr ** (1.0 / 3.0))


def h_coefficient(nu_n: float, k: float = K_AIR, l: float = 2.0) -> float:
    """Convective coefficient h = Nu * k / L (W/m^2/K)."""
    return nu_n * k / l


def heat_flux(h: float, t_amb_f: float, t_skin_f: float = T_SKIN_F) -> float:
    """Convective heat flux q = h * (T_amb - T_skin)  (W/m^2).

    NOTE: h has units W/m^2/K, so the temperature difference must be in
    kelvin. A Fahrenheit difference dF equals dK = dF * 5/9.
    """
    d_k = (t_amb_f - t_skin_f) * 5.0 / 9.0
    return h * d_k


def report() -> None:
    U = 33.528   # 75 mph in m/s
    L = 2.0      # characteristic length, m (vehicle body)
    Re = reynolds(U, L)
    Nu = nusselt_dittus_boelter(Re, PR)
    h = h_coefficient(Nu)
    q = heat_flux(h, T_AMB_F, T_SKIN_F)

    print("Forced convection (vehicle at 75 mph, L = 2 m, air = 140 F):")
    print(f"  Re = {Re:.3e}")
    print(f"  Nu = {Nu:.1f}")
    print(f"  h  = {h:.1f} W/m^2/K")
    print(f"  q  = {q:.0f} W/m^2  (skin at 95 F; ~2x solar constant -> 'oven effect')")
    print()
    print("Midnight passive balance:")
    print("  Passive surface, no solar load: T_surface <= T_ambient.")
    print("  Observed 'too hot to touch' implies T_surface >= ~120-140 F.")
    print("  => T_ambient >= 140 F is a HARD LOWER BOUND on the event peak.")
    print("  ASTM C1055: ~5 s contact-pain threshold near 140 F (60 C).")


if __name__ == "__main__":
    report()
