<p align="center">
  <picture>
    <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-mobile-light.jpg">
    <source media="(max-width: 640px)" srcset="../../assets/brand/doc-strip-mobile-dark.jpg">
    <source media="(prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-light.jpg">
    <img src="../../assets/brand/doc-strip-dark.jpg" alt="Coherence-Telephone documentation" width="100%">
  </picture>
</p>

# Building a real Coherence-Telephone

**Date:** 29 December 2026  
**Hypothesis owner:** John Bollinger (@AlbusLux1)  
**Status:** research plan. No experimental evidence yet.

John's instruction is the starting point: the carrier is the hypothesized **Coherence Field**, not entanglement and not an ordinary microwave hop between two cavities. Entanglement does not signal. A microwave leak is a background to be killed. The telephone, if it exists, is a transmitter that writes onto the field and a receiver that reads the field back.

This section is the audited path from that instruction to a build. It keeps John's original transmission plan recognizable, then corrects the three deep-dive reports against each other, the honest simulation, and the primary literature.

| Document | Role |
|---|---|
| [Transmission plan](TRANSMISSION_PLAN.md) | John's plan, updated with the corrections |
| [Theory](THEORY.md) | Candidate carriers, causality, addressing |
| [Limits](LIMITS.md) | Bounds, conversions, link budget |
| [Hardware](HARDWARE.md) | What to build, and what not to drive |
| [Calculations](../../simulation/ct2/limits.py) | Reproducible numbers in `simulation/` |

Labels used below: **[Established]**, **[Engineering]**, **[Assumption]**, **[Speculation]**, **[Proposal]**.

---

## The best path to reality

1. **Keep the carrier as the Coherence Field.** Do not recast the project as an entanglement telephone or as a shielded microwave radio. **[Speculation]**
2. **Split the hypothesis into two falsifiable branches.** Branch L: the field propagates at or below $c$. Branch F: the field reconfigures with no $d/c$ delay. The same hardware tests both. Timing tells them apart. **[Speculation, with an established timing test]**
3. **Build Phase 1 as a leakage bound, not as a claimed link.** Two independent 5 GHz nodes, dummy load, shielding and distance scans, independent clocks. Report $g_{\mathrm{cf}}$ if the result is null. **[Engineering]**
4. **Use YIG as a room-temperature transducer, not as a 10 W source.** The honest simulation's $|a|^2 = 10^8$ is only about 1 nW. A 1 mm YIG sphere stays linear near 1 mW. Ten watts belongs in an empty cavity, which is a light-shining-through-wall transmitter, not a YIG magnon drive. **[Established / Engineering]**
5. **Do not promise a 1 µs single-shot bit.** At the published one-hour bound $g_{\mathrm{cf}} < 0.33\,\mathrm{s}^{-1}$, a 1 µs decision has amplitude SNR $\sim 7 \times 10^{-5}$. The 1 km test averages many randomized bits and asks whether accuracy beats chance inside the spacelike window. **[Established noise physics]**
6. **Treat Branch L as already tightly bounded if the carrier is an ordinary ALP or dark photon.** Mapping the one-hour bound onto those couplings gives $g_{a\gamma\gamma} \lesssim 3.8 \times 10^{-3}\,\mathrm{GeV}^{-1}$ at the YIG bias field, many orders of magnitude weaker than ALPS II, CROWS, CAST, and Dark SRF. A Branch L telephone at useful bit rate is not plausible for those standard carriers. **[Established bounds, applied to a speculative identification]**
7. **Keep Branch F as John's original claim, and test it by timing.** Standard vacuum LSW bounds do not automatically kill a nonlocal substrate. They also do not support it. The decisive measurement is arrival before $d/c$, then a causality check. **[Speculation]**
8. **Any change to the Principle of Temporal Integrity is a proposal for John's approval.** Preferred-frame PTI is written up as **[Proposal]**. It is not adopted project physics.

---

## What the audit changed

The four source documents agreed on the carrier and disagreed on numbers. The published set uses one cavity, one bound list, and one drive rule.

| Issue | What was wrong | What is published now |
|---|---|---|
| Dark SRF bound | Theory quoted the 2023 limit $\chi < 1.6 \times 10^{-9}$. Limits also used a 2026 refinement of order $10^{-10}$. | Both numbers, with dates. Dark SRF covers $m \lesssim 6\,\mu\mathrm{eV}$, not 5 GHz. |
| Cavity geometry | Theory used $L = 3\,\mathrm{cm}$. Limits used $L = 2R = 4.59\,\mathrm{cm}$. Hardware used $h = 30\,\mathrm{mm}$. | Shared TM$_{010}$ cavity: $R = 22.95\,\mathrm{mm}$, $h = 30.00\,\mathrm{mm}$, $V = 49.6\,\mathrm{cm}^3$. |
| Dark-photon formula | Theory used $(m/\omega)^4$ in the power ratio. | CROWS Eq. (2): power $\propto \chi^4 (m/f)^8$. |
| YIG drive | Hardware drove a YIG-loaded cavity at 10 W. Limits put the linear ceiling near 1 mW. | YIG stays at or below $\sim 1\,\mathrm{mW}$ unless a measured Suhl threshold is higher. Empty cavities may take watts. |
| 1 µs single-shot | Hardware committed a spacelike bit in 1 µs. | Incompatible with the SNR at any coupling near current bounds. Average many bits. |
| Open windows | Limits treated 6–20 µeV dark photons and 100–400 µeV ALPs as open. | Those windows are **laboratory-LSW-only**. CAST, stellar cooling, solar dark-photon cooling, CMB analyses, and other LSW experiments still apply under their own assumptions. Haloscopes apply only if the particle is dark matter. |
| kbit/s dark-photon link | Limits quoted $2.56\,\mathrm{kbit/s}$. | Recomputed: about $1.7\,\mathrm{kbit/s}$ at 10 cm under optimistic SRF assumptions, and $2 \times 10^{-5}\,\mathrm{bit/s}$ at 1 km. Not a telephone. |
| PTI replacement | Theory presented preferred-frame PTI as the cleanest resolution. | Marked **[Proposal]** for John's approval. |
| Amplifier noise | Limits said the simulation models a noiseless amplifier. | The simulation includes thermal magnon noise. `n_add` is $\sim 80\times$ below that thermal PSD. The published simulation results are unchanged; this is a note. |

The honest simulation itself was not rewritten. Default $g_{\mathrm{cf}}$ remains zero. The one-hour white-noise bound remains $g_{\mathrm{cf}} < 0.33\,\mathrm{s}^{-1}$.

---

## What would count as success

- **Null, useful:** a published upper bound on $g_{\mathrm{cf}}$, with dummy-load, shielding, and distance controls clean.
- **Branch L candidate:** a shield-penetrating, dummy-load-clean signal that arrives no earlier than $d/c$ and falls with distance as a propagating field.
- **Branch F candidate:** decoding above chance inside the spacelike window, replicated, with leakage controls clean. Only then does a causality test of PTI become meaningful.

A great experiment is still a great experiment if it fails, provided it can fail.
