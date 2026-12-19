# When does changing a sign change the experiment?

[All instruments](README.md) · [Source](conventions.py) · [Saved report](../results/followup/diagnostics/conventions.json)

## What we measure

Three similar-looking changes have different physical meanings. We check each independently.

### Cube hopping

We compare the product of hopping signs around each face, the energy spectrum and two response coefficients for the same eight sites. Each cube uses four up spins with a down-spin probe. We recompute the coefficients after changing the links. Changing a site's sign affects two links per adjacent face and leaves the product invariant. The ordinary and π-flux cubes have different face products, so substituting one spectrum into the other calculation is insufficient.

### Reflection on the torus

We invert all three coordinates, including the source and detector, on a periodic 3³ lattice. Sorting each reflected fermion triple contributes a permutation sign. We measure whether reflection squares to identity, reverses the kinetic operator and preserves contact. Holding the probes fixed while reversing only the hop tests a different orientation. This cannot identify the historical program.

### Spin response

We drive one spin with opposite rotations and read the other after evolution. We assume a Pauli generator with X² = I, allowing removal of the finite-angle factor sin(2θ)/(2θ). Comparing three angles against the commutator checks the drive and read labels independently.

## How to read the result

Compare `pi_flux` and `zero_flux` within their own models. `reflection` checks the complete coordinate change. `kicks` distinguishes driving site 1 and reading site 0 from the reverse experiment. The excitation stays at site 0 in both.

## Run and inspect

From the project root run `python3 -m instruments.followup conventions`.

Experiments using this instrument

[E010](../experiments/OPH/E010/README.md) · [E019](../experiments/OPH/E019/README.md) · [E020](../experiments/OPH/E020/README.md) · [E042](../experiments/OPH/E042/README.md) · [E043](../experiments/OPH/E043/README.md) · [E107](../experiments/Bridge/E107/README.md)

Related instruments include [cube](cube.md), [fermions](fermions.md), [response](response.md) and [bridge](bridge.md).
