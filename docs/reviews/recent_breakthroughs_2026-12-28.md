<p align="center">
  <picture>
    <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-mobile-light.jpg">
    <source media="(max-width: 640px)" srcset="../../assets/brand/doc-strip-mobile-dark.jpg">
    <source media="(prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-light.jpg">
    <img src="../../assets/brand/doc-strip-dark.jpg" alt="Coherence-Telephone documentation" width="100%">
  </picture>
</p>

# Coherence-Telephone: recent scientific breakthroughs to inform the overhaul

> **Historical source note.** Section 0 describes the public repo at commit `3ca03c7`, before the 28 December 2026 overhaul. It is not a description of the current active documentation. Current claims: [`../../README.md`](../../README.md) and [`../STATUS.md`](../STATUS.md).

**Prepared:** 28 Dec 2026 (CT), for the overhaul of https://github.com/Albuslux1/Coherence-Telephone
**Scope:** Real results from 2025 through 28 Dec 2026 in the fields the repo draws on: cavity and quantum magnonics, topological magnons, high-Chern and room-temperature Chern insulators, dynamical axions and axion polaritons, axion/ALP searches, quantum networking, quantum sensing, and error correction.
**Repo state checked:** public `main` at commit `3ca03c7` (pushed 11 Nov 2026, 10:25 PM CT), "Add v2 honest simulation (replaces v1 sims; errata + preregistration)". Read remotely through the GitHub API. Nothing was cloned and nothing was written to GitHub. Also used: `/workspace/review/Coherence_Telephone_Review.md` and the local v2 results table.

> **Ground rule for the overhaul.** None of the results below supports faster-than-light, instantaneous, or otherwise non-local communication. Every effect listed is a local material response, a light-speed electromagnetic or optical link, or a bound on a weakly coupled particle. Each one is useful to this project as hardware, materials knowledge, metrology, or experimental discipline. None of them is evidence for the "coherence field".

---

## 0. What the repo currently says, and what v2 already fixed

- The README still carries the v1 claims under the November 2026 update note: "Validated in Simulation (v1.2)", the chain "𝒞 → θ = 2π𝒞 → ΔL = (θα/2π)E·B", "𝒞 ≥ 3", "g ≈ 10⁻¹² GeV⁻¹ for 𝒞=3", and FAQ 9, which says classical leakage "doesn't care about topology".
- `v2_honest_simulation/` already corrects the core errors. Its honeycomb DMI magnon model gives only 𝒞 ∈ {−1, +1}. At v1's "𝒞 = 3" point it gives −1. 𝒞 does not depend on Bz. Classical leakage alone produces a 25.4 dB "topology contrast" when the mismatch is made by detuning the field. One hour of a null result would bound the hypothetical coupling at about −140 dB. A ~1 km spacelike timing test replaces Earth–Moon.
- `Magnon-Implementation/MATERIALS.md` already says "Standard YIG has trivial topology (𝒞 = 0)" and lists MnBi₂Te₄ with its "~44 GHz" axion mode from the 2025 Nature paper. The README and FAQ still describe YIG as a 𝒞 = 3 platform and MnBi₂Te₄ as having Chern numbers set by layer count. **The repo contradicts itself on materials.**
- `ROADMAP.md` is still dated December 2025. It budgets $2 M for a 100 m link on two Quantinuum H2 systems, then $8 M, $150 M, $400 M and $2–5 B through "galactic-range" and "civilian rollout" phases.

So the overhaul's first job is to make the whole repo consistent with v2, and then to add the recent literature below.

---

## 1. Dynamical axions and axion polaritons

### 1.1 Observation of the axion quasiparticle in 2D MnBi₂Te₄
- **Authors:** Jian-Xiang Qiu, Barun Ghosh, Jan Schütte-Engel, Tiema Qian, … Su-Yang Xu (35 authors)
- **Date / venue:** Nature **641**, 62–69. Published online 16 Apr 2025; issue May 2025.
- **Status:** Peer-reviewed.
- **Primary sources opened:** https://arxiv.org/abs/2504.12572 (full PDF text read), PubMed 40240597. DOI: https://doi.org/10.1038/s41586-025-08862-x
- **Key quantitative result:** In a dual-gated 6-layer MnBi₂Te₄ device, pump–probe Kerr rotation showed a coherent oscillation of the magnetoelectric angle θ at **about 44 GHz (0.18 meV)**. The oscillation is driven by the out-of-phase antiferromagnetic magnon. The static magnetoelectric coupling α is largest at the base temperature (the temperature series runs down to **1.8 K**) and falls to zero at the Néel temperature. The authors estimate that a dynamical-axion-quasiparticle detector could probe axion dark matter in the meV range. That estimate assumes a sample area of 0.16 m², and they say sample size and THz losses still have to be solved.
- **What it changes here:**
  - *Theory:* This is the real, measured version of "magnons modulate θ". The modulation is a **local, dynamical fluctuation δθ(t)** of a material's magnetoelectric response. It is read out optically, inside one micrometre-scale flake. It is not a static label, and it is not a channel between distant samples.
  - *Materials:* It supports `MATERIALS.md`'s choice of MnBi₂Te₄ as the honest "dynamical axion" platform, and it confirms that the platform is cryogenic (below Tₙ ≈ 25 K).
  - *Roadmap:* A later, optional cryogenic materials phase could measure θ dynamics locally. That would be a condensed-matter measurement, not a communication test.
