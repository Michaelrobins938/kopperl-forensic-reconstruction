"""
era5_client.py
==============

Programmatic retrieval of ERA5 pressure-level temperature and geopotential for
the Kopperl 1960 heat-burst window, via the Copernicus Climate Data Store (CDS)
API.

READY-TO-RUN
------------
1. Install:   pip install cdsapi
2. Configure: create ~/.cdsapirc with your CDS URL and key (see CDS docs).
3. Execute:   python era5_client.py

If the CDS request fails (no key / offline / rate-limited), the script falls
back to the RECONSTRUCTED profile in ../data/era5_sounding_metadata.json and
prints a clear notice. The reconstructed JSON is [H]-grade and must be
replaced by live data before any publication-grade claim.
"""

import json
import sys
from pathlib import Path

LAT, LON = 32.07, -97.50
DATE = "1960-06-15"
TIME = "21:00"
PRESSURE_LEVELS = [300, 350, 400, 500]

ROOT = Path(__file__).resolve().parent.parent
TARGET_NC = ROOT / "data" / "era5_kopperl_19600615.nc"
FALLBACK_JSON = ROOT / "data" / "era5_sounding_metadata.json"


def build_request() -> dict:
    """CDS request parameters for the Kopperl window."""
    return {
        "product_type": ["reanalysis"],
        "variable": ["temperature", "geopotential"],
        "pressure_level": [str(p) for p in PRESSURE_LEVELS],
        "year": "1960",
        "month": "06",
        "day": "15",
        "time": TIME,
        "area": [LAT + 0.25, LON - 0.25, LAT - 0.25, LON + 0.25],
        "format": "netcdf",
    }


def fetch_cds() -> Path:
    """Attempt live CDS retrieval. Raises on any failure."""
    try:
        import cdsapi
    except ImportError as exc:
        raise RuntimeError("cdsapi not installed (pip install cdsapi)") from exc

    client = cdsapi.Client()
    req = build_request()
    print("[CDS] request parameters:")
    print(json.dumps(req, indent=2))
    client.retrieve("reanalysis-era5-pressure-levels", req, str(TARGET_NC))
    print(f"[CDS] saved -> {TARGET_NC}")
    return TARGET_NC


def fallback() -> None:
    """Load the reconstructed profile when CDS is unavailable."""
    print("[FALLBACK] CDS unavailable; loading reconstructed profile.")
    if not FALLBACK_JSON.exists():
        print("[FALLBACK] ERROR: reconstructed JSON missing; cannot proceed.")
        sys.exit(1)
    data = json.loads(FALLBACK_JSON.read_text())
    levels = data.get("levels", [])
    print(f"[FALLBACK] loaded {len(levels)} levels from {FALLBACK_JSON.name}")
    print(f"[FALLBACK] grade = {data.get('grade')} | verify via live CDS before publication.")


def main() -> None:
    try:
        fetch_cds()
    except Exception as exc:  # noqa: BLE001 - we intentionally degrade to fallback
        print(f"[WARN] CDS fetch failed: {exc}")
        fallback()


if __name__ == "__main__":
    main()
