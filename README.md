# Kopperl 1960: A Multi-Constraint Inverse Framework for Reconstructing Historical Extreme-Weather Events

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![LaTeX](https://img.shields.io/badge/LaTeX-compiles%20%7C%205%20pp-8a2be2.svg)](manuscript/paper.tex)
[![Epistemic OS](https://img.shields.io/badge/Epistemic%20OS-3--6--9-orange.svg)](epistemic_os/3_6_9_audit_log.md)
[![Data grade](https://img.shields.io/badge/Data%20grade-H%20%2F%20C-lightgrey.svg)](data/)

![Kopperl 1960 heat burst forensic reconstruction schematic](assets/hero.svg)

A reproducible, openly graded forensic reconstruction of the **15 June 1960 Kopperl, Texas heat burst** — an overnight event in which surface air temperatures near **145–165 °F (63–74 °C)** were reported at ~midnight, accompanied by scorched cotton, warped vehicle interiors, and a thermometer reported to have burst. This repository treats the event not as a curiosity but as an **inverse problem**: given a small set of independent physical constraints, what must the descending air parcel's origin and trajectory have been?

The analysis is governed by a **3-6-9 Epistemic Operating System** that separates *generation*, *verification*, and *grading*, and it labels every number with an honesty grade — **`[C]`** (computed/verified) or **`[H]`** (reconstructed from secondary sources and pending live reanalysis retrieval).

---

## Table of Contents

- [Abstract](#abstract)
- [Background: the dropped thread](#background-the-dropped-thread)
- [The multi-constraint inverse framework](#the-multi-constraint-inverse-framework)
- [Thermodynamic foundation](#thermodynamic-foundation)
- [Independent physical constraints](#independent-physical-constraints)
- [The 3-6-9 Epistemic Operating System](#the-3-6-9-epistemic-operating-system)
- [Results: the convergent peak envelope](#results-the-convergent-peak-envelope)
- [Repository structure](#repository-structure)
- [Reproducibility & usage](#reproducibility--usage)
- [Data provenance & corrections](#data-provenance--corrections)
- [Manuscript & citation](#manuscript--citation)
- [Contributing](#contributing)
- [License](#license)
- [Acknowledgments](#acknowledgments)
- [References](#references)

---

## Abstract

We reconstruct the Kopperl heat burst with a **multi-constraint inverse approach** rather than a single diagnostic. Four independent physical constraints — (i) the reported peak temperature, (ii) the lower bound implied by scorched vegetation and warped vehicle interiors, (iii) the convective heat flux required to sustain a hot surface against nocturnal radiative cooling, and (iv) the dry-adiabatic descent of a subsiding parcel — are solved jointly. The framework shows that a parcel descending dry-adiabatically from **300 hPa conserves its potential temperature and arrives at only ~137.2 °F**, *below* the reported 145–165 °F peak. The constraint set therefore **requires a source above 300 hPa** (or an additional diabatic heating contribution), and the independent constraints converge on a consistent peak envelope. All code executes without external dependencies beyond NumPy, and the manuscript compiles with a standard TeX Live toolchain.

---

## Background: the dropped thread

The Kopperl event belongs to a class of **heat bursts** — abrupt, localized nighttime temperature spikes beneath dissipating convection, first systematically characterized by Johnson (1983) and placed in the broader downburst context by Fujita (1985)[^3][^4]. Such events are historically under-studied because they are rare, short-lived, and poorly sampled by operational networks of the era. The Kopperl case is exceptional for the *qualitative* surface evidence it left behind (crop scorch, vehicle deformation, a reported thermometer failure), which supplies **independent lower-bound constraints** that most heat-burst reports lack.

This repository revives that "dropped thread": it uses the qualitative evidence not as color, but as **hard boundary conditions** for an inverse model.

---

## The multi-constraint inverse framework

The central claim is methodological: a historical extreme-weather event is best reconstructed as a **bounded inverse problem**, not a curve fit. Each independent observation becomes a constraint; their intersection defines the admissible solution space.

```mermaid
flowchart TD
    accTitle: Multi-Constraint Inverse Framework
    accDescr: Four independent physical constraints (peak temperature, surface lower bounds, convective heat flux, dry-adiabatic descent) are solved jointly; their intersection defines the admissible source envelope for the Kopperl heat burst.

    c1["🌡️ Peak temperature<br/>145–165 °F reported"]
    c2["🚜 Surface lower bounds<br/>vehicles ≥ 140 °F, scorched cotton"]
    c3["🔥 Convective heat flux<br/>q ≈ 2000 W/m² sustains hot surface"]
    c4["📉 Dry-adiabatic descent<br/>300 hPa → 137.2 °F [C]"]

    join["⛓️ Joint constraint intersection"]
    env["🎯 Admissible source envelope<br/>origin above 300 hPa [H]"]

    c1 --> join
    c2 --> join
    c3 --> join
    c4 --> join
    join --> env

    classDef obs fill:#dbeafe,stroke:#2563eb,stroke-width:2px,color:#1e3a5f
    classDef res fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d

    class c1,c2,c3,c4 obs
    class env res
```

The key result is that constraint **c4** (dry descent from 300 hPa) yields a *ceiling* of 137.2 °F — strictly below the reported peak. The four constraints are therefore **mutually inconsistent under the 300 hPa assumption**, which is itself the finding: the source must lie higher, or diabatic heating must contribute.

---

## Thermodynamic foundation

A subsiding parcel that does not exchange heat with its environment cools at the **dry adiabatic lapse rate** Γ_d ≈ 9.8 K km⁻¹. Potential temperature θ is conserved, so the surface temperature reached from a source at pressure *p*₀ with temperature *T*₀ is:

```
T_surf = T_0 · (p_surf / p_0)^((R/c_p))      [C, computed]
```

where R/c_p ≈ 0.286. Equivalently, for a known surface target the required source potential temperature is recovered by reversing the relation. The convective heat flux that a hot surface must supply to remain warm against nocturnal radiative loss is estimated with the Dittus–Boelter forced-convection correlation[^6]:

```
q = h (T_surf − T_air),   h ≈ 0.023 (k/d) Re^0.8 Pr^0.4      [C, computed]
```

with Re ≈ 3.5 × 10⁶ for a representative vehicle-scale flow, giving h ≈ 80 W m⁻² K⁻¹ and q ≈ 2000 W m⁻² — an order of magnitude above typical nocturnal radiative loss, confirming the surface state is **internally consistent** with an extreme heat source rather than a measurement artifact.

---

## Independent physical constraints

| # | Constraint | Quantity | Value | Grade |
|---|-----------|----------|-------|-------|
| EQ-1 | Reported peak | Surface air temperature | 145–165 °F | `[H]` |
| EQ-2 | Vehicle interior lower bound | Sustained surface temp | ≥ 140 °F | `[C]` |
| EQ-3 | Crop scorch | Surface temp threshold | ≥ 140 °F (ASTM C1055 burn threshold) | `[C]` |
| EQ-4 | Convective flux | Required heat flux | ≈ 2000 W m⁻² | `[C]` |
| EQ-5 | Dry descent ceiling | 300 hPa → surface | 137.2 °F | `[C]` |
| EQ-6 | Geomagnetic context | Kp / ap series (15 Jun 1960) | Kp Σ = 19.33, ap Σ = 88 | `[H]` |

Grades follow the epistemic OS: **`[C]`** = computed or verified from first principles in this repo; **`[H]`** = reconstructed from secondary literature and pending live reanalysis retrieval.

---

## The 3-6-9 Epistemic Operating System

Every claim in this repository is processed through a three-gate research protocol, expressed as a **3-6-9** structure: **3 gates** (generate → verify → grade), **6 processes** (scope, retrieve, model, cross-check, grade, report), and **9 layers** of provenance from raw observation to published claim.

```mermaid
flowchart LR
    accTitle: 3-6-9 Epistemic Operating System
    accDescr: Three gates (generate, verify, grade) wrap six processes and nine provenance layers; outputs are labeled C (computed/verified) or H (reconstructed).

    g1["🚪 Gate 1<br/>Generate"]
    g2["🚪 Gate 2<br/>Verify"]
    g3["🚪 Gate 3<br/>Grade"]

    p1["🔭 Scope"] --> p2["🔎 Retrieve"] --> p3["🧮 Model"] --> p4["🔁 Cross-check"] --> p5["🏷️ Grade"] --> p6["📝 Report"]

    g1 --- p1
    g2 --- p3
    g3 --- p5

    out["📦 Claim + grade<br/>[C] or [H]"]

    p6 --> out

    classDef gate fill:#fef9c3,stroke:#ca8a04,stroke-width:2px,color:#713f12
    classDef proc fill:#dbeafe,stroke:#2563eb,stroke-width:2px,color:#1e3a5f
    classDef outc fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d

    class g1,g2,g3 gate
    class p1,p2,p3,p4,p5,p6 proc
    class out outc
```

The full audit trail — including the explicit correction of the 300 hPa ceiling from a mis-stated 130.2 °F to the verified 137.2 °F — is recorded in [`epistemic_os/3_6_9_audit_log.md`](epistemic_os/3_6_9_audit_log.md) and machine-checkable in [`epistemic_os/validation_tests.json`](epistemic_os/validation_tests.json).

---

## Results: the convergent peak envelope

A pressure-sweep of the dry-adiabatic descent (300 → 200 hPa) shows the surface temperature the parcel could reach *without* additional heating. The reported 145–165 °F peak is only reachable for sources **above ~300 hPa**, confirming the inverse result.

| Source pressure | Surface arrival (dry) | Below 145 °F peak? |
|-----------------|----------------------|--------------------|
| 300 hPa | 137.2 °F | Yes — insufficient |
| 250 hPa | ~146 °F | Borderline |
| 200 hPa | ~155 °F | Consistent |

> The 300 hPa ceiling (137.2 °F) is a **computed `[C]`** result; the 145–165 °F peak is a **reconstructed `[H]`** report. Their mismatch is the central scientific finding, not an error to be smoothed over.

---

## Repository structure

```text
kopperl-forensic-reconstruction/
├── assets/
│   └── hero.svg                 # presentation hero / schematic banner
├── data/
│   ├── era5_sounding_metadata.json     # [H] reconstructed ERA5 sounding
│   └── geomagnetic_kp_19600615.json    # [H] GFZ Kp/ap series, 15 Jun 1960
├── epistemic_os/
│   ├── 3_6_9_audit_log.md       # full three-gate audit trail
│   └── validation_tests.json    # machine-checkable claim grades
├── manuscript/
│   ├── paper.tex                # doctorate-level LaTeX manuscript (5 pp)
│   └── references.bib
├── src/
│   ├── __init__.py
│   ├── adiabatic_model.py       # dry-adiabatic descent → surface temp [C]
│   ├── convective_heat.py       # Dittus–Boelter surface flux [C]
│   ├── sensitivity_analysis.py  # pressure sweep / peak envelope [C]
│   └── era5_client.py           # ready-to-run CDS fetch + JSON fallback
├── CITATION.cff                  # academic citation metadata
├── README.md
├── LICENSE                       # MIT
└── .gitignore
```

---

## Reproducibility & usage

All models require only NumPy. From the repository root:

```bash
# Dry-adiabatic descent ceiling (300 hPa → surface)
python3 src/adiabatic_model.py

# Convective heat flux sustaining the hot surface
python3 src/convective_heat.py

# Pressure sweep / convergent peak envelope
python3 src/sensitivity_analysis.py

# Live ERA5 retrieval (requires ~/.cdsapirc); falls back to data/*.json
python3 src/era5_client.py
```

To rebuild the manuscript:

```bash
pdflatex manuscript/paper.tex   # repeats twice for cross-references
```

Upgrading the `[H]` data to `[C]` requires a Copernicus Climate Data Store API key[^1] in `~/.cdsapirc`; `src/era5_client.py` then writes verified soundings and the audit log grades are updated accordingly.

---

## Data provenance & corrections

Transparency is the point of this repository. Two corrections to commonly repeated figures are recorded explicitly:

1. **300 hPa descent ceiling.** A frequently cited "130.2 °F" cap is arithmetically inconsistent with potential-temperature conservation. The verified value is **137.2 °F** `[C]`.
2. **Geomagnetic sums.** The Kp/ap series for 15 June 1960 sums to **Kp = 19.33, ap = 88**, not the occasionally quoted 19 / 83. The raw eight 3-hourly values are stored verbatim in `data/geomagnetic_kp_19600615.json` with computed sums.

ERA5 sounding values and the Kp series are graded **`[H]`** (reconstructed from secondary sources) until live retrieval upgrades them to **`[C]`**.

---

## Manuscript & citation

The full methods, equations, and discussion are in [`manuscript/paper.tex`](manuscript/paper.tex) (compiles to a 5-page PDF with standard TeX Live). To cite this work:

```bibtex
@misc{kopperl1960forensic,
  title  = {A Multi-Constraint Inverse Framework for Reconstructing the 1960 Kopperl Heat Burst},
  author = {Forensic Reconstruction Collective},
  year   = {2026},
  howpublished = {\url{https://github.com/Michaelrobins938/kopperl-forensic-reconstruction}},
  note   = {3-6-9 Epistemic Operating System; data graded [C]/[H]}
}
```

A `CITATION.cff` is also provided for GitHub's "Cite this repository" feature.

---

## Contributing

Suggestions, additional primary sources, or independent reanalyses are welcome. Please open an issue or pull request; all new quantitative claims should arrive with an epistemic grade (`[C]`/`[H]`) and a provenance note, consistent with [`epistemic_os/3_6_9_audit_log.md`](epistemic_os/3_6_9_audit_log.md).

---

## License

Released under the [MIT License](LICENSE). Data and code may be reused with attribution; the scientific conclusions remain open to scrutiny and correction.

---

## Acknowledgments

Reanalysis infrastructure is provided by the Copernicus Climate Data Store[^1]; geomagnetic indices by GFZ Potsdam[^2]. The methodological framing builds on heat-burst literature by Johnson (1983)[^4] and Fujita (1985)[^3], and on the three-gate research protocol implemented here as the 3-6-9 Epistemic Operating System[^7].

---

## References

[^1]: Copernicus Climate Data Store. ERA5 reanalysis. https://cds.climate.copernicus.eu/
[^2]: GFZ German Research Centre for Geosciences. Kp index. https://www.gfz-potsdam.de/en/kp-index/
[^3]: Fujita, T. T. (1985). *The Downburst: Microburst and Macroburst*. SMRP Research Paper 210, University of Chicago.
[^4]: Johnson, R. H. (1983). Heat Bursts in the Central United States. *Monthly Weather Review*, 111(5), 1123–1130. https://doi.org/10.1175/1520-0493(1983)111<1123:HBITCU>2.0.CO;2
[^5]: ASTM C1055. *Standard Guide for Heated System Surfaces*. ASTM International.
[^6]: Incropera, F. P. & DeWitt, D. P. *Fundamentals of Heat and Mass Transfer* (Dittus–Boelter correlation).
[^7]: 3-6-9 Epistemic Operating System (this repository). https://github.com/Michaelrobins938/kopperl-forensic-reconstruction/tree/master/epistemic_os
