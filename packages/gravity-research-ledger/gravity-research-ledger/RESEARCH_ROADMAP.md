# Research roadmap — stop gate before DM-33

No new numbered research experiment until the record is sufficiently consolidated. The following sequence is a proposed ordered plan (not a replacement for the existing SSV H35–39 queue). Preserve failures and evidence gaps.

## Stage 0 — Complete and audit the record

1. Import this snapshot into the existing private `screen-medium-foundations` knowledge graph after access is restored; choose directory and merge policy with the user. Do not replace existing notes. Use source IDs and original paths.
2. Recover the original October gravity notebooks/scripts, stateful-history notes, SSV-G1–39, and screen-to-EM protocol. Map numbering branches and independently verify which experiments were executed. Recover SSV-G16/17 and DM-32 first.
3. Recover OPH 44–50 full messages, models and evidence, separate OPH time/energy series, and subsequent OPH-G22 three-body branch including red-team fixes. Locate original raw code and source commits.
4. Audit the public SVT issue history, especially closure/failure inventory #161, mutual-radiation falsification #119, TT sector #166, and present pilot #223. Reconcile with newer research; do not discard earlier failures.
5. Verify mathematical derivations, numerical normalization, parameter choices and boundary/size limits. Add source and executable evidence to every registry entry relied on. Record corrections using new revision links.

## Stage 1 — Retain DM-33 as next experiment

DM-33a: **Physical visibility of the composite modes.** Reproduce DM-32 in the original model first. Calculate full tangent-space Hessians for isolated, separated, adjacent and larger configurations. Remove exact symmetry modes using a known generator basis, test numerical rank tolerances, convergence, boundaries and mobility. Identify a physically justified energy–momentum probe. Compute spectral weights and the integrated weighted measure; compare gapped, conventional and d_s=1 candidates. Distinguish exponential suppression from robust power law. If the probe is missing, report only abstract-probe controls. Falsify if apparent soft modes decouple or are symmetry/pinning artifacts.

DM-33b: **Integrate the ordinary tensor benchmark.** Recover OPH-44–46 action and constraints. Construct a reciprocal coupling to the internal composite coordinates with a single stress–energy definition and effective metric. Enforce gauge and constraint identities, test both TT polarizations, scalar and vector constraint responses, positivity and signal propagation. No added fundamental field unless justified as internal screen coordinate. Stop if a consistent coupling cannot be constructed.

DM-33c: **Static and retarded response.** Derive the physical-source Schur complement, determine actual infrared behaviour and normalization in multiple geometries. Verify finite-size/cosmological cutoffs, ultraviolet recovery of Newton/GR with absolute-acceleration bounds, and metric response to light and stationary matter. Test smooth vs granular systems and arbitrary regrouping.

## Stage 2 — Only after a common model exists

4. Derive baryonic mass scaling, calibrate at most physically justified universal constants, blind predictions for RAR/BTFR and diffuse/compact galaxies. No galaxy-specific switch or arbitrary hierarchy.
5. Test closed-screen redistributions, metastability, formation and mobility in 3D. Simulate collisions with energy accounting, lensing and baryon redistribution; compare cluster offsets and ordinary GR with astrophysical dark matter. Distinguish transient lags from persistent states.
6. Check cosmology/structure formation, CMB and lensing; ordinary GR limits and observational constraints must be satisfied before claiming an alternative gravity theory.
7. **Deferred:** common origin of inertia and gravity. Do not restart inertia derivation prematurely.

## Future experiment record template

- Stable unique ID, original branch/number, date, source links and revision.
- Hypothesis and pre-registered success/failure criterion.
- Physical layer and model, variables, units, action/equations, constraints, explicit assumptions.
- Controls, initial/boundary conditions, parameters, random seeds, resolution, solver and tolerances.
- Code commit/path; input and output hashes; environment; executable reproduction command.
- Results, uncertainty, numerical convergence, negative findings, derivation/proof details.
- Evidence tag and outcome status separately; distinguish model-conditional result from physical claim.
- Compatibility with earlier experiments, limitations, dependencies, next test and stop condition.
