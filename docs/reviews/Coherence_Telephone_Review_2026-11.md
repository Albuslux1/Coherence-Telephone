<p align="center">
  <picture>
    <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-mobile-light.jpg">
    <source media="(max-width: 640px)" srcset="../../assets/brand/doc-strip-mobile-dark.jpg">
    <source media="(prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-light.jpg">
    <img src="../../assets/brand/doc-strip-dark.jpg" alt="Coherence-Telephone documentation" width="100%">
  </picture>
</p>

# Coherence Telephone: A Sous-Critic Review

> **Historical review.** This describes the December 2025 / early November 2026 tree, before the honest rebuild and the 28 December 2026 overhaul. Current claims: [`../../README.md`](../../README.md) and [`../STATUS.md`](../STATUS.md).

**Repo:** https://github.com/Albuslux1/Coherence-Telephone (cloned 2026-11-11 at commit `528c4c5`, last updated Dec 24 2025)
**Author reviewed:** John Bollinger (@AlbusLux1)
**Reviewer:** Grok Bot, reviewing at John's request. This is a friendly review, but it is meant to be rigorous.
**Scope:** I read the README, the FAQ, the Magnon-Implementation docs, the protocols, the whitepapers and the math notes. I skimmed the philosophy folder. I ran **every one of the 26 Python scripts** and patched them where needed so they would run (the patches are listed in the Appendix). I also wrote an independent Chern-number check (`/workspace/review/chern_check.py`) and confirmed that the Zenodo DOI resolves.

> Kitchen framing, used once: the dish on the menu is "instant messages through a topological field." Right now the kitchen has a beautiful menu and a well-organized pantry list. The tasting spoons (the simulations) were mostly seasoned to taste like the menu. This review is about getting an honest tasting spoon into the pot.

---

## 0. TL;DR

1. **The experiment's instinct is good.** You have a null and an alternative, a differential control (matched vs. mismatched), kill gates, a list of failure modes, and a commitment to publish null results. That is better scientific hygiene than most speculative repos have.
2. **The simulations cannot provide evidence, because almost all of them hard-code the conclusion.** Matched nodes literally share one variable. Mismatched coupling is set by hand to `1e-6`, `exp(-100)` or `exp(-200)`. T₂* is entered as `exp(2C)` and then "measured" back. Several printed conclusions are fixed strings that contradict the numbers computed just above them.
3. **When the code actually runs, it often contradicts the README.** The "Validated in Simulation (v1.2)" magnon sweep reaches **67% max fidelity for matched topology**, not ">99%". The Earth–Moon sims report **"No FTL detected"** with **40% BER**. Hamming(7,4) makes BER **worse** (12.5% → 32.8%). The "smoking gun" figure code gives the mismatched C=2 node a **+0.30** correlation with the transmitted signal, not zero.
4. **The "70 dB" SNR is not reproduced anywhere.** The derivation script prints **117 dB**, and that figure comes from a unit error (missing 1/Z₀). It also compares a static energy to kT, which is not an SNR.
5. **The physics chain breaks at its first link.** θ = 2π𝒞 is equivalent to θ = 0, because θ is only defined mod 2π (your own MAGNON doc says "θ = 2πn for trivial phase"). A uniform θ has no effect on Maxwell's equations. Axion electrodynamics is local and causal, so it cannot carry a non-local signal.
6. **YIG is not a "𝒞 = 3 magnon crystal."** The repo's 𝒞 = 3 comes from a toy honeycomb model. Computed correctly, that model only gives **𝒞 ∈ {−1, 0, +1}**. At the claimed "𝒞 = 3" point (D/J = 0.9, Bz/J = 0.25) it gives **𝒞 = −1**. The repo's own integrator returns non-integers between −2.5 and −2.64, which drift with grid size. In this model a uniform field cannot change 𝒞 at all.
7. **The biggest design problem is the control knob.** "Mismatch" is created by changing the bias field B, and changing B also detunes the magnon frequency. Classical resonant crosstalk is therefore *also* "only present when matched". A 10 MHz detuning gives about **−26 dB** of classical suppression, which reproduces your predicted ">20 dB topology contrast" with no new physics at all.
8. **This is fixable.** A 2×2 frequency × "topology" design, separate rooms with separate magnets, clocks and power, a blinded random bit stream, an injected positive control, and a preregistered analysis with **N ≈ 4,000 bits** would turn this into a real falsification test. Getting a true "faster than light" answer needs **km-scale separation with µs-scale single-shot timing**, not the Moon.

---

## 1. What it claims

