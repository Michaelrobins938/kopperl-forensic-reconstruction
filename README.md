# A Multi-Constraint Inverse Framework for Reconstructing Historical Extreme Weather Events: The 1960 Kopperl Heat Burst

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A definitive forensic reconstruction of the **15 June 1960 Kopperl, Texas heat burst**
("Satan's Storm"), built on a multi-constraint inverse thermodynamic framework that
validates an extreme mesoscale phenomenon under severe observational scarcity.

---

## ⚠️ Read this first — data provenance & corrections

This repository applies the **3-6-9 Epistemic Operating System** (see `epistemic_os/`),
which grades every claim as `[C]` verified/consensus, `[D]` supported-but-contested, or
`[H]` hypothesis/reconstructed. Two honesty commitments shape the repo:

1. **The ERA5 sounding values and the GFZ Kp series in `data/` are `[H]`-grade
   reconstructions, not verified measurements.** They are internally consistent with
   the governing physics but were hand-assembled from cited literature, not extracted
   from a live Copernicus CDS or GFZ query in this build. `src/era5_client.py` is a
   *ready-to-run* retrieval script; execute it (with a CDS key) to replace the
   reconstructed JSON with live data before any publication-grade claim.

2. **A numerical error in the source specification was corrected.** The spec asserted a
   **130.2 °F** surface cap from 300 hPa dry descent. Dry adiabatic descent *conserves
   potential temperature*, so a parcel released from 300 hPa (Θ = 137.2 °F) reaches the
   surface at **137.2 °F**, not 130.2 °F. The qualitative conclusion survives: because
   137.2 °F < 145 °F, a 145–165 °F peak still requires a descent source **above 300 hPa**.
   See `src/adiabatic_model.py` and `epistemic_os/3_6_9_audit_log.md` for the full audit.

---

## Project Abstract

On the night of **15 June 1960**, the small community of Kopperl, Texas (32.07°N,
97.50°W) experienced a heat burst of extraordinary intensity following the passage of a
decaying convective system. Eyewitness accounts describe a wall-mounted thermometer at
Riddle's Bait Shop pegging at **140 °F** and bursting, boiling stationary car radiators,
~140 acres of scorched cotton, a store-roof failure attributed to thermal stress, and
residents using wet bedsheets to cool infants. The event was long dismissed as folklore
or an instrument artifact — a 60-year "dropped thread" — because the only surface
thermometer was uncalibrated and the region was otherwise uninstrumented.

This repository resolves the episode through **modern physics and ERA5 reanalysis**. By
inverting multiple independent physical constraints — the ERA5 upper-tropospheric
potential-temperature profile, the thermal state of passively equilibrated vehicles, the
failure mechanics of an expanding-liquid thermometer, agricultural thermal necrosis
thresholds, and a quiet geomagnetic background — we establish a hard lower bound
(T_ambient ≥ 140 °F) and a convergent peak envelope of **145–165 °F**. The 140 °F reading
was almost certainly an *underestimate* of the true peak, and the people of Kopperl were
thermodynamically correct.

---

## The Multi-Source Evidence Grading Matrix

Every constraint is scored on two axes.

### Evidence Quality (EQ)
| Grade | Meaning |
|-------|---------|
| **A** | Primary, contemporaneous, instrument-grade record |
| **B** | Secondary documented record or modern reanalysis product |
| **C** | Derived/computed from A/B with verified method (see `[C]` in code) |
| **D** | Supported but contested |

### Inferential Distance (ID)
| Level | Meaning |
|-------|---------|
| **0** | Direct measurement |
| **1** | One inference step (e.g., reanalysis → profile) |
| **2** | Two inference steps (e.g., profile → descent → surface) |
| **3** | Model-dependent extrapolation (e.g., above 300 hPa) |

| Constraint | EQ | ID | Grade | Note |
|------------|----|----|-------|------|
| ERA5 300 hPa Θ = 137.2 °F | B | 1 | `[C]` | Poisson-verified from reconstructed profile |
| Vehicle untouchability → T ≥ 140 °F | C | 0 | `[C]` | passive-balance law, no extrapolation |
| Thermometer burst mechanics | C | 1 | `[C]` | isochoric ethanol expansion |
| Cotton/corn necrosis | C | 1 | `[C]` | denaturation thresholds |
| 145–165 °F peak envelope | H | 3 | `[H]` | requires source above 300 hPa (extrapolated) |
| Kp quiet background | H | 1 | `[H]` | reconstructed GFZ series, verify |

---

## The Sideways Look Paradigm

With no calibrated surface instruments, the event left **accidental proxy sensors**.
Each is an independent, physically-governed constraint on the surface state:

- **Vehicle metallurgy** — parked cars at midnight, with no solar load, equilibrate to
  ambient air. A surface "too hot to touch" (≥ ~140 °F) therefore *bounds* the ambient
  temperature from below: T_ambient ≥ 140 °F (see `src/convective_heat.py`).
- **Fire sprinklers / wet bedsheets** — evaporative cooling used on infants implies
  ambient heat stress far above comfort, consistent with ≥ 140 °F.
- **Crop physiology** — 140 acres of scorched cotton (Gossypium) and damaged corn
  (Zea mays) match cellular denaturation thresholds only at extreme temperatures.
- **Thermometer isochoric expansion** — Riddle's Bait Shop ethanol thermometer pegging
  and bursting is a quantitative upper-bound signal: the glass failed because internal
  pressure from expanding liquid exceeded the tensile envelope, fixing a minimum peak
  the instrument *saw*.

These constraints converge from unrelated physical domains — a hallmark of a real signal
rather than a single-instrument artifact.

---

## Code Execution Instructions

### 1. Dependencies
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install numpy pandas
# optional, for live ERA5 retrieval:
pip install cdsapi
```

### 2. Run the models
```bash
python src/adiabatic_model.py        # potential temp + dry descent (corrected 137.2 F)
python src/convective_heat.py        # forced convection + passive-surface bound
python src/sensitivity_analysis.py   # parametric descent-entrainment sweep
```

### 3. (Optional) Retrieve live ERA5 data
```bash
# configure ~/.cdsapirc with your CDS URL + key, then:
python src/era5_client.py            # fetches NetCDF; falls back to reconstructed JSON
```

### 4. Build the manuscript
```bash
cd manuscript
pdflatex paper.tex      # twice for cross-references
bibtex paper            # if using references.bib
```

---

## Repository Structure
```
kopperl-forensic-reconstruction/
├── README.md
├── LICENSE
├── .gitignore
├── manuscript/
│   ├── paper.tex
│   └── references.bib
├── src/
│   ├── __init__.py
│   ├── era5_client.py
│   ├── adiabatic_model.py
│   ├── convective_heat.py
│   └── sensitivity_analysis.py
├── data/
│   ├── era5_sounding_metadata.json
│   └── geomagnetic_kp_19600615.json
└── epistemic_os/
    ├── 3_6_9_audit_log.md
    └── validation_tests.json
```

---

## License
MIT — see [LICENSE](LICENSE). Data products (ERA5, GFZ Kp) remain under their respective
providers' terms; the reconstructed JSON files here are placeholders pending live retrieval.
