# Shared instruments

[Project](../README.md) · [Experiments](../experiments/README.md) · [Run instructions](../docs/RUNNING.md) · [Methods](../docs/METHODS.md)

Choose an **instrument name** for its measurement method, assumptions, limits, saved results and experiments. Choose **code** for the implementation. Each guide lives beside the source file with the same name.

An experiment asks a question. Several experiments can use the same instrument. For example, [E007](../experiments/OPH/E007/README.md) asks whether the gravitational coupling stays constant. [Geometry](geometry.md) explains how we define area and hold volume fixed.

Values use model units unless the guide says otherwise. A passed check means the expected comparison held. It can also mean that we reproduced a failure of the proposed model.

## OPH · Geometry and matter

| Guide and source | What we measure | Main assumption or choice |
|---|---|---|
| [geometry](geometry.md) · [code](geometry.py) | Counts cut edges and compares area and entropy changes at fixed volume. | We choose a graph embedding and a separate entropy rule. |
| [cube](cube.md) · [code](cube.py) | Measures excitation spreading, spectral moments and memory on eight sites. | Signed hopping gives π flux. The reference state fills the lower band. |
| [fermions](fermions.md) · [code](fermions.py) | Measures localization, exchange and the error of a reduced contact calculation. | Open boxes test one particle. A periodic 3³ lattice tests three. |
| [continuum](continuum.md) · [code](continuum.py) | Measures channel detuning and the response of a fixed packet near threshold. | We choose the valley symmetries, contact tuning and incoming packet. |

## OPH · Signals, clocks and constraints

| Guide and source | What we measure | Main assumption or choice |
|---|---|---|
| [response](response.md) · [code](response.py) | Measures information, light transfer and the response of a neighboring spin. | The optical couplings, metric and spin preparation are supplied. |
| [waves](waves.md) · [code](waves.py) | Counts propagating modes and tests stability, speed and coherence. | Each example specifies its own evolution and allowed constraints. |
| [native](native.md) · [code](native.py) | Times arrivals and tests contact effects, memory writes and clock preparation. | We use historical local laws, selected source states and a receiver clock. |

## Bridge, dark matter and SSV

| Guide and source | What we measure | Main assumption or choice |
|---|---|---|
| [bridge](bridge.md) · [code](bridge.py) | Compares mass, clock rates, light speeds and bound-pair dispersion. | We supply the strain law, clock models and one-dimensional hopping. |
| [scaling](scaling.md) · [code](scaling.py) | Tests force scaling, exterior energy, stability and spectral slopes. | We prescribe source shapes, kernels and boundary behavior in model units. |
| [collisions](collisions.md) · [code](collisions.py) | Tracks charge, energy and a possible remnant in one and three dimensions. | The incoming pulses and the 3D gravity prescription are reconstructions. |
| [structure](structure.md) · [code](structure.py) | Tests local energy flow, defect stability, mobility and tensor modes. | Each example fixes its lattice, boundary conditions and allowed motion. |

## Independent follow-up checks

| Guide and source | What we measure | Main assumption or choice |
|---|---|---|
| [equilibrium](equilibrium.md) · [code](equilibrium.py) | Measures restoring-force precision, stationary mass and frozen-field drift. | We test rounding intervals and even, normalized stationary profiles. |
| [conventions](conventions.md) · [code](conventions.py) | Compares cube spectra, mirrored hopping and reversed spin probes. | We control which coordinates, states and detector labels change together. |
| [telegraph](telegraph.md) · [code](telegraph.py) | Computes crossing-time statistics and checks periodic instability. | Independent patches start with equal odds and switch at a fixed rate. |
| [remnants](remnants.md) · [code](remnants.py) | Measures localized charge and rest energy across resolutions and window sizes. | We select both signs afresh at each time in the left half of a periodic line. |
| [charge_line](charge_line.md) · [code](charge_line.cpp) | Outputs successive complex field snapshots for the E219 driver. | A uniform periodic line evolves by centered leapfrog without gravity. |

## Running archived work and follow-ups

| Guide and source | What we measure | Main assumption or choice |
|---|---|---|
| [followup](followup.md) · [code](followup.py) | Runs four diagnostic suites and records their checks and inputs. | The baseline comparisons stay fixed. Each diagnostic adds its own controls. |
| [replay](replay.md) · [code](replay.py) | Compares new output with the archive for 17 named cases. | Each case retains its original inputs or documents a specific repair. |

## Quick start

From the repository root, try a geometry calculation, replay a clock experiment or check a switching model.

```sh
python3 run.py geometry
python3 run.py clock
python3 -m instruments.followup telegraph
```

The runner prints the path to fresh results under `.scratch/`. For the original records see the [saved runs](../results/README.md). For the historical source inventory see the [instrument audit](../docs/INSTRUMENTS.md).

[`__init__.py`](__init__.py) marks the Python package and performs no measurements.
