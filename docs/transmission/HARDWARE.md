<p align="center">
  <picture>
    <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-mobile-light.jpg">
    <source media="(max-width: 640px)" srcset="../../assets/brand/doc-strip-mobile-dark.jpg">
    <source media="(prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-light.jpg">
    <img src="../../assets/brand/doc-strip-dark.jpg" alt="Coherence-Telephone documentation" width="100%">
  </picture>
</p>

# Hardware for a Coherence-Field transmission test

**Date:** 29 December 2026  
**Phase 1 remains:** two room-temperature nodes, about $60–120k$ in used gear, or an existing cavity-magnonics lab. See [`../hardware/HARDWARE.md`](../hardware/HARDWARE.md).

The carrier under test is the Coherence Field. The hardware is a pair of shielded resonators. Classical leakage is the background.

No research group has been contacted. Published apparatus is cited as engineering precedent only.

---

## 1. Two transmitters, not one

| Role | Drive | Sample | Why |
|---|---|---|---|
| Phase 1 YIG node | $\le 1\,\mathrm{mW}$ unless a measured Suhl threshold is higher | 1 mm YIG sphere | Room-temperature magnonics; leakage bound |
| Branch L LSW node | watts, empty cavity | none, or a magnet around an empty cavity | CROWS drove tens of watts in empty cavities |

**Correction.** A draft drove a YIG-loaded cavity at 10 W. That is $10^4$ times the 1 mW linear ceiling used here. Ten watts is an empty-cavity number.

YIG is centrosymmetric. Linear magnetoelectric coupling is symmetry-forbidden. A YIG sphere is still the right first transducer for a cheap leakage bound.

---

## 2. Canonical cavity

Shared with the theory and limits pages:

- Cylindrical TM$_{010}$ at $5.000\,\mathrm{GHz}$
- Inner radius $R = 22.95\,\mathrm{mm}$
- Inner height $h = 30.00\,\mathrm{mm}$
- Volume $V = 49.6\,\mathrm{cm}^3$
- Axial $B_0$ so that $\mathbf{E}_{\mathrm{mw}} \parallel \mathbf{B}_0$ for an ALP / $E\cdot B$ search
- YIG sphere off axis, near the $H_\phi$ maximum, $B_0 = 0.179\,\mathrm{T}$

Loaded $Q_L \sim 5{,}000$–$6{,}000$ at 300 K gives a ringdown of about $0.16$–$0.19\,\mu\mathrm{s}$. That is fast compared with the $3.34\,\mu\mathrm{s}$ light time over 1 km. Fast ringdown does **not** make a 1 µs bit readable at weak coupling.

Tune with a dielectric rod through a waveguide-below-cutoff chimney.

---

## 3. Receiver chain

Phase 1: room-temperature HEMT, raw IQ, independent Rb/OCXO or GPS-disciplined clock, fibre-only data.

Later, if a candidate survives: 4 K HEMT, then 20 mK JPA or a single-microwave-photon counter. A photon counter is a detector upgrade. It does not create a coupling.

CROWS reached $>300\,\mathrm{dB}$ isolation with nested shields and analogue optical fibre. SMA connectors and ordinary coax leak. Copy the isolation, not the shared 10 MHz reference. Shared clocks are a leakage path.

Inject a weak in-box test tone at an offset frequency so the receiver chain can be proved alive without opening the shield.

---

## 4. Shielding and witnesses

1. Nested Faraday shields at each node.
2. Battery power during runs. No mains, coax, or Ethernet across the inner shield.
3. Mu-metal or a flux return around each bias magnet.
4. Vibration isolation. Room-temperature cavity–magnon–phonon coupling is real.
5. Witness sensors: magnetometer, RF sniffer, accelerometer, thermometer, mains phase.
6. Dummy-load runs with the same electronics and no cavity $E\cdot B$.

Any candidate that tracks a witness, survives the dummy load, or dies when a shield is added is leakage.

---

## 5. Modulation and the 1 km test

Use constant-envelope BPSK for detection. It keeps transmitter power constant and avoids AM leakage into rails or temperature.

**Correction.** Do not use a 1 µs single-shot spacelike decision. At the one-hour bound the 1 µs SNR is $\sim 7 \times 10^{-5}$. The existing honest timing test already averages many bits and asks whether accuracy beats chance inside the spacelike window. Keep that design.

Independent clocks, offline frequency-offset recovery, and a preregistered deadline shorter than $d/c$ after timing margins.

Soft-decision codes can clean a real weak link. They cannot create one. The archived Hamming(7,4) run made BER worse.

---

## 6. Materials upgrades, later

| Material | Role | Limit |
|---|---|---|
| Cr$_2$O$_3$ | Linear magnetoelectric control in the same cavity | Modest $\alpha$; a control, not a first telephone |
| MnBi$_2$Te$_4$ | Dynamical $\theta$ at 44 GHz below 25 K | Local crystal physics; tiny volume |
| Hematite | Low damping, smaller stray field | Weaker photon-magnon coupling than YIG |
| Multi-sphere YIG | Larger spin volume | Still a transducer |

These are upgrades after Phase 1, not a substitute for leakage controls.

---

## 7. Staged build

| Stage | Goal | Kill gate |
|---|---|---|
| 0 | Machine the cavities, measure $Q$ and YIG coupling | $Q_L$ and splitting must be real, not assumed |
| 1 | Two-room leakage bound | Dummy load, witness, shielding, or distance lights up $\Rightarrow$ leakage |
| 2 | $\sim 1\,\mathrm{km}$ timing test | Accuracy inside the spacelike window must beat 50% at $5\sigma$, then replicate |
| 3 | Cryogenic or empty-cavity LSW upgrade | Only after Stage 1 controls are clean |
| 4 | Multi-node switchboard | Only if a shield-invariant carrier is confirmed |

Phase 1 cost stays the existing hardware page. Cryogenic stages are optional and later.

---

## 8. What this page refuses to claim

- That 10 W into YIG is a linear drive.
- That a 1 µs pulse can be decoded at the current bound.
- That SRF plus a YIG bias field is a first experiment.
- That a kbit/s dark-photon number at 10 cm is a telephone.
- That any named laboratory is a collaborator. None has been contacted.
