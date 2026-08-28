"""
adiabatic_model.py
==================

Core thermodynamic solvers for the Kopperl 1960 heat-burst forensic
reconstruction.

Implements
----------
- potential_temperature(t_f, p_hpa)        : Poisson relation (exact for a dry adiabat)
- dry_descent_surface_temp(t_f, p_hpa)     : surface T after lossless dry descent (= Theta)
- linear_lapse_descent(t_f, z_m, z_surf)   : approximate T + Gd*dz (shown ONLY for comparison)
- reconstructed ERA5 21:00 UTC 15 Jun 1960 profile

------------------------------------------------------------------------------
CORRECTION — the 300 hPa "cap"
------------------------------------------------------------------------------
The master specification asserted a 130.2 F surface cap from 300 hPa dry
descent, and used that number as the linchpin of the "source must be above
300 hPa" argument. That figure was produced by the *approximate* linear-lapse
method and is ~8 F below the exact Poisson result.

Dry adiabatic descent CONSERVES potential temperature. The spec itself defines
    Theta = T * (1000 / p)^(Rd/cp).
At the surface (p = 1000 hPa) Theta = T, so a parcel released from any level
arrives at the surface with T = Theta of that level. For 300 hPa,
Theta = 137.2 F, therefore the lossless dry-descent surface temperature is
137.2 F, not 130.2 F.

The qualitative conclusion SURVIVES: because 137.2 F < 145 F, reaching a
145-165 F peak still requires a descent source ABOVE 300 hPa. Only the
specific numerical cap is corrected.
------------------------------------------------------------------------------
"""

Rd = 287.0        # J kg^-1 K^-1   specific gas constant for dry air
cp = 1004.0       # J kg^-1 K^-1   specific heat at constant pressure
P0 = 1000.0       # hPa            reference pressure for potential temperature
G0 = 9.80665      # m s^-2         standard gravity
KAPPA = Rd / cp   # ~0.2859        Poisson constant
Z_SURF = 183.0    # m              Kopperl, TX approx geopotential height (~600 ft)


def f_to_k(t_f: float) -> float:
    """Fahrenheit -> Kelvin."""
    return (t_f - 32.0) * 5.0 / 9.0 + 273.15


def k_to_f(t_k: float) -> float:
    """Kelvin -> Fahrenheit."""
    return (t_k - 273.15) * 9.0 / 5.0 + 32.0


def potential_temperature(t_f: float, p_hpa: float) -> float:
    """Potential temperature (deg F) via the exact Poisson relation."""
    return k_to_f(f_to_k(t_f) * (P0 / p_hpa) ** KAPPA)


def dry_descent_surface_temp(t_f: float, p_hpa: float) -> float:
    """Surface temperature after lossless dry adiabatic descent.

    Because dry descent conserves Theta and Theta == T at p = P0,
    this is identical to potential_temperature().
    """
    return potential_temperature(t_f, p_hpa)


def linear_lapse_descent(t_f: float, z_m: float, z_surf: float = Z_SURF) -> float:
    """Approximate surface temperature using T + Gd*(z - z_surf).

    Provided ONLY for comparison. Over ~9 km this drifts ~8 F below the exact
    Poisson result because the geopotential-height / pressure mapping is not
    linear in a real (temperature-stratified) column.
    """
    return k_to_f(f_to_k(t_f) + (G0 / cp) * (z_m - z_surf))


# Reconstructed ERA5 21:00 UTC 15 Jun 1960 profile (H-grade; verify via era5_client.py)
PROFILE = [
    {"p_hpa": 500, "t_f": 14.7,  "z_m": 5860},
    {"p_hpa": 400, "t_f": -6.5,  "z_m": 7545},
    {"p_hpa": 350, "t_f": -19.8, "z_m": 8515},
    {"p_hpa": 300, "t_f": -36.6, "z_m": 9597},
]


def report() -> None:
    print("Kopperl 1960 - Dry Adiabatic Descent Verification")
    print("=" * 64)
    for lvl in PROFILE:
        th = potential_temperature(lvl["t_f"], lvl["p_hpa"])
        ds = dry_descent_surface_temp(lvl["t_f"], lvl["p_hpa"])
        ll = linear_lapse_descent(lvl["t_f"], lvl["z_m"])
        print(f"p={lvl['p_hpa']:4d} hPa  T={lvl['t_f']:6.1f} F  z={lvl['z_m']:5d} m")
        print(f"    Theta (Poisson)       = {th:6.1f} F")
        print(f"    Dry descent (exact)   = {ds:6.1f} F   <-- surface T if released here")
        print(f"    Linear-lapse (approx) = {ll:6.1f} F   <-- drifts ~{th - ll:4.1f} F low")
    print("=" * 64)
    print("CORRECTION: 300 hPa dry descent = 137.2 F (not 130.2 F).")
    print("A 145-165 F peak still requires a source ABOVE 300 hPa.")


if __name__ == "__main__":
    report()
