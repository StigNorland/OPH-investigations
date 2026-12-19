# Which constraints allow waves?

[All instruments](README.md) · [Source](waves.py) · [Saved report](../results/reconstructed/waves.json)

## What we measure

These are separate small models. Read each experiment as a test of what follows from one set of rules. In particular, the model used to count tensor modes differs from the model used to time a signal.

| Question | Measurement | Input we choose |
|---|---|---|
| Can a wave preserve the constraints? | Edge and face mode counts, divergence, trace and oscillation frequencies | Discrete curl operators, a tensor divergence on 12 sites and a compatible coordinate displacement |
| Which kinetic law survives? | Rank and singular values after imposing gauge and divergence conditions | A family of five covariant terms with two derivatives |
| Does an update remain stable? | Relaxation roots, delayed growth, dispersion and momentum drift | Damping, delay, lattice spacing and update rule |
| Must different channels agree? | Speed splitting, locking, angular moments and effective inertia | Coupling of two fields, an assumed dispersion and 12 directional ports |

## What we assume in the two key comparisons

**E058.** A symmetric spatial tensor has six components. For propagation along z, the three divergence conditions leave three. Adding the vacuum scalar equation gives rank four in total, leaving two. We impose the scalar equation. Counting the surviving modes cannot explain why a screen would enforce entropy stationarity.

**E071.** We choose seed 71, unbiased signs in independent unit patches and exponential waiting times. Different channels share the switches in a patch. We estimate speeds from 512 crossings, then use 160 blocks of 32 for the tensor travel-time spread and coherence. The original seed and estimator are unknown.

## How to read the result

`tensor` describes the finite graph. `telegraph_rate_s_v_t_sd_coherence` lists switch rate, three effective speeds, population standard deviation and squared phase coherence. `floquet` concerns a separate, periodic switch. Four stable periods do not guarantee stability everywhere. E047 uses an illustrative gradient whose original reported norm remains unverified.

## Run and inspect

From the project root run `python3 run.py waves`.

Experiments using this instrument

[E044](../experiments/OPH/E044/README.md) · [E045](../experiments/OPH/E045/README.md) · [E046](../experiments/OPH/E046/README.md) · [E047](../experiments/OPH/E047/README.md) · [E048](../experiments/OPH/E048/README.md) · [E053](../experiments/OPH/E053/README.md) · [E054](../experiments/OPH/E054/README.md) · [E055](../experiments/OPH/E055/README.md) · [E056](../experiments/OPH/E056/README.md) · [E057](../experiments/OPH/E057/README.md) · [E058](../experiments/OPH/E058/README.md) · [E059](../experiments/OPH/E059/README.md) · [E060](../experiments/OPH/E060/README.md) · [E061](../experiments/OPH/E061/README.md) · [E062](../experiments/OPH/E062/README.md) · [E063](../experiments/OPH/E063/README.md) · [E064](../experiments/OPH/E064/README.md) · [E065](../experiments/OPH/E065/README.md) · [E066](../experiments/OPH/E066/README.md) · [E067](../experiments/OPH/E067/README.md) · [E068](../experiments/OPH/E068/README.md) · [E069](../experiments/OPH/E069/README.md) · [E070](../experiments/OPH/E070/README.md) · [E071A](../experiments/OPH/E071A/README.md) · [E071B](../experiments/OPH/E071B/README.md) · [E071C](../experiments/OPH/E071C/README.md)

Compare [analytic crossing statistics](telegraph.md) and [local Interval Echo tests](native.md).
