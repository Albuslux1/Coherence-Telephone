<p align="center">
  <picture>
    <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="assets/brand/doc-strip-mobile-light.jpg">
    <source media="(max-width: 640px)" srcset="assets/brand/doc-strip-mobile-dark.jpg">
    <source media="(prefers-color-scheme: light)" srcset="assets/brand/doc-strip-light.jpg">
    <img src="assets/brand/doc-strip-dark.jpg" alt="Coherence-Telephone documentation" width="100%">
  </picture>
</p>

# Changelog

## [3.2.0] — 29 December 2026

### Added
- Transmission-plan section in `docs/transmission/`: overview, John's corrected plan, theory, limits, and hardware.
- Reproducible limit and link-budget code in `simulation/ct2/limits.py`, with tests. The honest simulation results are unchanged.
- Note that the honest simulation's `n_add` term sits about 80 times below the 300 K thermal noise PSD.

### Changed
- README, roadmap, FAQ, status, references, and the local showcase now point at the transmission plan.
- Preferred-frame changes to the Principle of Temporal Integrity are labelled as proposals for John's approval.

## [3.1.0] — 28 December 2026

### Changed
- Visual redesign only: cinematic README banner, immersive local showcase, matching palette on documentation strips and simulation figures.
- Factorial figure now uses a signed linear axis so negative sigma values stay readable.
- Sensitivity figure title now describes a simulated null bound, not a working link.
- Showcase figures stay fully visible on a phone; opening a figure keeps labels at a readable size.

## [3.0.0] — 28 December 2026

### Added
- Repository overhaul: active docs, archive, showcase, CI, and tests.
- Dated recent-breakthroughs section applying 26 sourced 2025–2026 results.
- Simulation studies for timing budget, local dynamical-axion ringdown, published 1 mm YIG couplings, and phonon crosstalk.
- Local static showcase in `showcase/`.

### Changed
- Active documentation now matches the honest simulation.
- Phase 1 is a 300 K YIG leakage bound, about $60–120k.
- The decisive timing test is ~1 km, not Earth–Moon.
- Hypothetical coupling is reported as `g_cf` or 2g/κ, not as a particle-physics GeV⁻¹.

### Archived
- December 2025 README, simulations, hardware lists, whitepapers, FAQ, and figures.

## [2.0.0-honest] — November 2026

- Honest simulation, errata, and preregistration. See `simulation/CHANGELOG.md`.
