# Coherence Telephone v2: the Honest Simulation

**Concept and experiment:** John Bollinger (@AlbusLux1)
**v2 rebuild:** John Bollinger, assisted by an AI assistant (Grok Bot), November 2026
**Status:** *No experimental evidence exists yet, for or against.* This folder is a test bench. It is not a result.

> "Great experiment even if it fails." That only holds if the experiment **can** fail. v2 exists to make sure it can.

---

## Why v2 exists (the plain version)

I'll say it straight: **the v1 simulations encoded their own results.**

- In the "smoking gun" sim, matched receivers literally read the same variable as the sender.
- The mismatched coupling was typed in by hand as `1e-6`, `exp(-100)` or `exp(-200)`.
- Coherence time was entered as `exp(2C)`, then "measured" back out.
- Several printed conclusions were fixed text that disagreed with the numbers computed just above them.

When the v1 code was actually run, it often disagreed with the v1 README. For example, the "validated" magnon sweep reaches 67% fidelity rather than >99%, and the Earth–Moon sims print "No FTL detected". The full list is in [`ERRATA_v1.md`](ERRATA_v1.md).

**v2 replaces those simulations.** The v1 files stay in the repo unchanged, as history.

## What v2 does differently

- **Real hardware physics.** Each 1 mm YIG sphere is simulated as its Kittel-mode magnon:
  - linearised Landau–Lifshitz–Gilbert dynamics at γ = 28 GHz/T;
  - Gilbert damping α = 10⁻⁴ (3×10⁻⁵ also tested), which gives a 1 MHz linewidth at 5 GHz;
  - thermal Langevin noise at 300 K (about 1,250 thermal magnons per mode);
  - amplifier noise.
- **Classical leakage is modelled as the main enemy, not ignored.** It enters through three paths:
  - frequency-dependent crosstalk through the receiver's own resonance;
  - a shared-reference / common-mode path;
  - a light-speed delay that depends on the separation.
- **The coherence field is optional and off by default.** A hypothetical coupling `g_cf` can be switched on, made topology-selective, and injected at any strength to see whether the analysis would catch it. **Default `g_cf = 0`.** Nothing in the code knows which answer is "wanted."
- **Self-checks that can fail.** `run_all.py` ends with ten PASS/FAIL checks. They include:
  - a textbook Chern-number test;
  - a false-positive-rate test;
  - an injection-recovery test;
  - "classical physics must NOT produce a topology effect";
  - "light-speed signals must NOT beat chance inside the spacelike window."

## Run it

```bash
cd v2_honest_simulation
pip install -r requirements.txt
python run_all.py        # about 30-60 s on a laptop, fixed seeds
```

This writes `figures/fig1..fig5_*.png`, `results/results.json` and `results/results_table.md`.

## What it shows (numbers from `results/results_table.md`)

### 1. Real Chern numbers ([fig1](figures/fig1_chern_numbers.png))
- The honeycomb DMI magnon model, computed with the Fukui–Hatsugai–Suzuki method over the true Brillouin zone, only has **C = −1 or +1**. Its gap closes at D = 0.
- The Zeeman field shifts both bands together, so **it cannot change C at all**.
- At v1's "C = 3 point" (D/J = 0.9, Bz/J = 0.25), the converged answer is **C = −1** at every grid size.
- YIG itself has no switchable Chern number. In v2, "topology" is a property of the *sample*, and it is never set with the bias field.

### 2. The v1 protocol was confounded ([fig2](figures/fig2_v1_protocol_confound.png))
- v1 made the "mismatch" by retuning the receiver's field. A 0.36 mT change shifts the resonance by 10 MHz.
- **With ordinary leakage alone (g_cf = 0)**, that gives a **≈25 dB drop** in received signal. The receiver's Lorentzian predicts 26 dB.
- That is the >20 dB "topology contrast" v1 predicted, produced with no new physics.

### 3. The 2×2 design fixes it ([fig3](figures/fig3_factorial_2x2.png))
The design crosses frequency (matched vs. detuned) with topology (matched vs. mismatched), and adds a dummy-load control. The topology effect is the difference between the two frequency-matched cells.

