<p align="center">
  <picture>
    <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-mobile-light.jpg">
    <source media="(max-width: 640px)" srcset="../../assets/brand/doc-strip-mobile-dark.jpg">
    <source media="(prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-light.jpg">
    <img src="../../assets/brand/doc-strip-dark.jpg" alt="Coherence-Telephone documentation" width="100%">
  </picture>
</p>

# Hardware: Phase 1

**One budget. One temperature.**

| Item | Phase 1 choice |
|---|---|
| Temperature | **300 K** |
| Nodes | Two complete, independent YIG cavity nodes |
| Cost | About **$60–120k** in used gear, or nearly free in an existing cavity-magnonics lab |
| Cryostat | Not required for Stage A |
| Lock-in | If used at all, not an SR830 for a 100 kHz–1 MHz carrier. The SR830 tops out near 102 kHz. Prefer raw IQ and offline demodulation |
| Timing | Independent Rb/OCXO or GPS-disciplined clocks. No shared 10 MHz reference |

## Why these numbers

Room-temperature YIG cavity magnonics is routine. Hong et al. (2026) coupled a **1 mm YIG sphere** — the same size this project uses — and measured Rabi splittings of 92 MHz and 180 MHz depending on the photonic lattice. Those are local device numbers. They set realistic coupling, not a long-range link.

The quantum regime of these hybrids is a cryogenic prospect. Serha et al. (2026) measured short-wavelength YIG magnon lifetimes above 18 µs at **30 mK**. That undercuts any claim that room temperature is where magnon coherence is best.

## Witness sensors

A fluxgate is enough for a leakage veto. Stronger magnetometry exists — levitated ferromagnets below ℏ energy resolution (Ahrens et al., *Phys. Rev. Lett.* **134**, 110801, 2025) and nanophotonic NV cavities (Sorensen et al., arXiv:2511.19831, preprint) — but Phase 1 does not need them.

## What Phase 1 does not buy

Two Quantinuum H2 systems, dilution refrigerators, or a $2 M / $38 M grocery list. Those belonged to the December 2025 roadmap and are archived. Quantinuum processors are used to protect logical qubits (Paetznick et al., *Nature* **654**, 349, 2026). Nothing in that work connects them to a coherence field.
