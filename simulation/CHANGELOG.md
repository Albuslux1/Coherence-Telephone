<p align="center">
  <picture>
    <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="../assets/brand/doc-strip-mobile-light.jpg">
    <source media="(max-width: 640px)" srcset="../assets/brand/doc-strip-mobile-dark.jpg">
    <source media="(prefers-color-scheme: light)" srcset="../assets/brand/doc-strip-light.jpg">
    <img src="../assets/brand/doc-strip-dark.jpg" alt="Coherence-Telephone documentation" width="100%">
  </picture>
</p>

# Simulation changelog

## 29 December 2026
- Added `ct2/limits.py` and `run_limits.py` for transmission-plan conversions and link budgets.
- Documented the `n_add` versus thermal-noise comparison. Honest-simulation results are unchanged.

## 28 December 2026
- Moved from `v2_honest_simulation/` to `simulation/`.
- Restyled figures.
- Added timing budget, local dynamical-axion oscillator, literature cavity couplings, and phonon leakage.
- Added pytest suite.

## November 2026
- Honest rebuild replacing v1 simulations.
