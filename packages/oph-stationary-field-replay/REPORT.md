# An exterior clock in the presence of a stationary OPH excitation

**20 November 2026.** One localized excitation and one independent clock can coexist indefinitely in an exact state of the published OPH law. In the preparation tested, every readable exterior clock hand advances at the source-free rate. Allowing contact in a second preparation produces capture and disturbs the source. The experiment establishes a controlled reference case for a gravitational-field search. It measures neither free fall nor tidal curvature.

## The question and the source

Does the presence of a stationary, spatially localized OPH excitation necessarily change the relative rates of clocks elsewhere in the same state? The test uses the one- and two-constituent update, contact coin, capture rule and four-aperture clock readout at revision `3db6e6d74416c26ca0f2e1be4bb3da2f6ad9d5fa`. The clock uses the published mobile-band preparation and private-order readout. The particular stationary source and clock wave are preparations chosen for this experiment. No lapse, gravitational coupling or distance-dependent coefficient enters the update. [OPH executable specification](https://github.com/FloatingPragma/observer-patch-holography/blob/3db6e6d74416c26ca0f2e1be4bb3da2f6ad9d5fa/simulator/SPEC.md)

Constituent A occupies a signed four-edge loop spanning two spatial addresses along z and two positions of OPH's private register. Its probability distribution is stationary under the literal update. This is a **single-constituent flat-band excitation**. Its coupling to gravitational stress and its calibrated rest mass are unknown. Constituent B occupies two private orders on a spatial standing wave. The source and the clock are prepared throughout the same periodic carrier from the outset. Opposite transverse momenta give the clock a node along the source axis. The clock is one extended coherent object with local readouts. Each hand is inferred from ensemble probabilities, without detector counting noise or separate material clocks installed at each site.

## Exact prediction

Let A denote the source amplitude. Its slot sum vanishes at each occupied address and the two ends of each occupied edge have equal amplitudes. The coin thus multiplies A by −1 and routing fixes its profile. Consequently the one-step walk gives UA = −A.

For each private order of the clock, take the four momenta (±k, ±k, 0, q) with coefficient equal to the product of the transverse signs. The four energies coincide. In the published mobile-band eigenvector each slot depends on at most one of the two transverse signs, up to a common normalization and phase. At x=y=0 the other sign therefore cancels the amplitude of that slot. The entire clock vanishes on this axis at every step, including at both source sites.

The product state consequently has zero coincident amplitude. The capture vertex is inactive, and the two-body contact update agrees with independent one-body evolution on this state. This proves equality of the entire exterior clock state with its source-free counterpart, including the local phase increment. It holds beyond the 64 steps checked numerically and is independent of travel time from the source. A nonzero source term in a global constraint built into the executable update could have invalidated this reasoning. No such term operates in this history. [Update implementation](https://github.com/FloatingPragma/observer-patch-holography/blob/3db6e6d74416c26ca0f2e1be4bb3da2f6ad9d5fa/simulator/law.py) · [Clock preparation and readout](https://github.com/FloatingPragma/observer-patch-holography/blob/3db6e6d74416c26ca0f2e1be4bb3da2f6ad9d5fa/simulator/spectral.py)

## Measurements and controls

The primary comparison uses the same carrier and private orders 1 and 2 in each source-present and source-free comparison. The reported error is the maximum over 64 increments and all sites above the frozen clock-contrast threshold. Distances in the replay are periodic carrier distances to the nearer occupied spatial address. Changing the transverse carrier size changes the wavelength and thus the unperturbed tick rate. The source effect is a **within-carrier** comparison.

| Spatial carrier, 8 private positions per address | Readable sites | Clock rate, rad/update | Largest absolute difference from vacuum, rad/update |
|---|---:|---:|---:|
| 8 × 8 × 4 | 240 | 0.24724319 | 2.50 × 10⁻¹⁵ |
| 12 × 12 × 4 | 560 | 0.28297769 | 4.05 × 10⁻¹⁵ |
| 16 × 16 × 4 | 944 | 0.30228123 | 3.83 × 10⁻¹⁵ |

The exact product reduction made the larger runs feasible. A separate literal two-constituent run on a 4 × 4 × 2 carrier with eight private positions checked the reduction for four steps. Capture amplitude vanished and the largest state-vector discrepancy was 4.0 × 10⁻¹⁶. On the main carriers the largest single-constituent discrepancy between literal and spectral evolution was 6.3 × 10⁻¹⁵ or less.

- **Clock sensitivity.** Changing the private orders to 0 and 1 changed the measured rates to 0.12757445, 0.16783914 and 0.19947647 rad/update. This verifies sensitivity to a genuine change of tick rate. The hand uses four private-position probabilities, and its increment is independent of its initial local phase.
- **Contact sensitivity.** On the small carrier a spatially uniform clock with the original private orders overlapped the same source. One step of capture, contact and routing produced capture probability 5.9270 × 10⁻⁵. The source-state fidelity fell from 1 to 0.987641 after tracing out the clock and marker. The source's spatial probability distribution changed by 2.5348 × 10⁻⁴ in total variation. This control changes the incident clock's spatial preparation, so its rate is not a matched estimate of gravitational dilation. Its purpose is to check the contact channel and source stationarity.

## Interpretation for OPH gravity

The present update admits an exterior clock that is exactly insensitive to this stationary excitation. A claim that every localized excitation necessarily produces redshift in every native clock would have to account for that state. The null was predicted by the node and the local interaction rule. Numerical precision here measures implementation agreement, not an experimental upper bound on Newton's constant. No conclusion about a Schwarzschild profile, a many-body equilibrium, an independent geometry sector, or an independently calibrated massive source follows.

The overlapping control identifies a concrete next test. Find an interacting stationary source state of the same law, verify that its spatial density remains stationary with the readout present, and compare two independently prepared clock probes against it. A source-dependent profile that survives those checks would give a potential against which to predict free fall, tidal separation and optical propagation. If the intended source is OPH's **bound pair**, it already uses both matter constituents in the published update. An independent matter clock would require a joint sector with at least one additional constituent and a specified update there. Simply taking a tensor product with a free probe would assume the answer.

## Replay

The companion ZIP contains the frozen protocol, its SHA-256 digest, the complete measurement program, numerical results, upstream software and license. Tested with Python 3.12.3 and NumPy 2.4.6. From the extracted folder run `OPENBLAS_NUM_THREADS=1 python run.py`. The program checks the predeclared tolerances before exiting. The upstream Git blob IDs are f18e3af9b9bed0d04e379a6c3e1945edb9a0c1e3 for law.py and b94cb38e3af227b979c96145b01d4a330148cef7 for spectral.py. The frozen protocol hash is 9c7f801d1af9ce8261f21b7fcc9dff75c0772ce9a228d76b63d52c76ecb52753.