- **Caveats:** The effect is seen in a 2D flake at cryogenic temperature. The dark-matter detector is a projection, not a built instrument. Nothing in the paper involves two separated nodes or any signal travelling between them. The repo should not cite it as support for topological addressing or for distance-independent coupling.

### 1.2 Multiphoton Spectroscopy of a Dynamical Axion Insulator
- **Authors:** Olivia Liebman, Jonathan B. Curtis, Ioannis Petrides, Prineha Narang
- **Date / venue:** Phys. Rev. Lett. **135**, 196601, 4 Nov 2025.
- **Status:** Peer-reviewed (theory proposal).
- **Primary source opened:** https://link.aps.org/doi/10.1103/3zkg-95b3
- **Key result:** An all-optical pump–probe protocol in which nonlinear Raman processes drive dynamical oscillations of the axion field. The oscillations depend on the geometry of the incident fields and show up in the material's polarization and magnetization, where time-resolved Kerr rotation can measure them. The authors stress that identifying the collective axion mode is hard "due to its inherent nonlinear dynamics".
- **What it changes here:** *Protocol / hardware.* If the project ever characterizes a dynamical-axion material, the established readout is local optical Kerr or Raman spectroscopy with controlled field geometry. It is not a lock-in comparison between two cavities.
- **Caveats:** This is a theoretical proposal, not a measurement. It concerns 3D correlated insulators.

### 1.3 Perfect Nonreciprocal Axion-polaritons
- **Authors:** Abhinava Chatterjee, Chao-Xing Liu
- **Date / venue:** arXiv:2606.04341, submitted 3 Jun 2026.
- **Status:** Preprint. No journal reference is listed on the arXiv page.
- **Primary source opened:** https://arxiv.org/abs/2606.04341
- **Key result:** Fluctuations of the magnetic order give a massive axion quasiparticle that couples to electromagnetic fields. The resulting **axion polaritons "are physically magnon-polaritons."** Under suitable static E and B fields the dispersion becomes nonreciprocal, ω(k) ≠ ω(−k). In one regime a photon travelling one way decouples completely from the axion while the counter-propagating photon hybridizes strongly, which works as an optical isolator. The paper calls the 2025 MnBi₂Te₄ Kerr result "the most compelling experimental evidence to date" and notes that independent, complementary signatures are still needed.
- **What it changes here:**
  - *Theory:* It ties the "axion" language directly to ordinary magnon–polariton physics, which is local and causal. It also gives a concrete, directional signature (nonreciprocity) that a real axion-polariton material would show. That is a legitimate materials check, and it is local.
  - *Wording:* The overhaul can say plainly that "axion polariton" means a hybrid of a magnon and a photon inside the material.
- **Caveats:** Theory only, and not yet peer-reviewed. It says nothing about long-range coupling.

### 1.4 Dynamical axion quasiparticles: open quantum systems
- **Authors:** Daniel Boyanovsky
- **Date / venue:** Phys. Rev. B **114**, 314302, 2 Dec 2026. arXiv:2606.18493.
- **Status:** Peer-reviewed (theory).
- **Primary source opened:** Abstract via the Semantic Scholar record for DOI https://doi.org/10.1103/sv5m-hz64. The publisher page was not opened.
- **Key result:** Treats a dynamical axion quasiparticle coupled to a photon bath through a Chern–Simons term as an open quantum system. It finds transient non-Markovian dynamics: formation and decay of the quasiparticle, and early-time anti-Zeno behaviour.
- **What it changes here:** *Simulation.* A dynamical axion mode is a damped, finite-lifetime excitation coupled to its electromagnetic environment. Any simulation that uses one should include decay and bath coupling, not treat θ as a rigid, lossless label.
- **Caveats:** Formal theory. No numbers are taken from it here.

---

## 2. Topological magnons, high Chern numbers, room-temperature Chern insulators

### 2.1 Observation of Topological Magnon Edge States
- **Authors:** Jihai Zhang, Meng-Han Zhang, Peigen Li, Zizhao Liu, Ye Tao, Hong-Kun Wang, Dao-Xin Yao, Dong-Hui Guo, Ding-Yong Zhong
- **Date / venue:** ACS Nano **20**(1), 700–708. Published online 26 Dec 2025; print 13 Jan 2026.
- **Status:** Peer-reviewed.
- **Primary sources opened:** Abstract via the Semantic Scholar record and PubMed 41452218 for DOI https://doi.org/10.1021/acsnano.5c14794. The earlier preprint text was read at https://www.researchsquare.com/article/rs-5433600/v1. The ACS page returned a challenge page.
- **Key result:** Scanning tunnelling microscopy of **single-layer CrI₃**, a honeycomb ferromagnet, detected magnon-assisted inelastic tunnelling. The magnon spectra are gapped, and extra tunnelling conductance from magnon edge states appeared at different edge configurations. The authors present this as direct evidence for magnon Chern insulator states down to the single-layer limit.
- **What it changes here:**
  - *Materials:* Real topological magnons are studied in 2D honeycomb magnets such as CrI₃, which `MATERIALS.md` already lists with 𝒞 = ±1 and ordering temperatures of 45–61 K. The observable signature is a **chiral edge mode**, measured locally.
  - *Theory:* This supports describing magnon topology through edge states and the thermal Hall effect, not through an electromagnetic θ address.
