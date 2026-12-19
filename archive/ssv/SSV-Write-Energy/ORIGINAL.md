# Clocks, proper acceleration and the cost of changing a field

Numerical experiment • 12 December 2026 • No physical measurements

## Findings

At 0.6 c in one inertial frame an ideal point clock accumulates 8 seconds per 10 lab seconds in a straight coast or on a forced circular path. The circle can have any chosen nonzero accelerometer reading by adjusting the radius. At equal speed a fourfold rest mass multiplies kinetic energy by four. At equal kinetic energy the heavier clock instead records 9.412 seconds. The clock calculation is independent of the field experiment. See clocks.csv. In the Schwarzschild rows t is normalized at infinity and speed and kinetic energy are measured locally by a stationary observer.

In the field model, loading a new excitation from steady motion at fixed total momentum requires energy. A preloaded excitation can be reversed by an ideal distributed actuator with zero net work and zero net impulse. Reversal changes which way the particle starts to turn after release, with its initial position, velocity and acceleration identical. This is a transient, not a permanent memory or a sustained 1 g turn. The model presupposes a particle mass, has no intrinsic clock variable and contains no independent information channel. It cannot establish the origin of inertia, the nature of gravity, or the existence of a universal write cost.

## Reproduce

Use Python 3.10+ with NumPy and SciPy 1.13 or newer. Run from this directory.

    python clocks.py
    python test_write.py
    python drive.py
    python bench_write.py

The drivers regenerate their CSV files. experiment13.py supplies the original Fourier basis. matched.py constructs the matched pair. The full time traces use the fine grid, with one longer run on a larger domain. All field quantities use simulation units. Only the mechanical test uses SI. The interactive charts are at https://spacetime-curvature-lab.featherymoth4.chatgpt.site/forces.html

## Field equations and energy balance

A particle with m=0.1 moves in two spatial dimensions with initial velocity V=(0.12,0). A Gaussian of width 2 couples the source to a scalar field s with coupling 0.85. Write π=∂s/∂t in the lab. For each Fourier mode k, b and c denote the coefficients of s and π translated to the particle centre. Set D=1+|k|², S=0.85 exp(−2|k|²), d=k·v. The weight w includes the conjugate mode. J acts only on the field.

    b' = c + i d b
    c' = −D b − S + i d c + J
    m v' = Σ w k S Im b
    H = m |v|²/2 + Σ w [(|c|² + D|b|²)/2 + S Re b]
    P = m v + Σ w k Im(conj(c)b)
    H' = Σ w Re(conj(J)c)
    P' = Σ w k Im(conj(J)b)

H and P include both particle and field and H includes the interaction. For J=0 both are conserved. At coasting velocity V define d₀=k·V, b₀=−S/(D−d₀²), c₀=−i d₀ b₀. Completing the square at fixed particle position gives the exact identity

    ΔH − V·ΔP = m |δv|²/2
       + Σ w [|δc + i d₀ δb|² + (D−d₀²)|δb|²]/2.

For |V|<1 every term is nonnegative. Relative to this reference a nontrivial perturbation with ΔP=0 costs positive net energy. At fixed b and v this is simply Σ w |δc|²/2. The conclusion depends on the chosen initial state. At the same energy, +Q and −Q can both be reached from one another. Reflection of y changes the sign of the transverse force history. Reversal changes the initial field rate, hence the slope of the force, while leaving the field shape and initial force unchanged.

## Finite-duration control

drive.csv summarizes a prescribed field input. For a width-3 profile Q with energy 10⁻⁵ and zero net impulse, let b=b₀+h Q with h=T H(u), u=t/T. The load follows H=u³(u−1)(10−35u+28u²)/3. The reversal follows H=u(1−u)−5u²(1−u)². Both H and its first two definite integrals from zero vanish at u=1. Thus the field displacement, particle velocity and particle position at release equal those of unforced coasting. The endpoint slopes are 0 to +1 for loading and +1 to −1 for reversal. Choose on this reference path

    J = h'' Q − 2 i d h' Q + (D − d² − i d') b + S.

The drive is switched off at release. drive.py independently integrates the coupled equations from the initial state using the prescribed waveform translated from its reference path to the evolving position. RK4 with 512 and 1024 steps checks endpoint errors. Simpson quadrature integrates signed power and impulse independently. The net work error in the 1024-step runs is below 3×10⁻¹⁵ in model units. port_*.csv records one-sided endpoint values during forcing.

