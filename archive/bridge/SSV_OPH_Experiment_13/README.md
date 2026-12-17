# SSV–OPH Experiment 13 | Does recent steering history affect the sideways force?

## Result

At the midpoint of an identical constant-speed turn, the sideways field force was 87.46% larger in magnitude for a source that had made an earlier maneuver. A matched run with the earlier maneuver followed by straight coasting accounted for 99.96% of this midpoint difference. Subtracting that residual left a difference of 0.034% of the ordinary turn reaction. These percentages refer to one specified trajectory and time. The simulation demonstrates an internal field state that can affect the subsequent force. Most of this particular effect is a residual oscillation. Inferring a change of mass directly from the raw force would be misleading.

## Physical model

This is a two-dimensional driven-source extension of the classical elastic sector of Experiment 12. Replace the two Hubbard particles by a rigid normalized Gaussian source of standard deviation 2 in each Cartesian coordinate. Prescribe its center R(t) to match its kinematics between preparations. The sourced field obeys

    ∂²s/∂u² + (1−∇²)s = −g ρ(x−R),       g=0.85.
    F_field on source = −g ∫ρ(x−R)∇s(x,u) d²x.

Lengths are in site units. Time u is in inverse zero-wave-number field-frequency units (u=τ/√250 for the scaled field coefficients used in Experiment 12). The continuum limiting propagation speed is 1 in these units. The coasting speed is 0.12. The source interacts through the same g sρ energy as in Experiment 12, but its profile, dimension and motion are now prescribed. The numbers are uncalibrated model quantities. The field equation includes its own inertia and elastic restoring force. There is no explicit time delay, stored velocity, damping or friction coefficient. An external steering agent balances the calculated forces to enforce each prescribed path.

The field dispersion is ω²=1+|k|². With ρ̂=exp(−2|k|²), constant velocity V has exact comoving Fourier amplitude b_k=−gρ̂/[1+|k|²−(k·V)²]; its lab-frame time derivative in comoving coordinates is c_k=−i(k·V)b_k. Initialize with that traveling field so ordinary steady motion has no startup transient. This initial condition has zero net field reaction and nonzero field momentum along the motion. For the isotropic continuum, the small transverse added-mass coefficient is |P_field|/|V| (a small turn rotates the steady field momentum). It evaluates to 0.00091702188 in the present units. This coefficient only describes the field contribution; a bare source mass is unnecessary for calculating the force on a constrained trajectory.

## Histories and controls

The standard turn lasts T=5. Heading increases monotonically from 0 to 0.35 rad by θ=0.35 z³(10−15z+6z²), z=clip(u/T,0,1). Its speed is constant. During −3.5<u<0 the alternate preparation also steers with heading 0.30 sin⁴[π(1+u/3.5)]. It returns to the original heading before the standard turn. Because the medium is homogeneous, translate the incoming paths to make their positions coincide at u=0. Position, velocity and acceleration then agree throughout the shared path (maximum recorded kinematic discrepancy below 5×10⁻¹⁵). Two companion runs omit the standard turn, allowing each preparation to continue straight. At the comparison time u=2.5 all forces used in the subtraction are projected onto the same unit normal of the standard turn.

| Midturn quantity | Refined result |
|---|---:|
| Speed, both histories | 0.12 |
| Normal acceleration, both histories | 0.01575 |
| Normal force, straight approach then turn | −1.412195×10⁻⁵ |
| Normal force, prior maneuver then turn | −2.647304×10⁻⁵ |
| Difference | −1.235109×10⁻⁵ |
| Difference between controls continuing straight, on the same normal | −1.234636×10⁻⁵ |
| Difference remaining after subtracting controls | −4.735×10⁻⁹ |

The control follows a different trajectory after zero by design, so the subtraction measures how strongly the effects of the two maneuvers interact under this protocol. It does not uniquely partition the field into attached and outgoing modes.

## Adiabatic and fixed-delay checks

For longer turns (T=16, 32, 64), the relative RMS discrepancy between the computed normal force and −m_added a_normal over the whole turn was 10.57%, 2.23%, and 0.495%, respectively (norm of discrepancy divided by norm of predicted force). Prepared steady coasting alone shows zero reaction.

The trial law F_y=−κ[v_y(u)−v_y(u−τ)] with κ>0 and fixed τ≥0 predicts F_y≤0 for a monotone increase in v_y followed by a constant v_y. In the straight-approach turn the field produced F_y=+2.0542×10⁻⁵ at u=6.525, after turning stopped at u=5. The field can temporarily return transverse momentum to the source. This excludes that particular single-delay trial law for the simulated field. It leaves open more general history-dependent laws. The field's intrinsic inertia was supplied and the source trajectory enforced, so this experiment neither derives fundamental inertia nor measures a physical screen update time.

## Numerical method and verification

Periodic spectral approximation in two dimensions. Evolve the independent Fourier oscillators exactly on successive straight path segments evaluated at the midpoint heading. The complex comoving amplitudes retain phase information from all earlier segments. The coarse run used box side 80, wave-number cutoff 2.8 and step 0.025. Refinement used side 120, cutoff 3.4 and step 0.0125. The midpoint history difference changed by less than 0.004% and the sign reversal persisted. Momentum and work were checked independently: for the refined standard turn, |ΔP_field+∫F du|<7×10⁻¹⁰ and |Δ(H_field+H_int)+∫F·V du|<3×10⁻¹³. See results.json for other runs.

## Reproduction

Requires Python 3, NumPy, SciPy and Matplotlib. From this folder run:

    OPENBLAS_NUM_THREADS=1 python run.py
    python plot.py

The CSV files record force, acceleration, trajectory, total field momentum, and field plus interaction energy for both resolutions. turns.png plots the refined trajectories and forces.