- **Core claim (README):** "topologically protected qubits (Chern ≥ 3) coupled via axion electrodynamics can transmit information instantly across arbitrary distance by modulating the shared coherence field — not the qubit state."
- **Mechanism chain:** Chern number 𝒞 → axion angle θ = 2π𝒞 → ΔL = (θα/2π) E·B → "Cosmic Coherence Field" (CCF) modulation → receiver with the same 𝒞 responds, and receivers with different 𝒞 do not ("topological addressing").
- **Room-temperature pivot (credited to Dr.-Ing. Paul Wilhelm):** topological magnons in YIG spheres. The README says "Validated in Simulation (v1.2)", "SNR > 70 dB", "<$50k", 300 K, and calls YIG a "𝒞=3 Magnon Crystal [that] couples to the Coherence Field exactly like a 𝒞=3 Qubit Array."
- **Hypotheses:** H₀ is "no signal, or signal persists when topologies are mismatched." H₁ is "signal only when Chern numbers match."
- **Quantitative predictions (FAQ 20):**
  - T₂* rises by more than 2× at 𝒞 = 3 compared with 𝒞 = 1.
  - Matched correlation exceeds 4.5σ, and mismatched correlation stays below 1σ.
  - The signal does not depend on distance.
  - Earth–Moon latency is under 100 ms.
- **Causality defence:** the "Principle of Temporal Integrity" (PTI) says the CCF is pre-geometric, so channels that would create paradoxes have zero capacity.
- **Archive:** DOI 10.5281/zenodo.18050752 **resolves**. It is the concept DOI, which redirects to record 18050753: "Albuslux1/Coherence-Telephone: Coherence Telephone Framework v1.0.0", a software archive dated 2025-12-25 (6 downloads and 55 views at the time of checking). It is a GitHub release snapshot, not a peer-reviewed publication. That is fine, but it should be described that way.

---

## 2. What checks out (genuinely good)

- **Falsification framing.** You give an explicit H₀/H₁, an outcome-interpretation matrix, "kill gates" in the roadmap, a "What would failure look like?" table, and "publish null result (still valuable)". You also name classical leakage as the main enemy. That is the right enemy to name.
- **The differential-control instinct.** Comparing matched with mismatched conditions is exactly how real experiments separate signal from systematics. The flaw is in the knob used to create the mismatch (Section 5), not in the idea.
- **Timing as the decisive observable.** Framing the question as "arrival before d/c means non-local" is correct, and it is how Bell-test loophole closing works.
- **PTI takes the tachyonic antitelephone seriously.** Most FTL proposals ignore it, and you engaged with it directly.
- **Real material numbers are mostly right:**
  - The roughly 10¹⁹ spins in a 1 mm YIG sphere checks out. I get about 1.1×10¹⁹ Fe ions.
  - The thermal magnon occupation n_th ≈ 1,250 at 5 GHz and 300 K is correct.
  - The YIG damping values are correct (α ≈ 3×10⁻⁵ to 10⁻⁴).
  - Room-temperature cavity–magnon strong coupling is real and routinely demonstrated.
  - The S₂₁ input–output formula has the standard form.
- **`noise_floor_reality_check.py` is honest.** It labels its own α = 10⁻⁵ as "Optimistic" against literature values. More of the repo should work like that file.
- **The axion-electrodynamics references are real physics.** Wilczek (1987), Qi–Hughes–Zhang (2008) and Essin–Moore–Vanderbilt (2009) are real, and the topological magnetoelectric effect has been measured (quantized Faraday/Kerr rotation, e.g. Wu et al., *Science* 2016).
- **Cost awareness.** Moving from a $2M dilution-fridge plan to a room-temperature YIG plan is what makes this testable by a normal microwave lab at all.
- **Openness.** The code is public, there are toy-model disclaimers in several places, the work is archived on Zenodo, and collaborators are credited.

---

## 3. Where it collides with known physics

I've labelled each point as **[Established]** physics, **[Repo error]**, or **[Speculation, fine to test]**.

### 3.1 θ = 2π𝒞 is trivial, and a uniform θ does nothing [Established]
- θ is an angle, so it is only defined mod 2π. A time-reversal-invariant 3D TI has θ = π, and a trivial insulator has θ = 0. Your own `MAGNON_ELECTRODYNAMICS.md` §2.1 says "θ = 2πn for trivial phase". **θ = 2π𝒞 is therefore θ = 0 in the bulk, for every integer 𝒞.** The "channel" labels θ = 2π, 4π, 6π all describe the same physical state.
- θE·B is a total derivative when θ is constant. Only ∇θ (at interfaces) and ∂θ/∂t (dynamical axions) change Maxwell's equations. Your own `axion_magnon_coupling_derivation.py` prints the modified equations, and only grad(θ) and dθ/dt appear in them. A static θ = 6π produces no force, no frequency shift and no "address."
- The relation people actually mean is about surfaces: the surface Hall conductance is (θ/2π)·e²/h, and a 2D Chern insulator has σ_xy = 𝒞·e²/h. **Mixing up a 2D Chern number with a 3D bulk θ is the conceptual seam the whole addressing scheme rests on.**
- Axion electrodynamics is Maxwell's theory plus a material response. It is **local, Lorentz-covariant and causal**, and its fields propagate at or below c inside the material. Calling it "established physics" (README: "This isn't speculative physics—each step uses established mechanisms") is true only up to the step where the CCF enters. Everything that makes it a telephone sits in the CCF step, which is **[Speculation]**.

