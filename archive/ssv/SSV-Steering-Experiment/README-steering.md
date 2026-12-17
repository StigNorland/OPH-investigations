# Steering through a field

SSV numerical follow-up, 12 December 2026. The PDF summarizes the results and describes a physical experiment. No hardware trial has occurred. All CSVs except the blank recording sheet are predictions.

## Run the code

Use Python 3.10+ with NumPy and SciPy. In the extracted folder use

    python steering/steering.py
    python steering/release_check.py
    python bench/bench.py

The scripts regenerate the CSVs next to themselves. experiment13.py is the original solver from SSV_OPH_Experiment_13.zip. Its Modes class supplies the modes and their energies and momenta. Do not run it as the driver of this test. steering.py uses a fourth-order Runge–Kutta step so that the particle and distributed drive can both evolve within each time step.

## Definitions and controls

The 2D field model is in Experiment 13 units. For particle coordinate R, velocity V, field s and Gaussian source density ρ of unit integral, the measured system energy is

    H = m|V|²/2 + ∫ [(s_t² + |∇s|² + s²)/2 + gρ(x−R)s] d²x.
    P = mV − ∫ s_t ∇s d²x.

The constants are m = 0.1, g = 0.85, source width 2, initial velocity (0.12,0) and target velocity 0.12(cos 30°, sin 30°). At both endpoints the controls vanish. The initial field is the exact coasting solution in the retained modes. The system, initial profile and target velocity are identical for all three cases. Only the matched comparison also constrains the entire path and terminal screen state.

Write D = 1+|k|², S = g exp(−2|k|²), and let b,c be Fourier amplitudes of s and s_t expressed relative to the particle centre. The time derivative c is taken in the lab frame before translation. With d=k·V,

    b_dot = c + i d b
    c_dot = −D b − S + i d c + J
    m V_dot = F + Σ w k S Im(b).

The half-plane Fourier weights w include the real-field partner. Positive Fourier wave numbers have spatial phase exp(i k·x). The direct F and field J are external controls.

* Direct. Set J = 0. With z=t/T, vary two constant components of F expressed in axes rotated through θ=(π/6) z⁴(35−84z+70z²−20z³). Multiply by h=140z³(1−z)³/T, and solve for both components to match the target velocity. This imposes no final field correction.
* Matched. Set F = 0 on the particle and apply a precomputed lab waveform to the field only. On the reference path construct δb=i(S/D) k·F_direct / χ, with χ=Σ w S² k_x²/D. The retained isotropic disk has equal x and y second moments and zero cross moment, so the additional force is exactly F_direct on that path. The required field drive on the reference path is J = δb_ddot − 2i d δb_dot + (D−d²−i d_dot)δb. Transform this prescribed waveform to the evolving source frame with the translation phase. Use cubic Hermite interpolation of the reference trajectory at the half steps. The direct pulse and its first two derivatives vanish at each endpoint. The extra field, field rate and drive therefore vanish too. This is an existence construction. It needs knowledge of the reference motion and ideal control of many spatial modes. No claim of easy local implementation follows.
* Simple (dipole in the code). Set F = 0. Apply J = iS k·f/χ relative to the current particle position. The two components of the smooth rotating pulse f are independently adjusted to achieve only the specified final velocity. Tracking and computation are idealized. This excludes the effect of a force directly applied to the particle.

## Energy and momentum

With impulse rate K = F − ∫ J∇s d²x, define I=P−P_initial. A translational recoil reservoir of mass B initially at rest receives −I. Its energy is |I|²/(2B). The support and actuators are idealized. We assign no kinetic energy to base rotation and no costs to computing a waveform, force capacity, finite response, or switching beyond the work at the two mechanical ports. The control is allowed to apply forces relative to the lab and exchange momentum with the support. The state variables of a physical controller are not simulated.

    power = F·V + ∫ J s_t d²x + I·K/B
    W_net = ΔH + |I|²/(2B)
    W_positive = ∫ max(power, 0) dt
    W_returned = W_positive − W_net
    W_supply(η) = W_positive − η W_returned

