<p align="center">
  <picture>
    <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="../assets/brand/doc-strip-mobile-light.jpg">
    <source media="(max-width: 640px)" srcset="../assets/brand/doc-strip-mobile-dark.jpg">
    <source media="(prefers-color-scheme: light)" srcset="../assets/brand/doc-strip-light.jpg">
    <img src="../assets/brand/doc-strip-dark.jpg" alt="Coherence-Telephone documentation" width="100%">
  </picture>
</p>

# Preregistration: Coherence Telephone, Phase 1 (YIG two-node test)

*Template prepared with the v2 simulation. Fill in every `[TBD]`, then freeze it (date + git commit hash, and ideally a copy on OSF: https://osf.io/prereg) **before collecting any data**. Nothing below may change after the freeze. Any deviation is reported as a deviation.*

- **Authors / PI:** John Bollinger [+ lab collaborators TBD]
- **Freeze date / commit:** [TBD]
- **Analysis code:** `simulation/ct2/stats.py` at the frozen commit

## 1. Hypotheses

- **H0 (null):** No sender-to-receiver coupling exists beyond classical channels. Stage A on YIG is a leakage bound: any receiver excess is explained by dummy-load, frequency, distance, or shielding behaviour. In the 1 km test, decoding accuracy inside the spacelike window equals 0.5.
- **H1 (coherence field):** An additional coupling exists that is (a) absent in the dummy-load condition, (b) does not fall off with distance or shielding, and (c) beats chance inside the spacelike window. A topology-matched contrast is claimed only if a real topology control exists that does **not** change the resonance frequency. YIG does not provide that control.
- **What counts against H1:** any of (a)–(c) failing at the preregistered sensitivity. The result is then reported as an upper bound on `g_cf`.

## 2. Design

### 2.1 Stage A: 2×2 factorial + controls (separate rooms, ≥ 10–30 m)

| Factor | Levels |
|---|---|
| Frequency | Matched (same Kittel frequency) vs. detuned by 10 MHz |
| Sample property | Optional. Use only if a real, non-detuning control exists. YIG Stage A does not claim a topology contrast. |
| Controls | Dummy load (sender drive into 50 Ω, sphere not excited); injected positive control at [TBD] dB |

- **Primary Stage A outcome:** an upper bound on coupling after dummy-load, distance, and shielding scans. A topology contrast is not the YIG primary outcome.
- **Distance and shielding scans are primary, not secondary.** Measure at 3 or more separations and 2 or more shield configurations.
- **Hardware rules:**
  - Each node has its own magnet, supply (battery or UPS) and clock (Rb or GPS-disciplined).
  - Data links are fiber only. There is no shared reference, ground or source.
- **Witness channels:** fluxgate, RF spectrum analyzer, temperature, accelerometer and mains phase. These are logged, and veto rules are fixed in advance: [TBD].

### 2.2 Stage B: spacelike test (only if Stage A is positive, or as an independent null bound)

- **Separation and timing:**
  - Node separation d ≥ 1 km (d/c = 3.34 µs).
  - Per-node timestamp uncertainty ≤ 50 ns, verified by a fiber round-trip calibration.
  - Decision deadline = d/c − 5·√2·σ_sync − latency.
- **Bits:** one fresh hardware/quantum-RNG bit per trial. The receiver decides with a threshold fixed on calibration trials that are excluded from the test set.

## 3. Blinding and randomisation

- Sender bit sequences come from a hardware/QRNG. The sequence key is held by a third party [TBD] until the analysis is frozen.
- The order of conditions (cells, dummy load, positive control) is randomised in blocks by the third party. The receiver team doesn't know the current condition.
- The analysis code is frozen and hashed before unblinding.

## 4. Statistics

- **Statistic:**
  - Phase-insensitive correlation of per-bit receiver outputs with the ±1 sequence, giving the Rayleigh statistic R = N|z|²/var (stats.py).
  - Excess power P = |z|² − var/N.
  - The topology effect is the difference in P between cells, with SE from stats.py.
- **Discovery threshold:** 5σ one-sided (p < 2.9×10⁻⁷) for the topology effect, **and** for Stage B accuracy > 0.5 (binomial).
- **Null claim:** report the 95% CL upper limit on `2g_cf/κ` and `g_cf` [s⁻¹] at the achieved noise level (sensitivity method in `experiments.sensitivity`).
- **Sample size:**
  - Planned: ≥ [TBD] s of test stream per cell. The v2 estimate is about 1 h per cell for a −140 dB-equivalent bound.
  - Also, at least 4,000 bits per cell as an absolute minimum (detects r = 0.1 at 5σ with 90% power).
  - Stage B: ≥ 4,000 test trials (enough to detect 55% accuracy at 5σ with 90% power).
- **Allan deviation:** measured first. Integration is capped at its minimum.
- **Stopping rule:** fixed N. No optional stopping, and no peeking at unblinded data.
- **Multiple comparisons:** one primary test per stage. Everything else is labelled exploratory.

## 5. Exclusions

- Exclusions are allowed only for preregistered witness-channel vetoes and documented hardware faults, logged *before* unblinding.

## 6. Outcomes and reporting

| Result | Interpretation | We will publish |
|---|---|---|
| Topology effect < threshold, positive control detected | Null: no coupling above the bound | Upper limit on g_cf, all data and code |
| Effect present, also in the dummy load or falling with distance/shielding | Classical leakage | Leakage characterisation |
| Effect present only for matched topology, distance/shield invariant, dummy-load null | Anomaly: replicate before any claim | Data + invitation to independent replication |
| Stage B accuracy > 0.5 inside the spacelike window at 5σ | Extraordinary claim | Data, code, timing calibration; independent replication required |

All raw data, the frozen analysis and this document are released whatever the outcome.