- **Caveats:** Cryogenic 2D material. The paper does not report a Chern number above 1, and it reports no electromagnetic coupling of the magnon topology.

### 2.2 Magnon topology driven by altermagnetism
- **Authors:** Subhankar Khatua, Volodymyr P. Kravchuk, Kostiantyn V. Yershov, Jeroen van den Brink
- **Date / venue:** Phys. Rev. B **112**, 214422, 10 Dec 2025. arXiv:2507.17822.
- **Status:** Peer-reviewed (theory).
- **Primary source opened:** arXiv API abstract record for https://arxiv.org/abs/2507.17822
- **Key result:** In a 2D d-wave altermagnet on the checkerboard lattice, a magnetic field and DMI open full gaps, and the magnon bands acquire nonzero Chern numbers. The consequence is a finite thermal Hall conductivity κ_xy ∝ T⁴ at low temperature, which changes sign when the field reverses, plus chiral edge modes in a strip.
- **What it changes here:** *Theory.* It shows what a field-controlled change in magnon topology looks like in real physics: a sign change in the thermal Hall response. It is not a change in an electromagnetic coupling strength, and it is not an "address".
- **Caveats:** Model calculation. No value of |𝒞| is stated in the abstract, so none is quoted here.

### 2.3 Decoherence of chiral magnon edge modes in a topological bosonic Chern insulator
- **Authors:** Samriddha Ganguly
- **Date / venue:** J. Phys.: Condens. Matter **38**, 075801, 19 Feb 2026.
- **Status:** Peer-reviewed (theory).
- **Primary source opened:** Abstract via the Semantic Scholar record for DOI https://doi.org/10.1088/1361-648X/ae44df
- **Key result:** A Lindblad open-system treatment of edge modes in a honeycomb ferromagnet with DMI. It separates the features fixed by band topology, such as suppressed elastic backscattering, from those that "remain sensitive to environmental noise irrespective of the Chern number".
- **What it changes here:** *Theory.* This directly weakens the README's claim that "higher Chern numbers provide exponentially stronger topological protection" against decoherence. Topology protects against certain backscattering. It does not make coherence immune to the environment, and it does not depend on 𝒞 being large.
- **Caveats:** Theory on one model. It gives no room-temperature protection result.

### 2.4 Near room-temperature high Chern-number quantum anomalous Hall effect in ferromagnet NiSbO₃
- **Authors:** Xuebing Peng, Mingsu Si, Daqiang Gao
- **Date / venue:** Appl. Phys. Lett. **126**, 173104, 28 Apr 2025.
- **Status:** Peer-reviewed (first-principles prediction).
- **Primary source opened:** Abstract via the Semantic Scholar record for DOI https://doi.org/10.1063/5.0253515
- **Key result:** Monolayer ferromagnetic NiSbO₃ is predicted to have a Curie temperature of about **291 K** and an electronic Chern number **C = 3**, with **C = 6** in the bilayer. An out-of-plane electric field turns the easy axis out of plane and widens the gap.
- **What it changes here:** *Materials.* High Chern numbers (𝒞 = 3) are a real topic, but in **electronic** Chern insulators, where 𝒞 is the quantized Hall conductance in units of e²/h. They are not a property of YIG magnons. If the repo wants a "𝒞 = 3" material, this is the kind of system to cite, clearly labelled as a prediction about electrons.
- **Caveats:** A calculation, not an experiment. An electronic Chern number is not a magnon Chern number and does not set a communication channel.

### 2.5 Light-induced above-room-temperature Chern insulators in group-IV Xenes
- **Authors:** Zhe Li, Haijun Cao, Sheng Meng
- **Date / venue:** npj Computational Materials **11**, 160, 30 May 2025.
- **Status:** Peer-reviewed (computational).
- **Primary source opened:** Abstract via the Semantic Scholar record for DOI https://doi.org/10.1038/s41524-025-01662-x
- **Key result:** Circularly or elliptically polarized light is predicted to drive silicene, germanene and stanene from the quantum spin Hall state into a quantum anomalous Hall state with **C = ±2** and a gap of **at least 35 meV**, above room temperature.
- **What it changes here:** *Materials / roadmap.* Room-temperature Chern physics is being pursued, but so far as Floquet-engineered electronic states in driven 2D materials. It is not a passive room-temperature YIG sphere.
- **Caveats:** Prediction only. It needs continuous optical driving.

