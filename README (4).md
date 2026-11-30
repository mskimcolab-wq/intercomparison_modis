# MODIS–GOCI-II Intercomparison

A research-oriented starter toolkit for comparing top-of-atmosphere (TOA) radiance from MODIS Aqua and GOCI-II.

## Status
Early development. The included example uses synthetic, already matched radiances. Satellite ingestion, 500 m gridding, spectral adjustment and spatiotemporal matching are planned integration steps, not implemented features.

## Quick start
```bash
python -m pip install -r requirements.txt
python -m examples.run_intercomparison
python -m unittest discover -s tests
```

## Intended workflow
MODIS L1A → GEO → L1B → L2 TOA radiance extraction; GOCI-II L1B → TOA radiance extraction; common grid → quality screening → temporal and spectral matching → statistics.

## Data sources
- MODIS Aqua: https://oceancolor.gsfc.nasa.gov/
- GOCI-II: https://www.nosc.go.kr/

Do not commit credentials, restricted data or internal code. Confirm redistribution rights before adding a license or third-party code.
