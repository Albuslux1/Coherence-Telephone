<p align="center">
  <picture>
    <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-mobile-light.jpg">
    <source media="(max-width: 640px)" srcset="../../assets/brand/doc-strip-mobile-dark.jpg">
    <source media="(prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-light.jpg">
    <img src="../../assets/brand/doc-strip-dark.jpg" alt="Coherence-Telephone documentation" width="100%">
  </picture>
</p>

# Preregistration

The working template lives with the simulation:

**[`../../simulation/PREREGISTRATION.md`](../../simulation/PREREGISTRATION.md)**

Fill every `[TBD]`, then freeze it with a date and git hash before collecting data. The analysis code is `simulation/ct2/stats.py` at the frozen commit.

Stage A uses the 2×2 design, dummy load, positive control, witness channels, and distance/shielding scans. Stage B is the ~1 km spacelike test. Discovery threshold: 5σ one-sided. A null is reported as a 95% CL upper limit on `g_cf`.