### 2.6 Optical control over topological Chern number in moiré materials
- **Authors:** O. Huber, K. Kuhlbrodt, E. Anderson, W. Li, K. Watanabe, T. Taniguchi, M. Kroner, X. Xu, A. Imamoğlu, T. Smoleński
- **Date / venue:** Nature **649**, 1153–1158, 28 Jan 2026.
- **Status:** Peer-reviewed (experiment).
- **Primary source opened:** PubMed 41606152 (abstract), DOI https://doi.org/10.1038/s41586-025-09851-w
- **Key result:** In twisted MoTe₂ homobilayers, resonant excitation of exciton-polaron transitions with circularly polarized light reverses the spin-valley orientation of the correlated phases, including Chern insulators, at zero magnetic field. This is non-thermal optical switching of a ferromagnetic spin state, and it gives dynamical control over a topological order parameter.
- **What it changes here:** *Protocol.* A real "topology knob" exists in some moiré Chern insulators, and it is optical and local. This matters for the 2×2 design: a genuine topology control has to change topology **without** changing the resonance frequency that classical leakage depends on. The v1 knob (the bias field B) failed that test.
- **Caveats:** Strongly correlated moiré devices at low temperature. The switching reverses the sign or orientation of the Chern state. It is not a route to room-temperature operation, and it is unrelated to signalling.

---

## 3. Cavity and quantum magnonics

### 3.1 A map of cavity magnonics: concepts, developments, and recent advances
- **Authors:** Rair Macêdo, Mawgan A. Smith, Alban Joseph, Ryan D. McKenzie, Robert L. Stamps
- **Date / venue:** J. Phys.: Condens. Matter **37**, 493003 (2025). Crossref lists 4 Dec 2025; Semantic Scholar lists 3 Nov 2025.
- **Status:** Peer-reviewed review.
- **Primary source opened:** PubMed 41183384 and the Crossref record, DOI https://doi.org/10.1088/1361-648X/ae1ab9. The IOP page returned 403.
- **Key result:** A survey covering remote and long-distance coupling, topological magnonics, nonreciprocity, and the quantum and single-magnon regimes.
- **What it changes here:** *References / hardware.* This is the right current review to cite for cavity–magnon polaritons. "Remote and long-distance" magnon coupling in this literature means coupling through microwave waveguides and cavities, which is a light-speed electromagnetic link. The repo should describe it that way.
- **Caveats:** A review. No specific coupling numbers are taken from it here.

### 3.2 Cavity-magnon polaritons strongly coupled to phonons
- **Authors:** Rui-Chang Shen, Jie Li, Yi-Ming Sun, Wei-Jiang Wu, Xuan Zuo, Yi-Pu Wang, Shi-Yao Zhu, J. Q. You
- **Date / venue:** Nature Communications **16**, 1 Jul 2025.
- **Status:** Peer-reviewed (experiment).
- **Primary source opened:** Full text at Europe PMC, PMC12216126. DOI: https://doi.org/10.1038/s41467-025-60799-x
- **Key result:** A 3D microwave cavity with a YIG sphere, in which magnon–photon polaritons are also strongly coupled to a mechanical vibration mode. The experiment was **performed at room temperature**. Coherent perfect absorption lowered the polariton decay rate, giving a polaromechanical cooperativity of **9.4 × 10³**. The authors say a quantum cooperativity well above unity "is achievable at cryogenic temperatures".
- **What it changes here:** *Hardware.* It confirms that room-temperature YIG cavity magnonics is mature, which supports a cheap room-temperature **leakage-bounding** experiment. It also shows that the quantum regime of these hybrids is a cryogenic prospect.
- **Caveats:** Classical strong coupling at 300 K. Mechanical cross-talk (phonons) is a real coupling path inside such systems, and it belongs on the list of classical leakage paths.

### 3.3 Strong magnon–photon coupling enhanced by photonic lattice flat-bands
- **Authors:** Qi Hong, Jie Qian, Fujia Chen, Yihao Yang, Yi-Pu Wang
- **Date / venue:** Nature Communications, 6 Feb 2026.
- **Status:** Peer-reviewed (experiment).
- **Primary source opened:** Full text at Europe PMC, PMC12987957. DOI: https://doi.org/10.1038/s41467-026-69326-y
- **Key result:** A **1 mm YIG sphere**, the same size the repo uses, coupled to a 1D Lieb lattice of split-ring resonators near 5.1 GHz. The flat-band mode gave a Rabi splitting of **180 MHz** for N = 12 unit cells, against **92 MHz** in a comparable dispersive tight-binding lattice. The coupling grows as √N, and "coupling pinning" keeps it from falling as the lattice grows.
- **What it changes here:** *Hardware / simulation.* It gives realistic, current magnon–photon coupling strengths for a 1 mm YIG sphere, which can be used to set the v2 link parameters. It also shows that the Kittel mode is what couples to the microwave field, as the review noted.
- **Caveats:** A local device measurement. The operating temperature is not stated in the parts of the text checked.

