# What does a local clock register?

[All instruments](README.md) · [Source](native.py) · [Saved report](../results/reconstructed/native.json)

## What we measure

- **Transport.** For each of the 132 ordered pairs of distinct icosahedral vertices we count time in receiver updates. We sum over intervening transitions before each receiver tick. Compare first arrivals across the three distance shells and compare classical quadrupole decay with coherent transport.
- **Contact.** We measure distinguishability of probe states and the volume remaining in the probe's Bloch sphere. Volume loss detects an effect that a prescribed unitary potential alone cannot produce.
- **Interval Echo.** We test how nine blank load states map into 90 memory states, whether the generator preserves the required classes, and which writes are possible. We compare isolated one-load propagation at time 2 across all 125 perfect matchings.

## What we assume

The coherent transport uses square roots of transition probabilities and a register swap. The contact model couples two qubits through −g P⊗P with transverse terms −(X₁ + X₂)/2 and g equal to 32 or 33. Either source X eigenstate fits the E051 trace-distance comparison with a mixed probe. E052 uses the occupied P state.

We deliberately prepare the E073 clock in a memory sector antisymmetric under coin exchange, with energies 32 and 33. A successful oscillation does not demonstrate that an ordinary write prepares that clock.

## How to read the result

Read `first_arrival` in receiver ticks. Use `contact_columns` to interpret both couplings. In `matching_scan`, twenty unordered pairs round to 47.39% total variation. The displayed example was selected after the scan. It cannot identify the historical pair. These tests describe isolated sectors of an earlier model.

## Run and inspect

From the project root run `python3 run.py native`.

Experiments using this instrument

[E049](../experiments/OPH/E049/README.md) · [E050](../experiments/OPH/E050/README.md) · [E051](../experiments/OPH/E051/README.md) · [E052](../experiments/OPH/E052/README.md) · [E054](../experiments/OPH/E054/README.md) · [E072](../experiments/OPH/E072/README.md) · [E073](../experiments/OPH/E073/README.md) · [E073a](../experiments/OPH/E073a/README.md) · [E073b](../experiments/OPH/E073b/README.md) · [E074](../experiments/OPH/E074/README.md)
