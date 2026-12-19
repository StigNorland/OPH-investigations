# SSV–OPH Experiment 14 | Turn angle, internal motion and field settling

## Question and result

Does the adjustment following a larger turn take longer when judged by a fixed *fraction* of the initial field mismatch? Does the time come from different parts moving differently?

In the constant-speed, equal-duration family tested, local field settling took 54, 85.5 and 137 model time units following 10°, 30° and 60° changes of heading. The two-lobe source was steered by sharing the impulse equally across its ends. A fixed-attitude control that enforced identical end velocities gave 53.5, 85.5 and 137. Relative end motion is therefore unnecessary for this trend in this model. Applying the entire impulse to one end produced continuing rotation. None of these runs reached the translating-field criterion in the initial 130-unit window. The 30° end-push run was extended to 280 units and still had 69% of its release mismatch at the end. It turned a further 241° in body orientation after the external steering stopped.

## Model and units

The field is the same undamped 2-D scalar field used in Experiment 13, with intrinsic frequency and wave speed both 1. Position and time are in simulation units. The body has two equal masses (0.05 each), separated initially by 8, connected by an undamped central spring of stiffness 0.016. Each mass sources and samples the same field through a normalized 2-D Gaussian of standard deviation 2. The individual field coupling is 0.425 (total 0.85). The spring's natural length is chosen to balance the force between the two traveling source profiles at the initial separation in the axial baseline preparation. Bisection controls constrain attitude and separation, including any initial off-axis force. The equations are

    ∂²s/∂t² + (1−∇²)s = −g Σᵢ ρ(x−Rᵢ)
    m R̈ᵢ = F_spring,ᵢ − g∫ρ(x−Rᵢ)∇s d²x + F_ext,ᵢ.

This is a lumped two-part mechanical model with an ordinary spring. Only the simulated field has a local wave propagation law. The spring does not resolve propagation of stress through the interior of a real rod.

Before steering, both ends travel along the long axis at 0.12, with the exact steady traveling field already present. During steering their center of mass follows the prescribed velocity, using a smooth heading θ(t)=A[10z³−15z⁴+6z⁵], z=clip(t/T,0,1), T=5 in the principal series. The speeds and durations of those turns are identical; their angular rates differ. Divide the necessary external impulse equally or give all of it to the initially trailing end. After steering, both ends evolve freely with field backreaction in the primary experiments. In separate parallel-motion controls, ideal constraints suppress relative motion while allowing the center to evolve freely after release. No phenomenological relaxation time or damping law is supplied.

## Measurement

At ten probes moving with the ends (each end center plus four offsets at distance 2), sample field value, lab-frame time derivative, and both components of its gradient, smoothed on scale 0.7. The reference is the steady field that the current shape would carry if both ends translated at the current center-of-mass velocity. This removes simple translation and orientation differences from the comparison. Define D as the square root of the sum of squared differences in these four quantities, averaged over the ten probes in model units. D is a local diagnostic. Waves outside the probe region can continue to carry energy.

Time zero in the CSV traces is steering release. Settling time is the first post-release sample after which D stays at or below 5% of D(0) through the observation window, with at least 10 time units of observations remaining. Samples are 0.5 units apart. A blank time in the JSON means the criterion was not established in that window. It is not a claim of infinite settling time. A zero-angle control has essentially zero mismatch and has no defined normalized time.

| Turn | Mismatch at release, equal push | Time to 10% | Time to 5% | Time to 5% with relative motion suppressed |
|---|---:|---:|---:|---:|
| 10° | 0.00001630 | 35 | 54 | 53.5 |
| 30° | 0.00004931 | 48.5 | 85.5 | 85.5 |
| 60° | 0.00010125 | 73.5 | 137 | 137 |

The main extended equal-push trajectories span 280 units after release and the constrained family spans 230. Small residual motions persist. None of the three freely evolving equal-push runs met the stricter 2% sustained criterion in the 280-unit window. The 5% values describe this specified settling criterion rather than unique microscopic times. The one-end runs were still rotating at 130 units, with changes of body orientation of approximately 39°, 112° and 192° since release for the three respective cases.

## Geometry, steering duration and length checks

- Both ends constrained to translate together, with entry/exit headings set to −A/2 and +A/2 relative to the axis. This makes the net velocity change perpendicular to the body for all angles. The 5% times were 50.5, 73.5 and 124. Dependence on angle in this family survives, while the numerical times change.
- With those same initial and final velocities, interpolate the velocity vector on a straight line in velocity space using the same smooth timing. The speed now dips during steering. The corresponding times were 48, 64 and 112. This directly tests how the path between the same endpoint velocities matters.
- Equal push, 30°, initial separations 4, 8 and 12: 5% times in the 130-unit window were 66.5, 85.5 and 86.5. There is no simple proportionality to length in these cases.
- An additional series kept mean turn rate fixed at 4° per time unit, using durations 2.5, 7.5 and 15. The release mismatch for the slow 60° distributed turn was about 54 times smaller than in the 5-unit 60° run. Only the 10° case met the 5% criterion within 130. The denominator in a percentage criterion can become very small for a maneuver leaving little residual disturbance. Absolute mismatches are included in the JSON and CSVs.
- Perfectly straight coasting produced local mismatch at numerical roundoff. Box, cutoff and step were jointly refined. For the extended 60° distributed run, increasing box side 256 to 336 and cutoff 2.5 to 2.8, while changing step 0.125 to 0.1, gave the same measured time of 137. For baseline 130-unit checks, refinement from step 0.125 to 0.0625 reduced free-evolution energy and total-momentum drift approximately fourfold. The refined 60° end run had maximum absolute energy drift 8.3×10⁻⁸ and total momentum drift 2.2×10⁻⁸.

## Interpretation and limits

The experiment measures the decay of the mismatch near the moving body, not arrival of the first disturbance, a clock's proper time, a propagation speed that depends on turn angle, or a microscopic delay law. The dynamical field can ring and radiate. A rotating body continues to drive it after the steering impulse ends. A field suited to rotating motion could be a different reference state and was not used here. The percent threshold, source profile and field dispersion all belong to this model. No universal relation between angle and update time has been derived.

## Reproduction

Python 3 with NumPy and Matplotlib. From this directory run the following in order:

    python run.py
    python controls.py
    python geometry.py
    python chord.py
    python plot.py

The scripts use independent numerical cases in a process pool. The main and follow-up JSON files provide timings, release and final mismatch, motions and conservation diagnostics. The CSV files record raw trajectories. The figure shows the normalized mismatch and sustained post-release rotation.
