# Changelog

## [2.0.0-honest] - 2026-11 (unreleased draft)

### Added
- `v2_honest_simulation/`: a self-contained, laptop-runnable rebuild (`python run_all.py`, about 30–60 s, fixed seeds).
  - Two-node YIG Kittel-mode link with thermal Langevin noise at 300 K, realistic Gilbert damping (3×10⁻⁵ to 10⁻⁴) and γ = 28 GHz/T.
  - Classical leakage channels: frequency-dependent crosstalk, a shared-reference/common-mode path, and a light-speed delay.
  - An optional hypothetical coherence-field coupling `g_cf` (default 0, optionally topology-selective).
  - Fukui–Hatsugai–Suzuki Chern numbers over the true Brillouin zone, with a textbook QWZ check.
  - 2×2 factorial (frequency × topology) + dummy load + injected positive control.
  - Sensitivity curves (5σ discovery and null-result 95% CL upper limit on `g_cf`) with a Monte-Carlo check.
  - A 1 km spacelike timing test with independent clocks and random bits.
  - `PREREGISTRATION.md`, `ERRATA_v1.md`, and ten PASS/FAIL self-checks.

### Changed
- The evidence chain no longer relies on v1 simulations. Those encoded their results (see `ERRATA_v1.md`), and v2 replaces them.
- Phase 1 now relies on separate rooms, clocks, magnets and power, with blinded random bit streams, before any distance claims.
- The decisive timing test moves from Earth–Moon to a ~1 km baseline with sub-µs decisions.

### Unchanged
- All v1 files, kept as history.