The returned and supplied amounts assume the specified force ports with a common reversible energy bus. Splitting them between separate actuators or including storage inside the controller can change these gross figures. Integrating power by Simpson's rule independently checks W_net. Positive work integrates the positive part of the linearly interpolated power samples. η = 0.9 is a scenario, not a measured efficiency. At T=10 it gives 45.50 times the direct supply for the matched field. The ratio depends strongly on T, B and the choice of control. No minimization over all possible controllers was attempted.

The controller is reset only in the ideal sense that commands are zero, temporary extra field storage for the matched drive is returned, and negative work has been credited according to η. The support carries away a real impulse. If a steering module must be left at rest, its recoil can in principle be transferred to an initially resting equal mass by an ideal elastic handoff. The receiver then retains the energy above. A finite closed apparatus cannot reset everything, including all momentum reservoirs, and change the particle momentum while leaving the environment unaltered. A different destination for momentum changes the energy budget. The full reset cost in real hardware is an experimental quantity.

At T=10, ΔH alone is negative for direct and matched because energy is drawn out of the initially travelling field. At infinite support mass their equal net work tends to ΔH. This is not a self-repeating energy source. The final coasting field differs from the initial one. A residual wave can exchange momentum with the source after the controller stops. The nonnegative field_mismatch in summary.csv is a squared phase-space norm relative to the coasting state at the actual final velocity, not the excess lab energy ΔH. The coast check leaves the system unforced for another 20 time units. A finite observation window is not an asymptotic result.

## Files and checks

* steering/summary.csv contains 18 measurements for three controllers, three durations and two numerical grids. Grid side 64, cutoff 2.6, step 0.025 are compared with side 96, cutoff 3, step 0.0125. coef_t and coef_n are coefficients along and perpendicular to the programmed heading. The matched entries name its reference coefficients. loss10 records supply with 10% lost on recovery. energy_error and momentum_error check the integrated external work and impulse against endpoint changes.
* steering/*_T*.csv gives refined time traces. The first row in the coast files is the release event. Ffield is the actual field force on the particle. deltaE and deltaP refer to the particle plus screen. portPower excludes the support, totalPower includes it, inputF is the externally applied rate of momentum transfer to the combined system, reservoirKE is support kinetic energy. steering/coast.csv contains heading and speed ranges after release. 
* bench/bench_reference.csv contains predicted 2 kHz actuator inputs and motions in SI units. bench/bench_summary.csv contains ideal simulated mechanical work and peak values. These are feasibility targets. Do not treat the force columns as commands for uncalibrated hardware. The simple control is a separate construction in the bench oscillator. Its gains and energies are unrelated to the field model's numerical values.
* bench/trial_sheet.csv provides a suggested randomized run order. The link-disconnected check and pilot are separate. Save observations separately from predictions.

## A stronger physical discrimination test

The puck and frame model uses one vector degree of freedom to represent the surroundings. It does not reproduce every mode of the 2D field or test the identity of the gravitational field with a screen. It predicts how an ordinary elastic coupling transfers a steering impulse. If it succeeds, a closer analogue would use many coupled nodes with measured local restoring forces and spatial coupling.

Before considering a test of fundamental inertia, specify an independently measurable physical variable that SSV alone says changes the response. The mechanical analogue has no such prediction yet. A useful null check is to reverse the prepared velocity of the frame while keeping its displacement, the initial puck state and the later drive fixed. Standard mechanics already predicts an effect. With perturbations ±u to the initial frame velocity, the initial difference in puck acceleration is zero and the initial difference in puck jerk is 2 k u/m. Compare measured tracks with this complete baseline, including fitted damping and actuator response. A repeatable residual would first require tests of parasitic couplings and model error. A successful demonstration of elastic steering alone cannot identify a fundamental screen.