### 3.4 Ultralong-living magnons in the quantum limit
- **Authors:** Rostyslav O. Serha, Kaitlin H. McAllister, Fabian Majcen, Sebastian Knauer, Timmy Reimann, Carsten Dubs, Gennadii A. Melkov, Alexander A. Serga, V. Tyberkevych, A. Chumak
- **Date / venue:** Science Advances **12**(18), eaee2344, 1 May 2026. arXiv:2505.22773.
- **Status:** Peer-reviewed (experiment).
- **Primary sources opened:** https://arxiv.org/abs/2505.22773 and PubMed 42066075. DOI: https://doi.org/10.1126/sciadv.aee2344
- **Key result:** Single-crystal **YIG spheres cooled to 30 mK** showed short-wavelength magnon lifetimes **exceeding 18 µs**, nearly two orders of magnitude longer than the few hundred nanoseconds previously reported.
- **What it changes here:**
  - *Hardware / roadmap:* Long-lived quantum magnons in YIG are a **millikelvin** result. This undercuts the idea that room temperature is where magnon coherence is best, and it matters for the README's claim that 𝒞 ≥ 3 enables "room-temperature coherence effects that would otherwise require cryogenic isolation".
  - *Timing:* Lifetimes of microseconds set the ringdown and decision windows. The v2 timing test already assumes 100 ns to 1 µs cavity ringdown at 1 km, so the timing budget should state which mode and temperature it assumes.
- **Caveats:** The long lifetimes are for short-wavelength magnons at 30 mK, not for the room-temperature Kittel mode.

---

## 4. Axion and ALP searches and coupling bounds

### 4.1 ADMX: axion dark matter bounds around 3.3 µeV with DFSZ discovery ability
- **Authors:** C. Goodman, M. Guzzetti, C. Hanretty, L. J. Rosenberg, G. Rybka, … (ADMX Collaboration)
- **Date / venue:** Phys. Rev. Lett. **134**, 111002, 21 Mar 2025.
- **Status:** Peer-reviewed.
- **Primary source opened:** https://link.aps.org/doi/10.1103/PhysRevLett.134.111002
- **Key result:** With a Josephson parametric amplifier below 1 K in a dilution refrigerator, ADMX excluded DFSZ axions with masses from **3.27 to 3.34 µeV** at 90% CL, assuming a local dark-matter density of 0.45 GeV/cm³ made entirely of axions.
- **What it changes here:** *Wording / references.* Real axion searches are resonant microwave-cavity experiments that look for a local conversion of dark matter into photons. They report exclusions. The repo's use of a particle-physics coupling "g ≈ 10⁻¹² GeV⁻¹" borrows this language for a material θ, and the two should be kept apart.
- **Caveats:** The limits assume axions make up the dark matter halo. They do not constrain a hypothetical coherence field, and they should not be presented as doing so.

### 4.2 Probing KSVZ axion dark matter near 5.9 GHz with an 8-cell cavity haloscope
- **Authors:** Saebyeok Ahn, Çağlar Kutlu, Soohyung Lee, SungWoo Youn, … Yannis K. Semertzidis (CAPP/IBS)
- **Date / venue:** Phys. Rev. Lett. **135**, 211801, 17 Nov 2025.
- **Status:** Peer-reviewed.
- **Primary source opened:** https://link.aps.org/doi/10.1103/fzzl-2dyr
- **Key result:** Over **5.83–5.94 GHz**, with a flux-driven Josephson parametric amplifier near the quantum noise limit, no excess was seen. The experiment excludes **g_aγγ down to 1.2 × 10⁻¹⁴ GeV⁻¹** at 90% CL, close to the KSVZ benchmark.
- **What it changes here:** *Theory / numbers.* This frequency range overlaps the repo's 5 GHz Kittel mode. The README's "g ≈ 10⁻¹² GeV⁻¹ for 𝒞=3" is about 100 times larger than this exclusion, but only if it is read as a dark-matter axion–photon coupling, which is not what the repo's g is. The overhaul should stop quoting the coupling in GeV⁻¹ and define the hypothetical coupling in the same units as the v2 leakage bound.
- **Caveats:** A dark-matter haloscope limit. It does not apply directly to a material axion angle or to the coherence-field hypothesis.

### 4.3 Particle Data Group 2026 review: Axions and Other Similar Particles
- **Authors:** C.A.J. O'Hare, G. Rybka, B. Safdi, L. Winslow (review revised August 2025), in the Particle Data Group 2026 edition
- **Date / venue:** Review of Particle Physics 2026, section 89. The PDF footer is dated 1 June 2026.
- **Status:** Peer-reviewed reference review.
- **Primary source opened:** https://pdg.lbl.gov/2026/reviews/rpp2026-rev-axions.pdf
- **Key quantitative results:**
  - Best light-shining-through-walls limit: |g_aγγ| < **3.5 × 10⁻⁸ GeV⁻¹** (95% CL) for m_a ≲ 0.3 meV, from OSQAR.
  - CAST helioscope: |g_aγγ| < **5.8 × 10⁻¹¹ GeV⁻¹** (95% CL) for m_a < 0.02 eV.
  - ADMX and CAPP have reached DFSZ sensitivity over much of **2.7–4.91 µeV**.
- **What it changes here:** *References / framing.* Light-shining-through-walls is the closest real "send through a wall" axion experiment, and it is a light-speed conversion process with null results. It is a good model for how the repo should report its own nulls: as upper limits.
- **Caveats:** These are particle-physics couplings. They constrain neither material θ nor the speculative field.