| Setup | Topology effect |
|---|---|
| Leaky tabletop, classical world | z = −0.4 (none, correctly), even though every cell lights up at 40+ σ from leakage, *including the dummy load* |
| Leaky tabletop, hypothetical topology-selective coupling injected | z = +9.6 (caught) |
| v2 isolated setup, classical world | Every cell < 2 σ, z = +0.7 |
| v2 isolated setup, coupling injected | z = +18.3 |

### 4. How small a coupling we could see ([fig4](figures/fig4_sensitivity_bound.png))
- With α = 10⁻⁴ and white noise, a 5σ discovery (90% power) needs **2g/κ ≈ 1.7×10⁻⁵ after 1 s** and **2.8×10⁻⁷ after 1 h**.
- **A null result after 1 hour means g_cf < 0.33 s⁻¹ (95% CL)**, about the same as a −140 dB leak.
- A Monte-Carlo check of the threshold detected 87% and 92% of injected signals (target 90%). The null false-positive rate at p < 0.05 is 5.0%.
- *Caveat:* real hardware has 1/f drift. Measure the Allan deviation and stop trusting 1/√T scaling past its minimum.

### 5. The real "telephone" test: about 1 km ([fig5](figures/fig5_timing_1km.png))
- **Setup:**
  - two nodes 1 km apart, so light takes 3.34 µs;
  - independent GPS-disciplined clocks with 30 ns sync error each;
  - random bits;
  - the receiver must commit its decision before light could arrive (by 3.07 µs).
- **Results:**
  - **Light-speed coupling:** 48% accuracy inside the window, which is chance (p = 0.95). It rises to 98.5% only after d/c.
  - **Hypothetical instantaneous coupling:** 99.9% accuracy inside the window.
  - **No coupling:** 51%.
- So a campus-scale test settles "instant vs. light-speed." The Moon isn't needed.
- For comparison, a 100 ms lock-in time constant corresponds to light travelling 30,000 km, so a lock-in tabletop can't settle the timing question at all.

## What a real run looks like

1. **Run [`PREREGISTRATION.md`](PREREGISTRATION.md) as written.** Freeze it, with a date and git hash, before any data.
2. **Bound the leakage first.**
   - Put the two nodes in separate shielded rooms, each with its own magnet, battery power, clock and fiber-only data links.
   - Use the dummy load and an injected positive control.
   - Run the 2×2 with samples whose topology is a genuine material property.
3. **Only then run the 1 km spacelike test.**
4. **Report the outcome, either way.** A null becomes a published upper bound on `g_cf`. A positive goes to independent replication.

## Folder map

```
v2_honest_simulation/
  README.md            <- this file
  PREREGISTRATION.md   <- hypotheses, design, stats, stopping rules (fill in before data)
  ERRATA_v1.md         <- what was wrong in v1 and how v2 handles it
  CHANGELOG.md
  requirements.txt     <- numpy, scipy, matplotlib only
  run_all.py           <- regenerates every figure + results table, then runs self-checks
  ct2/params.py        <- constants and labelled assumptions
  ct2/chern.py         <- Fukui-Hatsugai-Suzuki Chern numbers (+ textbook QWZ check)
  ct2/link.py          <- two-node YIG link: thermal Langevin magnons + leakage + optional g_cf
  ct2/stats.py         <- phase-insensitive detection statistics
  ct2/experiments.py   <- the five studies and figures
  figures/  results/   <- generated
```

## Honest limits of v2

- These are linear, single-mode (Kittel) magnons. There are no spin-wave manifolds, nonlinearity, magnetostatic-mode crowding or 1/f noise.
- Leakage levels (−60 dB for the tabletop, −160 dB for isolated rooms) and the amplifier noise are **assumptions**. Measure them in the real setup.
- `g_cf` is a *phenomenological* knob for "some unknown instantaneous coupling." v2 does not derive it from θ = 2πC, because that derivation doesn't hold up: θ is only defined mod 2π, so θ = 2πC is equivalent to θ = 0. See the errata.
- The bits use a seeded pseudo-random generator so runs are reproducible. A real run must use a hardware or quantum RNG.

*The vacuum may or may not be listening. v2 is how we'd find out honestly.*
