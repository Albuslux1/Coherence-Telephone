<p align="center">
  <picture>
    <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="../assets/brand/doc-strip-mobile-light.jpg">
    <source media="(max-width: 640px)" srcset="../assets/brand/doc-strip-mobile-dark.jpg">
    <source media="(prefers-color-scheme: light)" srcset="../assets/brand/doc-strip-light.jpg">
    <img src="../assets/brand/doc-strip-dark.jpg" alt="Coherence-Telephone documentation" width="100%">
  </picture>
</p>

# Honest simulation

**Concept and experiment:** John Bollinger (@AlbusLux1)  
**Honest rebuild:** November 2026  
**Overhaul:** 28 December 2026

This is the current simulation. Default hypothetical coupling `g_cf = 0`. The code can fail.

The December 2025 simulations are archived in [`../archive/v1/`](../archive/v1/). The errata are in [`ERRATA_v1.md`](ERRATA_v1.md).

## Run

```bash
pip install -r requirements.txt
python run_all.py
python run_limits.py
python -m pytest -q tests
```

## What it computes

1. Chern numbers of the honeycomb DMI magnon model.
2. The v1 field-detuning confound.
3. The 2×2 factorial plus dummy load.
4. Sensitivity and a null-result bound on `g_cf`.
5. A 1 km spacelike timing test.
6. A timing budget that separates 300 K Kittel ringdown from the 30 mK literature lifetime.
7. A **local** damped dynamical-axion oscillator at 44 GHz.
8. Published 1 mm YIG cavity splittings as labelled literature inputs.
9. An injected phonon/mechanical leakage path.

Figures and tables are regenerated from the code. They are not drawn by hand.

## Limits

- Linear single-mode Kittel magnons.
- Leakage levels and amplifier noise are assumptions.
- `g_cf` is phenomenological. It is not derived from θ = 2πC.
- Seeded RNG for reproducibility. A real run needs a hardware or quantum RNG.
- `n_add = 1000` per 10 ns sample is about 80 times smaller than the 300 K thermal noise PSD of the mode. The published bound is essentially a thermal-noise bound. This is a note. The honest simulation parameters and results were not rewritten.
- `run_limits.py` writes `results/limits_tables.json`. It does not change `results.json`.