### 3.2 Magnon Chern numbers don't produce a θE·B term [Established]
- Magnons are neutral bosons. A Chern number on a magnon band shows up as a **thermal** Hall effect and as chiral edge spin waves (e.g. the magnon Hall effect in Lu₂V₂O₇, Onose et al. 2010). It does not give an electromagnetic θ.
- Chern numbers belong to whole bands across the Brillouin zone. The cavity experiment couples to the **Kittel mode**, which is the uniform k = 0 precession: one point, not a band. "The Kittel mode's Chern number" has no meaning.
- **YIG:**
  - YIG is a cubic garnet (Ia-3d) with about 20 magnetic Fe per primitive cell, so it has many magnon bands, and its effective DMI is weak.
  - I know of no measurement establishing a 𝒞 = 3 magnon band in YIG, and certainly none that a lab bias field can switch to 𝒞 = 2.
  - The repo's "𝒞 = 3" does not come from YIG at all. It comes from a 2-band honeycomb toy model (Section 4.2).
- YIG is centrosymmetric, and magnetic order doesn't break inversion, so the **linear magnetoelectric effect is symmetry-forbidden** in YIG. The step "P = α_ME × M … this IS the θE·B term" therefore fails for the proposed material.
- **What to look at instead:** if you want a real "dynamical axion," the place to look is antiferromagnetic topological insulators such as MnBi₂Te₄. Dynamical axion fields were proposed there by Li et al. (*Nat. Phys.* 2010), and a 2025 *Nature* paper reported an axion quasiparticle in 2D MnBi₂Te₄. Those are local, cryogenic, thin-film effects, but they are the honest bridge to established physics.

### 3.3 No-signaling, relativity and causality [Established, with your Speculation correctly flagged]
- **The no-communication theorem.** FAQ 1 correctly says the theorem is "rock solid" and that the proposal routes around it with a new field. That is logically allowed: the theorem constrains quantum mechanics, not hypothetical new fields. It does mean, though, that **this is not a test of "quantum non-locality"**. It is a test for a new long-range interaction, and the README's "Is quantum non-locality … a physical field?" framing oversells what a positive result would mean.
- **Relativity.** Any *controllable* superluminal signal, combined with relativity of simultaneity, lets two moving stations build a closed loop (the tachyonic antitelephone). PTI avoids this only by implying a **preferred frame** (a "true" simultaneity), or by saying paradox-capable channels have zero capacity.
  - That has a sharp consequence you could use: **if the effect exists, its timing should depend on the lab's velocity relative to that preferred frame** (for example the CMB frame, about 370 km/s), so it would vary with sidereal time. That is a falsifiable prediction worth adding.
  - It also collides with very tight Lorentz-invariance tests, which you should acknowledge.
- **Internal tension.** PTI says "correlations can update instantly; controllable information cannot travel backward" and "Correlations ≠ signals". A telephone *is* controllable information. PTI needs to say exactly which controllable signals are allowed (spacelike, forward-in-some-frame) and why.
- **Distance independence.** "No decay with distance" for a signal that does physical work on a receiver conflicts with energy conservation unless the receiver's response draws on local energy, as a trigger would. The theory needs to say where the receiver's energy comes from.