### 4.4 Levitated ferromagnetic magnetometer with energy resolution well below ℏ
- **Authors:** Felix Ahrens, Wei Ji, Dmitry Budker, Chris Timberlake, Hendrik Ulbricht, Andrea Vinante
- **Date / venue:** Phys. Rev. Lett. **134**, 110801, 18 Mar 2025.
- **Status:** Peer-reviewed (experiment).
- **Primary source opened:** https://link.aps.org/doi/10.1103/PhysRevLett.134.110801
- **Key result:** A hard ferromagnet levitated above a superconductor at cryogenic temperature reached an energy resolution **ER = (0.064 ± 0.010) ℏ**, below the usual ER ≳ ℏ bound. The authors project ER < 10⁻³ ℏ and propose an axion-like dark matter search.
- **What it changes here:** *Hardware (witness channels).* The review recommends magnetic witness sensors at the receiver. This shows how far magnetic sensing has gone, although simpler fluxgates are enough for a leakage veto.
- **Caveats:** Cryogenic levitation. It is a magnetometer, not a communication device.

---

## 5. Quantum communication and networking

### 5.1 A metropolitan-scale multiplexed quantum repeater with Bell non-locality
- **Authors:** Tian-Xiang Zhu, Chao Zhang, Zhong-Wen Ou, Xiao Liu, Peng-Jun Liang, Xiao-Min Hu, Yun-Feng Huang, Zong-Quan Zhou, Chuan-Feng Li, Guang-Can Guo
- **Date / venue:** Nature Photonics **20**, 812–817. Published online 7 May 2026. arXiv:2508.17940.
- **Status:** Peer-reviewed (experiment).
- **Primary source opened:** https://arxiv.org/abs/2508.17940. DOI: https://doi.org/10.1038/s41566-026-01911-5
- **Key result:** Heralded entanglement between two solid-state quantum memories over a record **14.5 km**, with Bell-state fidelity **78.6 ± 2.0%** and a CHSH violation by **3.7σ**. This is the first Bell-nonlocality certification in a metropolitan-scale quantum repeater.
- **What it changes here:** *Framing.* This is the state of the art in real long-distance quantum links. It runs over fibre, is heralded, and uses entanglement, which cannot carry a message by itself. It is a useful contrast for the README's "instant" language: real quantum networking is working hard just to beat fibre loss, at or below light speed.
- **Caveats:** Entanglement distribution, not signalling. Fidelity is below 80%.

### 5.2 Long-lived remote ion–ion entanglement for scalable quantum repeaters
- **Authors:** Wen-Zhao Liu, Ya-Bin Zhou, Jiu-Peng Chen, Bin Wang, … (Nature lists more)
- **Date / venue:** Nature **652**, 51–57, 2 Feb 2026. arXiv:2602.08472.
- **Status:** Peer-reviewed (experiment).
- **Primary source opened:** https://arxiv.org/abs/2602.08472. DOI: https://doi.org/10.1038/s41586-026-10177-4
- **Key result:** Memory–memory entanglement between trapped-ion nodes through **10 km** of fibre, surviving longer than the average time needed to establish it. Device-independent QKD distilled **1,917 secret keys from 4.05 × 10⁵ Bell pairs** over 10 km, with a positive key rate over 101 km in the asymptotic limit.
- **What it changes here:** *Framing / roadmap.* It shows what "scalable quantum communication" actually requires: memories that live longer than the entanglement takes to establish, at kilometre scales. The repo's roadmap phases beyond the tabletop test (lunar, interstellar, "civilian rollout") have no basis in this literature.
- **Caveats:** Fibre links. No superluminal element.

### 5.3 Reconfigurable four-photon interference among three nodes on a field-deployed metropolitan fiber network
- **Authors:** Kazi Reaz, Md Mehdi Hassan, Jacob E. Humberd, … Tian Li
- **Date / venue:** arXiv:2509.03701, v4 dated 19 Mar 2026.
- **Status:** Preprint.
- **Primary source opened:** https://arxiv.org/abs/2509.03701
- **Key result:** A field demonstration of polarization-controlled four-photon interference across three distant nodes on deployed metropolitan fibre, under real photon loss, polarization drift and timing uncertainty. The authors explicitly do not claim multipartite entanglement verification.
- **What it changes here:** *Protocol.* Real deployed networks spend their effort on loss, polarization drift and **timing synchronization**. Those are exactly the systematics a spacelike-timing test has to control, which supports v2's independent-clock design.
- **Caveats:** Preprint. A feasibility demonstration.

---

## 6. Quantum sensing and error correction

### 6.1 Quantum-enhanced sensing with 500 photons via Fock-space confocal focusing
- **Authors:** Ziyue Hua, Chuanlong Ma, Yilong Zhou, … (Nature lists more)
- **Date / venue:** Nature **660**, 373–379, published online 25 Nov 2026. arXiv:2602.23254.
- **Status:** Peer-reviewed (experiment).
- **Primary source opened:** https://arxiv.org/abs/2602.23254 and the Semantic Scholar record for DOI https://doi.org/10.1038/s41586-026-11353-2
- **Key result:** In superconducting circuit QED, probe states with mean photon number up to **N = 500** were prepared, with photon-number variance **21.5 ± 1.1 dB** below a coherent state. Displacement sensitivity scaled as N^(−0.416). The arXiv version reports a metrological gain of **19.06 ± 0.13 dB** beyond the standard quantum limit. The Nature abstract record reports **19.20 ± 0.20 dB**.
- **What it changes here:** *Simulation / sensitivity.* Quantum enhancement is real, but it comes from carefully prepared nonclassical states in a cryogenic circuit, and it improves precision by a finite factor. It does not change what can be signalled. The repo's sensitivity discussion should be framed as classical thermal-noise bounds, as v2 does.
- **Caveats:** Cryogenic superconducting platform. The two versions give slightly different gain figures, so quote the version you cite.

