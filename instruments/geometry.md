# Which records determine area?

[All instruments](README.md) · [Source](geometry.py) · [Saved report](../results/reconstructed/geometry.json)

## What we measure

Can two ways of reading the same carrier give a common gravitational coupling? We count edges crossing a seam and measure the surface of a reconstructed solid. For example, two regions of four vertices each have 10 and 18 crossing edges. A cut counts connections. A hull assigns distances and areas in model units. Those choices need separate justification.

For E007 we strengthen one edge and weaken another. We use the three slowest nonconstant modes of the graph Laplacian as coordinates, normalize each vertex to unit radius and take the convex hull. We multiply its area by the reference-to-current volume ratio raised to the power 2/3. This holds the enclosed volume fixed even as the shape changes.

## What we assume

- The reference carrier is a regular icosahedron with 12 vertices, 30 edges and 20 faces. We use q for the probability of one of two sectors. The two selected edge weights change by opposite amounts, with amplitude θ = 0.12(1 − 2q).
- We supply the sector entropy independently as ln 2 − q ln q − (1 − q) ln(1 − q), in nats. The graph does not determine this formula.
- Separate controls use uniform two-load resampling, alternative sector weights, clocks and charges. The single-site Hubbard comparison holds the state fixed while changing the generator. Its variance bound assumes densities between 1/8 and 7/8.

## How to read the result

Each row of `q_entropy_slope_area_slope_G` contains q, dS/dq, dA/dq and the value of G *required* by stationarity, −(dA/dq)/(4 dS/dq). For q = 1/4, 1/3 and 2/5 the inferred values are approximately 0.000401, 0.000424 and 0.000435 in model units. `second_derivatives` checks sensitivity to the finite-difference step at the symmetric shape.

This rules out a common G for this particular pairing of area and entropy. Which physical records should define area remains open.

## Run and inspect

From the project root run `python3 run.py geometry`.

Experiments using this instrument

[E001](../experiments/OPH/E001/README.md) · [E002](../experiments/OPH/E002/README.md) · [E003](../experiments/OPH/E003/README.md) · [E004](../experiments/OPH/E004/README.md) · [E005](../experiments/OPH/E005/README.md) · [E006](../experiments/OPH/E006/README.md) · [E007](../experiments/OPH/E007/README.md) · [E008](../experiments/OPH/E008/README.md) · [E009](../experiments/OPH/E009/README.md) · [E011](../experiments/OPH/E011/README.md) · [E012](../experiments/OPH/E012/README.md)
