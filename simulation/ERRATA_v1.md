<p align="center">
  <picture>
    <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="../assets/brand/doc-strip-mobile-light.jpg">
    <source media="(max-width: 640px)" srcset="../assets/brand/doc-strip-mobile-dark.jpg">
    <source media="(prefers-color-scheme: light)" srcset="../assets/brand/doc-strip-light.jpg">
    <img src="../assets/brand/doc-strip-dark.jpg" alt="Coherence-Telephone documentation" width="100%">
  </picture>
</p>

# Errata for Coherence Telephone v1 (found Nov 2026)

v1 files are archived under `archive/v1/` and left unchanged for the record. This page lists what was wrong and what v2 does instead. These were found by running every v1 script (26 files) on Python 3.13 / NumPy 2.

## A. Simulations that encoded their conclusion

| v1 file | Issue | v2 replacement |
|---|---|---|
| `Simulations/coupled_system_simulation.py` ("smoking gun", "10,000 runs") | Nodes with the same C share **one `CoherenceChannel` object**, so matched correlation (0.999) is set by construction. It is one run of 1,500 steps. | `ct2/link.py`: separate physical nodes; coupling only through modelled channels |
| `Magnon-Implementation/Simulations/magnon_full_sweep_dynamics.py` ("Validated v1.2") | `topo_factor = 1 if match else 1e-6` and an arbitrary `*1e12`. **Actual output: max fidelity 0.67 (matched), 0.33 otherwise.** It then prints fixed text "PERFECT REJECTION". The README claimed >99%. | `experiments.factorial` |
| `cavity_transmission_simulation.py`, `cavity_ringdown_simulation.py` | `g = g0·exp(-(ΔC/0.1)²)`, so mismatch is suppressed by exp(−100) by hand. The "~30 MHz splitting" and ">20 dB contrast" are print strings. | Real Lorentzian response (`experiments.old_protocol_confound`) |
| `Coherence Telephone v2.3 …` | Inputs T₂* ∝ exp(2C), then fits exp(2.12C) back out. Uses non-integer Chern numbers. | none (circular, removed from the evidence chain) |
| `axion_coupling_simulation.py` (`topology_addressing.png`) | Over 200 seeds the code gives the **C = 2 control a +0.30** correlation with the signal (C = 3 nodes: −0.43), not "zero". "100× sensitivity" is a plot title, never computed. | `experiments.factorial` |
| `physical_coupling_sim.py`, `theta_modulation_bandwidth.py`, `ambient_yig_bandwidth.py` | Selectivity is built in by construction. "Bandwidth ∝ C²" and "BER → 0%" are print strings that contradict the computed values (bandwidth is flat at about 10 MHz for C = 1–7). | n/a |

## B. Results that contradict the v1 README when run

- `earth_moon_enhanced_final.py`: arrival 4.0 s, **BER 40%, "No FTL detected"**. `earth_moon_test_sim.py`: arrival 2.53 s, BER 40%. Both couple Earth and Moon *instantaneously* inside the ODE, so the measured "arrival time" only reflects filter settings. → v2 `experiments.timing_test` uses an explicit light-speed path versus a hypothetical instantaneous path, with independent clocks.
- `Coherence Telephone v3.1`: **Hamming(7,4) raises BER from 12.5% to 32.8%**. No code reaches the README's "<0.1% BER".
- v2.2: BER 30–40% (matched), 50% (mismatched). v2.1: BER 60% everywhere, because the sender E·B starts at 0 and never changes, so the receiver is never driven.
- "SNR > 70 dB" is not produced by any script. `axion_magnon_coupling_derivation.py` prints 117 dB and "166,047,338,654,933 K". It is missing a 1/Z₀ factor (the energy is about 6×10⁻¹² J once corrected) and compares a static energy with kT, which is not an SNR. → v2 computes detection significance from simulated noise.

## C. Chern numbers

- `magnon_hamiltonian_sweep.py` integrates over the square [−π, π]² instead of the hexagonal BZ, so its results are **non-integers** (−2.52 → −2.64 as the grid is refined) at the claimed "C = 3 point". The correct FHS result for that model is **C = −1**, and the model only allows C ∈ {−1, +1} when gapped. A uniform Bz cannot change C. → `ct2/chern.py` + fig1.

## D. Physics statements to correct

- **θ = 2πC.** θ is only defined mod 2π, so θ = 2πC is equivalent to θ = 0 (v1's own MAGNON doc says "θ = 2πn for trivial phase"). A uniform θ drops out of Maxwell's equations. The real link is that the *surface* Hall conductance is (θ/2π)e²/h.
- **Magnon Chern numbers** give a thermal Hall effect, not a θE·B term. The cavity couples to the k = 0 Kittel mode, which has no Chern number of its own.
- **YIG is cubic and centrosymmetric**, so the linear magnetoelectric effect is forbidden. It is not a switchable C = 3 crystal.
- **Axion electrodynamics is local and causal.** Everything non-local in the proposal rests on the new "coherence field" hypothesis, which should be labelled as such.
- **FAQ 9:** "classical leakage would be identical in all [topology] cases" is wrong when the mismatch is made by detuning the field, because leakage is frequency-selective (≈25 dB at 10 MHz). → fig2.
- **FAQ 16:** a shorter baseline than Earth–Moon *can* settle "faster than light": what matters is timing resolution compared with d/c (1 km, sub-µs). → fig5.
- **README:** g_aγγ = (α/2π)(C/f_a) with f_a = 10¹² GeV is 3.5×10⁻¹⁵ GeV⁻¹, not 10⁻¹². f_a also belongs to particle-physics axions, not to material θ.

## E. Housekeeping

- 9 scripts write to a hard-coded `/home/claude/...`. Several need a missing `Visuals/` folder. `sympy` is missing from requirements. `np.trapz` was removed in NumPy 2. `earth_moon_enhanced_final.py` calls an undefined `butter_lowpass`. Negative Poisson rates crash three scripts. `coherence_telephone_v1.0.py` is empty.
- **As cloned, 8 of 26 scripts ran.** 26 of 26 ran after patching.
- Budgets of $30–60k, <$50k, $150–250k, $200k, $2M and $38M all appear for "Phase 1". The README says 300 K while the protocol says a 4 K cryostat. The SR830 lock-in tops out at about 102 kHz, below the stated 100 kHz–1 MHz carrier.
- `docs/Philosophy` and `docs/philosophy` collide on case-insensitive file systems. Two documents are duplicated.