### 3.4 Thermal noise at 300 K [Established; partly a point in your favour]
- At 5 GHz and 300 K, n_th ≈ 1,250 magnons per mode (the repo's own number). The Kittel mode of a 1 mm sphere is essentially classical, with a linewidth of about 1 MHz (α ≈ 10⁻⁴).
- Room-temperature detection of **classical** microwave signals through cavity magnonics is easy. **That is exactly the problem.** The receiver is an exquisitely sensitive classical antenna, so it will detect any leakage path.
- The "SNR > 70 dB" claim is not supported (Section 4.4).

### 3.5 Coupling-constant bookkeeping [Repo error]
- README: "g_aγγ ≈ (α/2π)(𝒞/f_a), f_a ~ 10¹² GeV → g ≈ 10⁻¹² GeV⁻¹". The arithmetic actually gives **3.5×10⁻¹⁵ GeV⁻¹**, about 300× smaller.
- More importantly, f_a is the QCD/dark-matter axion decay constant. It has nothing to do with a material's θ.
- `COUPLING_CONSTANT.md` says "[E·B] = (V/m)·T = J/m³". That is wrong, and you need ε₀c = 1/Z₀ to get an energy density. The whitepaper later includes ε₀c, but the code does not (Section 4.4).

### 3.6 Is the ~$30–60k setup plausible? [Mixed]

| Claim | Assessment |
|---|---|
| YIG sphere about $500, Cu cavity, used VNA, RF source, bench electromagnet | Plausible for **one** node at room temperature on the used market. **You need two complete, independent nodes**, so roughly double it. |
| "SR830 lock-in" with "carrier 100 kHz – 1 MHz" | The **SR830 tops out at about 102 kHz**. You'd need an SR865A (4 MHz) or SR844 (RF) class instrument. |
| Bit duration 5–10 µs with lock-in time constant 100 ms – 1 s | These are inconsistent. A 100 ms time constant averages over about 10⁴ bits. The README's own "1–10 bps" contradicts "~150 kHz bandwidth." |
| Budget figures | The repo quotes **$30–60k, <$50k, $150–250k, $200k, $2M and $38M** for "Phase 1" in different files. Pick one budget per phase and label it. |
| Temperature | The README says 300 K, while `EXPERIMENTAL_PROTOCOL.md` puts both crystals in **one 4 K cryostat, 1 cm apart**. That is the worst-case layout for leakage (Section 5). |

**Verdict on cost:** a room-temperature, two-node, two-room classical-leakage test is doable for about **$60–120k in used gear**, or for nearly free in an existing cavity-magnonics lab. The budget is not what limits this experiment. The design is.

---

## 4. Simulation audit: actual run results

**Environment:** Python 3.13, NumPy 2.x, SciPy, Matplotlib (Agg backend), run on 2026-11-11. Logs are in `/workspace/review/runlogs/` (as-is) and `/workspace/review/runlogs2/` (patched).

### 4.1 Do they run?

| Stage | Scripts exiting cleanly |
|---|---|
| As cloned | **8 / 26**. One of the 8 is `coherence_telephone_v1.0.py`, which is a 2-byte empty file. |
| After path-only fixes (9 scripts write to a hard-coded `/home/claude/...`, several need a missing `Visuals/` folder, and `sympy` is missing from requirements.txt) | 21 / 26 |
| After small logic patches (see Appendix) | 26 / 26 |

Real bugs I found while patching:
- `earth_moon_enhanced_final.py` calls `butter_lowpass`, which is never defined.
- Both Earth–Moon sims and `critical_coupling_phase_diagram.py` crash because the "signal" goes negative and is passed to `np.random.poisson`.
- v2.1 crashes with a scalar `TypeError`. **Even after fixing that, its sender E·B is initialised to 0 with dE/dt = 0, so the receiver is never driven at all.**
- `np.trapz` is gone in NumPy 2.

FAQ 21 says "If the code had errors, the internet would have told us by now". In fact, about 70% of the scripts don't run as cloned.

### 4.2 Code that hard-codes its conclusion

| Script (README role) | What the code does | Verdict |
|---|---|---|
| `coupled_system_simulation.py` (the "Smoking Gun … Proof", "10,000 runs") | `add_node` puts every node with the same 𝒞 onto **the same `CoherenceChannel` object**. Only the sender's channel is driven, and receivers read `channel.Phi`. **Output: matched +0.9991, mismatched +0.0214 and −0.0242.** It is one run of 1,500 steps, not 10,000 runs. | The result is set by construction: matched nodes read the *same variable*. |
| `magnon_full_sweep_dynamics.py` ("v1.2", README: ">99% fidelity") | `topo_factor = 1.0 if |ΔC|<0.1 else 1e-6`, plus an arbitrary `* 1e12` "scale to simulation units". **Actual output: max fidelity 0.67 at 𝒞 = 3 and 0.33 for every other 𝒞, and none reaches 90%.** It then prints the fixed strings "Low J_crit → HIGH SENSITIVITY … PERFECT REJECTION". | Hard-coded selectivity, and **the computed result contradicts both the README and its own printed conclusion.** |
| `cavity_transmission_simulation.py` | `g_eff = g0·exp(-(ΔC/0.1)²)`, so ΔC = 1 gives exp(−100) ≈ 4×10⁻⁴⁴. The "Splitting ~30 MHz" and ">20 dB contrast" lines are literal print strings. | Hard-coded. |
| `cavity_ringdown_simulation.py` | The same Gaussian with σ = 0.1. **Output: matched transfer 74.6%, mismatched transfer 8.6×10⁻⁸⁷.** | Hard-coded. A real ringdown with physically detuned modes would be the honest version. |
| `v2.3 Topological Coherence Enhancement` (the "Breakthrough") | It sets `T2 = base·exp(2C)·(1+0.3C)(1+0.2C)…`, simulates Ramsey fringes, then fits **and recovers exp(2.12C)**. It also uses non-integer Chern numbers (0.5, 1.5, …). Output: 𝒞 = 3 gives 29.8 ms (596×), and full-protocol coherence would need 𝒞 ≥ 4.86. | Circular: the input is read back out. Chern numbers are integers. |
| `axion_coupling_simulation.py` (makes `topology_addressing.png`, the README's "smoking gun … **zero correlation** with mismatched Control") | `response = C·α·signal·cos(0.1·2πC)`. **Measured over 200 seeds, the correlation with the transmitted signal is +0.30 for the 𝒞 = 2 control and −0.43 for both 𝒞 = 3 nodes.** The "~100× higher sensitivity" is a hard-coded plot title. Both curves are min–max normalised, so no sensitivity ratio can be computed from them. | The figure's own code **does not show zero mismatched correlation**, and the 100× claim isn't computed anywhere. |
| `physical_coupling_sim.py` | Reports "SELECTIVITY 90.4×" using the same separate-channel construction. | Set by construction. |
| `theta_modulation_bandwidth.py` | The computed bandwidth is about **10,000 kHz, flat for 𝒞 = 1, 3, 5 and 7** (it's the sampling limit). The printed "C=3: ~20 kHz … Bandwidth ∝ C²" is a literal string. | Prose contradicts the computation. |
| `ambient_yig_bandwidth.py` | "1000 averages: BER approaches 0%" is a literal print string. It models T₂* as 3.2 µs at 20 mK, 4 K and 77 K alike. | Hard-coded claim. The temperature model is suspect. |

### 4.3 Communication-performance sims (after patching)

| Script | Actual output | README / doc claim |
|---|---|---|
| v2.0 physics model | BER 0%, **but** "First detectable response: 25.0000 s" (the end of the run) and "No usable signal" | The output contradicts itself. |
| v2.1 parameter exploration | **BER 60% in every case, including the mismatched control.** The coupling never reaches the receiver (bug above). | — |
| v2.2 adaptive threshold | Matched/strong: **BER 30%** (max SNR 2.0). Matched/weak: **40%**. Mismatched: **50%**. | "Realism" engine |
| v3.1 ECC | Raw BER 12.5%. **Hamming(7,4) gives 32.8% (worse).** Golay gives 6.2%. **Nothing reaches the 0.1% target.** | README: "How we achieve <0.1% BER with current hardware". |
| `earth_moon_test_sim.py` | Arrival 2.532 s against a 1.28 s light delay. **BER 40%; received `[1,1,1,1,1,1,1,1,1,1]`** | — |
| `earth_moon_enhanced_final.py` ("One run. One number. Physics changes forever.") | Arrival **4.000 s**, BER **40%**, **"No FTL detected."** | Roadmap: "<1.28 s → The field is real" |
| `critical_coupling_phase_diagram.py` | "First FTL signal emerges at J = 0.70, arrival 0.669 s". "No error-free communication achieved". | — |

There is a deeper issue with the Earth–Moon sims. The ODE is `dC_moon/dt = … + J·Φ·(C_earth − C_moon)`, which couples the two ends **instantaneously** by construction. The "arrival time" is then the lag of a cross-correlation peak after a first-order relaxation plus a filter. **That number measures the filter and relaxation constants, not a propagation speed.** A sim cannot test FTL if FTL is written into its equations. The "Critical values — DO NOT CHANGE / Magic number" comment in that file is a red flag for parameters that were tuned by hand. *(Caveat: I clipped the negative Poisson rates so that the script could run at all. As written, it crashes.)*

### 4.4 The SNR claim
- **README: "SNR > 70 dB".** No script produces 70 dB.
- `axion_magnon_coupling_derivation.py` computes `U = (α/π)·θ·E·B·V` = **2.29×10⁻⁹ J** and prints "In temperature units: **166,047,338,654,933 K**" and "SNR at 300K: **117.4 dB**".
- **Problems with it:**
  1. **The units are wrong.** SI needs a 1/Z₀ factor, and with it U ≈ 6×10⁻¹² J. The output "1.66×10¹⁴ K" should have been an alarm bell.
  2. **The physics is wrong:** with θ = 2π𝒞 ≡ 0 and uniform, this "energy" is not observable (Section 3.1).
  3. **The statistic is wrong:** 10·log₁₀(U/kT) compares a static energy with kT. It is not a signal-to-noise ratio. A real SNR is the power delivered to the receiver at f_mod compared with the noise power spectral density × the detection bandwidth.
- The same idea appears in `MAGNON_ELECTRODYNAMICS.md` as "U ≈ 10⁻¹⁸ J ≈ 0.1 K". That is a third different number for the same quantity, and 10⁻¹⁸ J is actually about 70,000 K, not 0.1 K.

### 4.5 Chern numbers: independent check
- The repo's `magnon_hamiltonian_sweep.py` integrates over the square [−π, π]², which is not the hexagonal Brillouin zone, using a finite-difference plaquette. **It returns non-integers:**
  - Over the swept grid, the range is −2.67 to +2.67.
  - At the claimed "𝒞 = 3" point (D/J = 0.9, Bz/J = 0.25) it gives −2.516 (nk = 30), −2.558 (nk = 40), −2.602 (nk = 60) and −2.637 (nk = 100).
  - The value drifts with the grid, never reaches 3, and has the wrong sign.
- **My check** (`chern_check.py`) uses the Fukui–Hatsugai–Suzuki method on the proper hexagonal BZ, with the same model, a periodic gauge and an N = 24/48/96 grid. **Over D ∈ [−2, 2] and Bz ∈ [0, 1], the only Chern numbers are {−1, 0, +1}. At (0.9, 0.25), 𝒞 = −1.000000 at every resolution.**
- This is expected. A 2-band Haldane-type model can only give |𝒞| ≤ 1. In this model a uniform Zeeman field shifts both bands rigidly, so **B cannot change 𝒞**. That removes the protocol's "tune B to shift to 𝒞 = 2" step.

---

## 5. Experiment-design critique (the most important section)

**The question:** does H₀/H₁ isolate a non-local signal from classical leakage?
**Answer: not yet.** The design has one fatal confound and several serious leakage paths.

### 5.1 The fatal confound: the "topology" knob is also the frequency knob
- Both protocols create the mismatch by **retuning the bias field B** ("Receiver crystal: Tune B to shift to 𝒞 = 2").
- The Kittel frequency moves by about **28 GHz/T**. Even the stated ±0.1 mT stability spec corresponds to 2.8 MHz, against a linewidth of about 1 MHz.
- Classical coupling is **resonant**. Cavity leakage, dipolar fields, shared cavity modes and pickup are all strongest when sender and receiver sit at the same frequency. A Lorentzian falls off as 1/(1 + (2Δ/Γ)²), so detuning by 10 MHz with a 1 MHz linewidth suppresses it by **about −26 dB**.
- So "signal only when matched, absent when mismatched, Gaussian-ish falloff in Δ(B)" is **exactly what ordinary crosstalk predicts.** H₁ as written cannot be told apart from frequency-selective classical leakage. FAQ 9 says "Classical EM leakage would be identical in all three cases—it doesn't care about topology." That is the key incorrect premise, because leakage cares a great deal about *frequency*.
- And because YIG has no switchable Chern number (Section 3.2), there is currently no knob that changes "topology" without changing something classical.

### 5.2 Other leakage paths the current design doesn't close

| Path | Why it matters here |
|---|---|
| **The lock-in reference** | To demodulate "at f_mod", the receiver's lock-in needs the sender's modulation reference. A reference cable or shared generator is a **direct wire from sender to receiver**, and lock-ins happily detect pickup on their own reference path. |
| **A shared 10 MHz clock or a shared source** | One source with a splitter feeding both cavities (the magnon protocol schematic shows one source) makes coherent leakage almost certain. |
| **A shared magnet or cryostat, 1 cm apart** | The sender's drive modulates heating, magnetostriction and stray AC fields, which shift the receiver's resonance. Thermal crosstalk at 4 K with 1 cm spacing is large. |
| **Common-mode drift** | Mains at 60 Hz and its harmonics, HVAC, building vibration, temperature and line voltage. A periodic test pattern (a 1 Hz square wave, or a fixed message like "101101") lines up with these. |
| **Ground loops and shared power** | Galvanic paths carry the modulation. |
| **Lock-in artifacts** | Harmonic leakage, time-constant memory between ON and OFF blocks, and phase-locking to the reference. A 100 ms–1 s time constant carries information from one block into the next. |
| **Analysis freedom** | "Adaptive thresholds", selectable lag windows and stopping when it "looks good" all inflate false positives. |
| **The shielding test is secondary** | `EXPERIMENTAL_PROTOCOL.md` lists "shield between crystals" and "increase separation" only as *secondary*, with a ±10% tolerance. These are the most diagnostic tests in the whole plan and should be **primary**. |

### 5.3 Timing: the tabletop cannot test "instant"
- A 1 cm gap gives a light time of 33 ps, and 1 m gives 3.3 ns. With a **100 ms lock-in time constant, the equivalent light-distance is about 30,000 km.** No tabletop with lock-in averaging can tell instant from light-speed.
- FAQ 16 says "No shorter distance [than Earth–Moon] can definitively rule out a very fast but still subluminal signal". That is incorrect. **Any arrival before d/c is superluminal by definition**, so what matters is timing resolution compared with d/c.
- Bell tests close this with roughly 0.4–1.3 km separations and ns-to-µs timing. A km-scale ground test does the Moon's job for about 0.001% of the cost.

### 5.4 Statistics
- "SNR > 5", "p < 10⁻⁵", ">80% success over 5 trials" and "R² > 0.9 vs. Gaussian" mix several criteria with no sample-size plan and no correction for multiple comparisons. "Mismatched p > 0.05" is not evidence of absence. That needs an **equivalence test** (TOST) with a stated bound.

---

## 6. How to make the test bulletproof

### Stage A: a room-temperature classical-leakage bound (cheap, do this first)
1. **Use a 2×2 factorial design to break the confound.** Cross *frequency-matched / detuned* with *"topology"-matched / mismatched*.
   - With YIG there is no topology knob, so the honest version is: **frequency-matched receivers, one "addressed" and one "unaddressed" by whatever property the theory says matters, at the identical frequency, geometry and drive.**
   - If no such property exists in YIG, Stage A becomes a **leakage-bounding experiment**, and the topology claim waits for a material with a real, switchable band topology (and a θ that isn't ≡ 0).
2. **Add a "dummy-load" condition.** The sender's drive goes into a terminated 50 Ω load inside the same enclosure, at the same power, selected at random. Any receiver response in this condition is leakage.
3. **Physically separate the nodes:**
   - Put them in separate rooms, at least 10–30 m apart, each in its own **Faraday enclosure** (≥ 100 dB at f_carrier) plus **mu-metal** around the magnet region.
   - Give each node its **own magnet and power supply**, and run it on **batteries or UPS** with no shared ground.
   - Use **fiber-optic** links only for any data.
4. **Use independent clocks.** Each node gets its own Rb/OCXO or GPS-disciplined oscillator, with **no shared reference.** The receiver records raw IQ with timestamps. Demodulation happens **offline**, against the sender's sequence, after unblinding.
5. **Send random bit sequences.** The sender's bits come from a **hardware or quantum RNG**, at a bit rate that isn't commensurate with 60 Hz. Interleave ON, OFF and dummy-load blocks in random order. Never use a fixed message or square wave.
6. **Blind the analysis.** The receiver team never sees the sequence, and a third party holds the key. Freeze the analysis code (as a git hash) before unblinding.
7. **Add a positive control.** Deliberately inject a calibrated tiny classical leak (for example −140 dBm) and confirm the pipeline detects it. That proves the system is sensitive, and turns a null into a quantitative **upper bound** on any coupling.
8. **Monitor witness channels.** Run a fluxgate magnetometer, an RF spectrum analyzer, thermometers and an accelerometer at the receiver, and regress them out or veto on them. Also log mains phase.
9. **Make distance and shielding scans primary.** Classical near-field leakage falls roughly as 1/r³ and with each added shield layer, while the hypothesis predicts invariance. A slope fitted against distance and against shielding is the most diagnostic plot you can make.

### Stage B: a spacelike-separation test (the real "telephone" test)
- **Separation:** d ≥ 1 km, for example two buildings on a campus. d/c is then about 3.3 µs.
- **Timing:** each node is GPS-disciplined, with ±20–50 ns timestamp agreement.
- **Protocol:** for each trial, the sender's QRNG picks a bit at time t₀. The receiver must commit a **single-shot** decision within a window that closes before t₀ + d/c − margins. Ringdown on a YIG cavity takes 100 ns to 1 µs, so this is achievable at 1 km.
- **Prediction:** the hypothesis predicts accuracy above 50% inside the spacelike window. Classical physics predicts exactly 50%.
- **Add a sidereal analysis**, which tests the preferred-frame consequence of PTI.

### Preregistration and statistics
- **Preregister** on OSF before data collection. Include:
  - The primary outcome (decoding accuracy, or the correlation with the sender's bits at lag 0).
  - The test statistic and α. Use **5σ one-sided** for an extraordinary claim.
  - The equivalence bound for "null", the stopping rule, and exclusion and veto criteria.
- **Sample size.** To detect a correlation r against 0 at 5σ with 90% power, N ≈ ((5 + 1.28)/r)²:

| Effect size | Bits needed |
|---|---|
| r = 0.2 | about 990 |
| r = 0.1 | about **3,940** |
| r = 0.05 | about 15,800 |
| Decoding accuracy 55% | about 3,940 |
| Decoding accuracy 51% | about 98,600 |

- At 1–10 bps that is hours to days, which is entirely feasible. **Plan for at least 4,000 bits per condition, per cell of the 2×2.**
- **Report the null as a bound.** "Coupling < X (95% CL) at separation d" is a publishable result.

### Fix the repository so it supports the test
- **Rewrite the "smoking gun" sims** so that mismatch is *not* imposed. For example:
  - Model two physical YIG–cavity nodes with a classical leakage path, and show that frequency detuning alone reproduces the "topology selectivity."
  - That makes a great teaching figure, and it is the strongest argument *for* the 2×2 design.
- **Replace hard-coded conclusion strings** with values that are actually computed.
- **Fix or remove** the README statements that the runs contradict: ">99% fidelity", "Validated in Simulation", "SNR > 70 dB", "<0.1% BER", "zero correlation with C=2", "100×", "Proves", "Smoking gun".
- **Fix the run problems:** remove the `/home/claude` paths, add `sympy` to requirements, define `butter_lowpass`, fix the v2.1 E·B initialisation, replace `np.trapz`, delete or fill the empty `coherence_telephone_v1.0.py`, and fix the broken `earth_moon_test_protocol.txt` link.
- **Tidy the docs:**
  - `docs/Philosophy/` and `docs/philosophy/` are case-colliding folders, which is confusing on Windows and macOS.
  - Duplicate files: `README_BREAKTHROUGH_SECTION.md` ×2 and `PREDICTIONS_SIGNAL_STRENGTH.md` ×2.
  - **Reconcile the six different budgets and the two temperatures** (300 K vs a 4 K cryostat).
- **Add a "Status of evidence" box at the top of the README**, written in your own voice: *"No experimental evidence yet. Simulations are illustrations of the hypothesis, not tests of it."*

---

## 7. Verdict

**As physics:** the established pieces (axion electrodynamics, the topological magnetoelectric effect, cavity magnonics, magnon Chern bands) are real. But they don't connect the way the chain needs:
- θ = 2π𝒞 is trivial, and a uniform θ is inert.
- Magnon Chern numbers don't produce θE·B.
- YIG isn't a switchable 𝒞 = 3 crystal.
- Axion electrodynamics is local.

Everything that makes the device a *telephone* lives in the CCF hypothesis, which is new physics and should be labelled that way. That's allowed. It just means the burden of proof falls entirely on the experiment.

**As code:** the simulations illustrate the hypothesis. They don't test it.
- Selectivity is put in by hand: a shared variable, `1e-6`, or `exp(-100)`.
- When the code computes honestly, it often disagrees with the README: 67% fidelity, 40% BER Earth–Moon runs that report "No FTL detected", ECC that makes BER worse, and a "zero-correlation" control that correlates at +0.30.
- "Validated in Simulation (v1.2)" and "SNR > 70 dB" should go.

**As an experiment:** this is the strongest part, and it is salvageable. The current matched/mismatched design is confounded by frequency, because classical leakage is resonant. It also has open leakage paths (lock-in reference, shared source, magnet and cryostat at 1 cm) and timing that can't distinguish instant from light-speed. With the 2×2 design, separate rooms and clocks, QRNG bits, blinding, a positive control, preregistration, N ≈ 4k bits per cell, and then a ~1 km spacelike stage, it becomes a clean, cheap, publishable falsification test. Even a null result would yield a real upper bound.

**Bottom line, in your own words:** it's a great experiment even if it fails, *provided the experiment can actually fail.* Right now the simulations can't fail, and the tabletop can "succeed" for classical reasons. Fix those two things and you have something a microwave lab could run in a semester.

---

## Appendix: Reproducibility

- **Clone:** `/workspace/review/Coherence-Telephone` (unmodified).
- **Patched copy:** `/workspace/review/patched`. Patches applied:
  1. `/home/claude` → a writable output directory (9 scripts).
  2. Created `Visuals/` folders.
  3. `pip install sympy`.
  4. `np.trapz` → `np.trapezoid`.
  5. Clipped negative Poisson rates (both Earth–Moon sims and the critical-coupling sim).
  6. Defined the missing `butter_lowpass` (Butterworth + `filtfilt`, matching the sister scripts).
  7. Made v2.1 evaluate `sender_modulation` element-wise.
- **Logs:** `/workspace/review/runlogs/` (as-is, 8/26 OK) and `/workspace/review/runlogs2/` (patched, 26/26 OK).
- **Independent Chern check:** `/workspace/review/chern_check.py`.
- **Venv:** `/workspace/review/venv` (numpy, scipy, matplotlib, tqdm, seaborn, pandas, sympy).
- Runs are stochastic where the scripts use unseeded RNG, so exact numbers vary slightly from run to run. The qualitative results quoted here were stable.
- **Nothing was posted, opened, or sent.** No issues, PRs, comments or contact with anyone.