At T=2 the reversal supplies and returns 1.35283×10⁻⁵ each. At 90% recovery it would draw 1.35283×10⁻⁶ from a supply neglecting other losses. This accounting assumes an ideal common reversible energy bus and excludes actuator construction, support recoil, computation, timing and resetting apparatus. The drive is distributed and prearranged. No instantaneous remote alteration, independent write channel, speed limit on the hardware or minimum duration follows. At T=0.5, 2 and 8 the reversal has zero net work while peak absolute power is 0.00048, 0.00012 and 0.00003 respectively.

## Timing tests

summary.csv contains all control runs. The rate profile is proportional to i k_y exp(−a²|k|²/2)(D−μ), where μ cancels transverse momentum. The twin is an equal-norm reflection of the width-3 pattern in a basis spanning widths 1.5, 3 and 5. It also matches initial probe values and force slope. Unobserved degrees of freedom differ. Turn and speed controls kick the particle alone and release it. A fixed-speed kick supplies impulse with zero net kinetic energy change. The turn angle is specified at release only.

The local error is the root of the mean squared norm across five probes at the centre and ±2 on each axis. Each senses s, π and both spatial derivatives of s smoothed with Gaussian width 0.7, relative to coasting at instantaneous v. This choice of units and probe norm is part of the test. local_10 gives the first sampled time after which the error stays at or below 10% of its initial value for the remainder of the run, with at least ten time units left. Blank cells mean unresolved. Samples are 0.1 apart. The peak time is interpolated from the full solver steps. Local relaxation by dispersion leaves the global energy in the system.

At energy 10⁻⁵ the 10% times for widths 1.5, 3 and 5 are 16.3, 53.4 and 192.2, the last using the extended run. The matched twin takes 49.3. At 5% the reference and twin take 75.5 and 64.4. These times are operational measures of a response after release, separate from the externally selected write duration. They do not establish a fundamental delay.

The two standard periodic grids use (side, cutoff, time step) of (136,3,0.05) and (160,3.6,0.025) through time 96. The longer run uses (324,2.6,0.05) through 260. Finite windows and eventual recurrence limit interpretation. In the standard runs the 10% crossing times for the matched pair agree across grids at the sampling resolution. Inspect energy_drift and momentum_drift for absolute conservation errors. The final trace column is the positive field mismatch in the instantaneous moving frame, distinct from lab energy.

## Physical test plan

Use a transverse 100 g puck and a 500 g frame coupled by a 4 N/m spring. Anchor the frame with a 16 N/m spring. Nominal viscous drag coefficients are 0.005 and 0.25 N s/m respectively. The frame alone is driven. Fit these constants from independent calibration trials, including any dry friction and actuator delay. All predictions in bench.csv are for the nominal linear apparatus.

    m x'' = k(y−x) − d x'
    M y'' = −k(y−x) − K y − c y' + J

1. Record both positions and frame force on a common time base at 2 kHz or faster. Zero the sensors and measure the unforced drift. Estimate velocity with a documented filter and check its phase delay.
2. For loading, start centered and motionless. For reversal, prepare the frame crossing centre at +20 mm/s while the puck is centered and motionless. Measure the preloading work separately. The simulated load endpoint is a valid starting state for the reversal.
3. Apply the modeled frame waveform for 100, 200 or 400 ms after recalculating it for the fitted apparatus. The CSVs are predictions, not raw actuator commands. Duplicate timestamps mark the one-sided values at switch-off. Verify the release state before comparing traces. Log all deviations.
4. Randomize the order and mirror the signs. Include zero-drive, disconnected and matched release controls. Run at least ten repeats per condition as a pilot. Measure signed power J y', integrate both signs separately, measure actual supply energy, and compare net work with ΔH plus integrated viscous losses. Report uncertainty from repeat scatter, alignment and calibration. Use the pilot variance to plan a separate replication.
5. Primary motion outcome is the difference in puck positions 200 ms after switch-off. Predicted separation is 1.763 mm. At a 200 ms write duration the reversal predicts 2.757 µJ net mechanical work despite unchanged endpoint energy. A 90% recovery scenario requires 16.23 µJ excluding electronics. A lack of regeneration can raise that cost sharply. Reversing the frame does not erase the energy spent preparing it.

A successful test demonstrates ordinary elastic momentum transfer. A fundamental screen hypothesis needs a distinct quantitative prediction after accounting for the complete mechanical state, apparatus and measurement uncertainties.

## Ideal clock references

University of Rhode Island, Relativity II, equations 26 and 33–36, https://phys.uri.edu/gerhard/PHY331/lln25.pdf#page=8

Einstein Online, Weightlessness, https://www.einstein-online.info/en/explandict/weightlessness/