### 6.2 Decoherence-resilient distributed quantum sensing beyond the standard quantum limit
- **Authors:** Dong-Hyun Kim, Ilhwan Kim, Yosep Kim, Seongjin Hong, Yong-Su Kim, Kwang Jo Lee, Changhyoup Lee, Hyang-Tag Lim
- **Date / venue:** Phys. Rev. Lett. **137**, 230801, 1 Dec 2026. arXiv:2612.02966.
- **Status:** Peer-reviewed (experiment).
- **Primary source opened:** https://arxiv.org/abs/2612.02966. DOI: https://doi.org/10.1103/phl4-j4gs
- **Key result:** A four-photon GHZ state with local Hadamard operations estimated the average of four phases distributed across four nodes over **7 km of optical fibre** under dephasing. The gain over the standard quantum limit ranged from **1.72 ± 0.29 dB to 3.01 ± 0.17 dB**.
- **What it changes here:** *Framing.* Networked quantum advantage is a few dB of precision in estimating a shared quantity over fibre. It is not message transmission.
- **Caveats:** Photonic phase sensing.

### 6.3 Nanophotonic quantum magnetometry in a spin-dense diamond cavity
- **Authors:** Nicholas J. Sorensen, Elham Zohari, Joshua S. Wildeman, Sigurd Flågan, Vinaya K. Kavatamane, Paul E. Barclay
- **Date / venue:** arXiv:2511.19831, v2 dated 7 Oct 2026.
- **Status:** Preprint.
- **Primary source opened:** https://arxiv.org/abs/2511.19831
- **Key result:** A fibre-coupled diamond whispering-gallery cavity with a dense NV ensemble reached a photon-shot-noise-limited DC sensitivity of **58 nT/√Hz**, the best reported for a nanofabricated cavity magnetometer, at micrometre spatial resolution and room temperature.
- **What it changes here:** *Hardware (witness channels).* A compact room-temperature magnetometer of this class, or a simpler fluxgate, can serve as the magnetic witness channel in the leakage-bounding protocol.
- **Caveats:** Preprint. It is a sensor for local fields.

### 6.4 Improved quantum processor logical error rates via correction and detection
- **Authors:** A. Paetznick, B. Reichardt, M. P. da Silva, C. Ryan-Anderson, … (Quantinuum)
- **Date / venue:** Nature **654**, 349–355, 10 Jun 2026.
- **Status:** Peer-reviewed (experiment).
- **Primary source opened:** PubMed 42271021 (abstract), DOI https://doi.org/10.1038/s41586-026-10628-y
- **Key result:** On a trapped-ion QCCD processor, logical error rates improved by **11× to 800×** over physical-circuit baselines. The work used a 12-qubit code encoding two qubits and a 16-qubit tesseract colour code encoding four qubits, combined with error detection and post-selection.
- **What it changes here:** *Roadmap.* `ROADMAP.md` Phase 1 proposes "two Quantinuum H2 systems" at $2 M for a 100 m link. This paper shows what such processors are actually used for: protecting logical qubits. Nothing in it connects trapped-ion processors to Chern numbers or to a coherence field. The room-temperature YIG plan is the realistic Phase 1.
- **Caveats:** Error-rate improvements partly rely on post-selection, which discards runs.

### 6.5 Quantum error correction assisted axion search in CMOS spin qubit arrays
- **Authors:** Xiangjun Tan, Zhanning Wang
- **Date / venue:** Phys. Rev. D **113**, 116030, 17 Jun 2026. arXiv:2605.17457.
- **Status:** Peer-reviewed (theory).
- **Primary source opened:** https://arxiv.org/abs/2605.17457. DOI: https://doi.org/10.1103/2y5c-x1kz
- **Key result:** A repetition-code QEC scheme combined with logical GHZ entanglement is projected to give "up to order-of-magnitude improvements" in sensitivity to the axion–electron coupling g_ae in CMOS spin-qubit arrays.
- **What it changes here:** *Error correction.* The repo has a whitepaper on error-correction coding, and the review found Hamming(7,4) made BER worse (12.5% → 32.8%). In current research, QEC helps a **sensor** by protecting coherence against a known noise source. It cannot create a signal that is not there, and it cannot repair a badly matched code.
- **Caveats:** Theoretical projections, not a demonstration.

---

## 7. Where recent results weaken the original claims

