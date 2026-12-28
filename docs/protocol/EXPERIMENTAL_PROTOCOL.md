<p align="center">
  <picture>
    <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-mobile-light.jpg">
    <source media="(max-width: 640px)" srcset="../../assets/brand/doc-strip-mobile-dark.jpg">
    <source media="(prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-light.jpg">
    <img src="../../assets/brand/doc-strip-dark.jpg" alt="Coherence-Telephone documentation" width="100%">
  </picture>
</p>

# Experimental protocol

**Phase 1 temperature:** 300 K  
**Phase 1 platform:** two independent YIG cavity nodes  
**Decisive timing baseline:** about 1 km, not Earth–Moon

This protocol follows the honest simulation and the November 2026 review. Freeze [`PREREGISTRATION.md`](PREREGISTRATION.md) before any data.

## Stage A — classical-leakage bound

YIG has no switchable Chern number. Stage A is therefore a **leakage-bounding experiment**. A topology claim waits for a material with a real, switchable band topology and a θ that is not equivalent to 0.

### Design

Cross two factors, and add controls:

| Factor | Levels |
|---|---|
| Frequency | Matched vs detuned by 10 MHz |
| Sample property | Whatever property the theory says matters, held at the **same** frequency, geometry, and drive |
| Dummy load | Sender drive into 50 Ω, sphere not excited |
| Positive control | Inject a calibrated classical leak and confirm the pipeline sees it |

The primary contrast is the sample-property effect **inside the frequency-matched row**.

Distance and shielding scans are **primary**. Classical near-field leakage falls with separation and with each shield layer. The speculative hypothesis predicts invariance.

### Isolation rules

- Separate rooms, at least 10–30 m apart.
- Faraday enclosure plus mu-metal around each magnet.
- Each node has its own magnet, battery or UPS power, and clock.
- Fiber only for data. No shared reference, ground, or source.
- Independent clocks. Record raw IQ. Demodulate offline after unblinding.
- Hardware or quantum RNG bits, at a rate that is not commensurate with 60 Hz.
- Witness channels: magnetometer, RF spectrum, temperature, accelerometer, mains phase.

A compact magnetometer can be a fluxgate, or a room-temperature cavity NV sensor of the class reported by Sorensen et al., arXiv:2511.19831 (**preprint**, 2026; 58 nT/√Hz). The witness is a local field sensor.

If a later materials phase characterises a dynamical-axion sample, the established readout is local optical Kerr or Raman spectroscopy with controlled field geometry (Liebman et al., *Phys. Rev. Lett.* **135**, 196601, 2025, theory proposal). It is not a lock-in comparison between two cavities.

### Sample size

Plan at least **4,000 bits per cell**. That detects r = 0.1 at 5σ with 90% power. At 1–10 bit/s this is hours to days.

### What a null means

Report an upper limit: coupling < X (95% CL) at separation d. The honest simulation's white-noise example is about −140 dB after one hour. Real hardware has 1/f drift; measure the Allan deviation first.

## Stage B — spacelike timing

- Separation d ≥ 1 km, so d/c ≈ 3.34 µs.
- GPS-disciplined clocks, tens of nanoseconds. Deployed fibre networks already spend their effort on loss, polarization drift, and timing synchronization (Reaz et al., arXiv:2509.03701, **preprint**, 2026). Those are the systematics a spacelike test has to control.
- Single-shot decision before t₀ + d/c − margins.
- The 300 K Kittel energy lifetime is about **0.16 µs** at α = 10⁻⁴, and about **0.53 µs** at α = 3×10⁻⁵. State the mode and temperature. Do not quote the 18 µs millikelvin short-wavelength lifetime as the tabletop ringdown.
- Classical physics predicts 50% accuracy inside the spacelike window.
- Add a sidereal analysis if the Principle of Temporal Integrity is taken to imply a preferred frame.

A 100 ms lock-in time constant corresponds to light travelling 30,000 km. A lock-in tabletop cannot settle "instant."

## What this protocol does not do

It does not treat MnBi₂Te₄ Kerr oscillations, ADMX exclusions, or metropolitan quantum repeaters as communication evidence. Those are local material measurements, particle-physics bounds, or light-speed fibre links.
