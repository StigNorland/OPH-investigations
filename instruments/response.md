# What can a receiver detect?

[All instruments](README.md) · [Source](response.py) · [Saved report](../results/reconstructed/response.json)

## What we measure

A signal can arrive with low probability yet preserve its polarization when it does arrive. We therefore report arrival time, transfer probability and fidelity separately. E033b assumes two equally likely inputs with detection probabilities 0 and 1/120. Their mutual information with the binary readout is about 0.00418 bits. It does not simulate the underlying link.

We also track energy exchange between a screen mode and a light mode, radiation stress and flux, quadrupole decay and static response in small coupled systems. The anchored and mobile cases test whether a disturbance persists when the source can move.

For the eight-spin cube we measure how distinguishable the excited state is from the ground state at one site, using trace distance. We then measure how an applied spin perturbation changes a later readout. These answer different questions.

## What we assume

- The hopping law preserves polarization. We supply the coupling choices and optical metric. The reciprocal energy test keeps a single curl mode.
- Each cube edge contributes exchange once. The transverse field alternates with site parity. Applying Z at site 0 to the ground state prepares the excitation.
- The stationary comparison averages away coherence between different energies while preserving it within groups equal to tolerance 10⁻¹⁰.

## How to read the result

At model time 1 the transient difference is about −0.622 for `drive_1_read_0` and −0.406 for `drive_0_read_1`. The labels put the drive first. The mathematical index order in χᵢⱼ puts the read site first. `stationary_11` measures a separate self-response. None of these tests derives the optical metric or calibrates a gravitational source.

## Run and inspect

From the project root run `python3 run.py response`.

Experiments using this instrument

[E033b](../experiments/OPH/E033b/README.md) · [E034](../experiments/OPH/E034/README.md) · [E035](../experiments/OPH/E035/README.md) · [E036](../experiments/OPH/E036/README.md) · [E037](../experiments/OPH/E037/README.md) · [E038](../experiments/OPH/E038/README.md) · [E039](../experiments/OPH/E039/README.md) · [E040](../experiments/OPH/E040/README.md) · [E041](../experiments/OPH/E041/README.md) · [E042](../experiments/OPH/E042/README.md) · [E043](../experiments/OPH/E043/README.md)

See [independent rotations at the driven site](conventions.md).