1. **"θ = 2π𝒞 sets an address."** The dynamical-axion literature (1.1–1.4) treats θ as a material response. A static θ is fixed by symmetry, and only fluctuations δθ(t), driven locally by magnetic dynamics, couple to electromagnetic fields. The measured oscillation is local, at ~44 GHz, in a cryogenic flake. Nothing supports θ acting as a long-range address.
2. **"Axion electrodynamics carries the signal."** Axion polaritons "are physically magnon-polaritons" (1.3). The coupling is ordinary, local magnon–photon hybridization.
3. **"YIG is a 𝒞 = 3 magnon crystal" and "𝒞 ≥ 3".** v2 already shows the toy model gives only ±1. The recent topological-magnon observations (2.1) are edge states in 2D CrI₃. High Chern numbers such as 𝒞 = 3 appear in predicted **electronic** Chern insulators (2.4), not in YIG magnons. `MATERIALS.md` already says YIG has 𝒞 = 0.
4. **"Higher Chern numbers give stronger protection."** Edge-mode decoherence stays sensitive to environmental noise "irrespective of the Chern number" (2.3).
5. **"Room temperature is fine for coherence."** The record YIG magnon lifetimes (>18 µs) were measured at 30 mK (3.4). Room-temperature cavity magnonics is real (3.2) but classical.
6. **"g ≈ 10⁻¹² GeV⁻¹."** Quoting a material coupling in particle-physics units invites a false comparison with axion searches, which now reach about 10⁻¹⁴ GeV⁻¹ near 5.9 GHz (4.2). Define the hypothetical coupling in the v2 leakage-bound units instead.
7. **"Instant communication" and the long-range roadmap.** The best real quantum links (5.1, 5.2) distribute entanglement over 10–15 km of fibre, at or below light speed, and entanglement does not signal. Quantum advantage in networks is a few dB of sensing precision (6.2).
8. **"Classical leakage doesn't care about topology."** No new paper is needed here. v2 already shows that detuning the field to "change topology" suppresses classical leakage by about 25 dB.

---

## 8. Prioritized changes for the overhaul

1. **Put a status box at the top of the README.** Say that this is a speculative thought experiment, that there is no experimental evidence for or against it, and that v2 is the current simulation. Remove "Validated in Simulation (v1.2)", ">99%", "SNR > 70 dB", "proves" and "smoking gun" wherever they remain.
2. **Make the repo consistent with v2 on physics.** Retire θ = 2π𝒞 as an address, and explain that θ is defined mod 2π and that only ∇θ and ∂θ/∂t affect Maxwell's equations. Stop calling YIG a 𝒞 = 3 crystal. Reconcile the README and FAQ with `MATERIALS.md`, which already says YIG has 𝒞 = 0.
3. **Rewrite the MnBi₂Te₄ material story around the 2025 Nature result (1.1).** Present it as a local, cryogenic dynamical-axion measurement at ~44 GHz, and state explicitly that it does not demonstrate communication. Add 1.2 and 1.3 as the follow-up theory.
4. **Replace the GeV⁻¹ coupling with the v2 bound.** Report hypothetical coupling as an upper limit in leakage-equivalent dB or in 2g/κ, and keep particle-physics axion limits (4.1–4.3) in a separate "not the same coupling" note.
5. **Update the protocol to v2's design.** Use the 2×2 frequency × topology design, a dummy load, separate rooms, magnets, power and clocks, blinded random bits, a positive control, witness sensors, and distance and shielding scans as primary tests. Make the ~1 km spacelike timing test the decisive test instead of Earth–Moon.
6. **Rewrite `ROADMAP.md`.** Drop the Quantinuum H2 $2 M Phase 1 and every phase past the kilometre-scale test, or move them to a clearly labelled "speculative vision" section. Give one reconciled budget and one temperature for Phase 1.
7. **Refresh `REFERENCES.md`** with the verified entries above, each marked peer-reviewed or preprint, and add a short "Recent literature (2025–2026)" section that says what each paper does and does not imply.
8. **Update the simulation parameters** with current YIG cavity figures where useful, for example the 1 mm YIG sphere couplings in 3.3, and state the assumed temperature and mode for ringdown and timing.
9. **Move the v1 simulations into a clearly labelled archive folder** with a link to `ERRATA_v1.md`, so the new front page leads with v2.
10. **Keep the philosophy material, but label it as philosophy.** Separate it from the physics and protocol pages, and fix the `docs/Philosophy` / `docs/philosophy` case collision.

---

## Source notes

- Primary pages opened directly: arXiv abstract pages and PDFs (2504.12572, 2606.04341, 2508.17940, 2602.08472, 2509.03701, 2505.22773, 2602.23254, 2612.02966, 2511.19831, 2605.17457), APS pages (10.1103/3zkg-95b3, 10.1103/PhysRevLett.134.111002, 10.1103/fzzl-2dyr, 10.1103/PhysRevLett.134.110801), PubMed records (40240597, 42271021, 41606152, 41183384, 42066075, 41452218), Europe PMC full texts (PMC12216126, PMC12987957), the Research Square preprint of the CrI₃ edge-state paper, and the PDG 2026 axion review PDF.
- For entries marked "Semantic Scholar record", the abstract and bibliographic data came from the Semantic Scholar API for that DOI, because the publisher page could not be read (Nature 503, IOP 403, ACS challenge page). Publication dates and volumes were cross-checked against Crossref.
- No citation or number in this document was taken from memory alone. Where a detail was not found, it is left out.
