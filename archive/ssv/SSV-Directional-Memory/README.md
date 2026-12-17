# SSV directional memory after a turn

## What to look for

Open Directional-memory.png. Read north as positive. At time zero two sources have identical position, eastward velocity, speed history, surrounding field shape and field energy. The initial field force is zero for both. The sign of the initial field **rate** is the difference. Does it affect the next force?

The answer is yes in the 2D elastic field of SSV–OPH Experiment 13. This is a model calculation. It does not establish that nature uses a screen. The direction change is externally prepared. Neither that change nor the origin of inertia is derived by this test.

## Experiment

The field solver is the original run.py from SSV_OPH_Experiment_13.zip, copied verbatim as experiment13.py. The script direction.py uses its Fourier modes, steady state, and measured force. There is no delay parameter and no extra variable for the last heading. All quantities use the dimensionless model units of Experiment 13.

    s_tt + (1 − ∇²)s = −g ρ(x − R)
    F = −g ∫ ρ(x − R) ∇s d²x

Here g = 0.85. The source is a single normalized round Gaussian with standard deviation 2. The field wave speed and the zero-wave-number frequency are both 1. The free-release extension uses the total bare mass 0.1 of Experiment 14 for this one source. The bond and internal spin of Experiment 14 are absent. Headings are measured in the model frame.

1. Prepare the steady travelling solution moving north at 0.12. Repeat for south. At the matching event change only the source velocity to 0.12 east. This ideal impulse changes source momentum. It preserves speed and leaves the field untouched.
2. In the main comparison, externally hold the sources on the same eastward path. Read the field reaction directly. No formula proportional to the change of velocity is imposed. The external agent balances the reaction during this measurement.
3. Repeat with pure eastward coasting, with the field rate set to zero, with matched total momentum, and with smooth steering. For the smooth test the heading changes over one time unit with a quintic smoothstep at constant speed. Only the abrupt pair and the specially prepared controls have exactly matched shapes at time zero.
4. In the free-release test, give the same initial redirection, then remove steering. Use ordinary bare mechanics M dV/dt = F, with the evolving field as the only force. Total momentum and energy refer to the combined source, field and interaction after the impulse.

## Independent prediction using a straight stop

Stop an eastbound source and record its forward field force after it stops. Use that trace with no fitted scale or time shift to predict the **north** force following the north-to-east turn. In both cases a velocity component goes from 0.12 to zero. The right-angle turn also adds eastward motion. The two force histories need not agree at late times because the moving source samples another part of the field.

The initial slopes agree by symmetry. To see this, let b be the Fourier amplitude of the field in coordinates centred on the source and c the amplitude of the laboratory time derivative in the same coordinates.

    D = 1 + |k|²
    S = g exp(−2|k|²)
    b = −S / [D − (k·V_old)²]
    c = −i(k·V_old)b
    db/dt at 0+ = c + i(k·V_new)b

Changing north to south leaves b unchanged and reverses c. For the turn from north to east, the eastward term cancels from the initial y force slope by reflection in k_x. The surviving term is

    dF_y/dt at 0+ = V Σ w_k S² k_y² / [D − V² k_y²].

For the straight stop, exchange x and y. Thus the common positive slope, 1.5103983 × 10⁻⁴, follows from the same spatial dynamics. A history of speed magnitudes alone cannot choose the north or south sign. The distributed scalar field carries directional information through its spatially varying time derivative.

## Measurements

| Quantity | Refined run |
|---|---:|
| Straight stop forward force at t = 1 | +1.1759325 × 10⁻⁴ |
| North then east, sideways force at t = 1 | +1.1750567 × 10⁻⁴ |
| South then east, sideways force at t = 1 | −1.1750567 × 10⁻⁴ |
| East throughout, field force | 0 |
| Field rate erased, maximum absolute sideways force over 0–8 | 1.53 × 10⁻²⁰ or less |
| North then east, sideways force at t = 4 | −1.1388062 × 10⁻⁴ |
| Smooth north then east, sideways force one unit after the turn | +1.2356676 × 10⁻⁴ |
| Matched-momentum engineered pair, sideways force at t = 1 | ±1.5948528 × 10⁻⁵ |
| Unsteered pair, sideways velocity at t = 1 | ±6.6848979 × 10⁻⁴ |
| Unsteered pair, peak absolute heading departure over 0–8 | 1.0330° |
| Unsteered engineered pair, sideways velocity at t = 1 | ±1.1368486 × 10⁻⁴ |

The straight-stop prediction has relative L2 discrepancy 0.134% over 0–2 and 1.431% over 0–8. These are descriptive comparisons on the indicated sampled intervals, using the norm of the turn trace as denominator. They do not estimate a universal error. The positive then negative force for the northbound preparation contradicts a single force law of the form F_y = −κ[v_y(t) − v_y(t − δ)] with positive κ and constant nonnegative δ. That law would only give positive or zero after this change. The undamped field can give momentum back and ring.

## Why match total momentum?

The two ordinary travelling fields initially have opposite y momentum. To test whether that one number suffices, prepare two synthetic field velocity patterns. Keep the shape b and replace c by c times (D − D̄), where D̄ uses weights w_k k_y² b². Normalize the kinetic energy to its original value. This cancels net field momentum in each run while retaining local motion. Reverse the sign between the runs.

The net field momentum is below 5 × 10⁻²⁰ in both refined preparations. The source velocity is identical and energies match to roundoff. The forces still differ. These are valid engineered initial data, with no claim they follow from an ordinary single turn. Erasing c by itself changes field energy, which is why the energy-matched test is useful.

## Verification and limits

The coarse grid has box side 80, cutoff 2.8, step 0.0125. The refined grid has side 120, cutoff 3.4, step 0.00625. Constant-velocity segments use the exact oscillator solution for the retained modes. The free trajectories use a symmetric kick–drift–kick step with the midpoint velocity for field propagation. The maximum absolute drift in the ordinary free pair's northbound run went from 5.34 × 10⁻⁹ to 1.34 × 10⁻⁹ for momentum and from 4.44 × 10⁻¹⁰ to 1.11 × 10⁻¹⁰ for energy. The peak heading changed by 0.000014°. See results.json for both resolutions and all controls.

A heading change is different from intrinsic rotation. These runs require only a plane. They show a mechanism for directional memory, with a second-order field equation that already includes field inertia. They cannot establish that inertia arises from a time delay alone. The free run additionally assumes a bare mass. There is no gravity here. A curved path in Schwarzschild coordinates can be a freely falling geodesic with zero proper acceleration, so it would be a different test.

## Reproduce

With Python 3.10 or later and NumPy, SciPy and Matplotlib installed, run from this directory

    python direction.py
    python plot.py

The original solver is imported. Running experiment13.py separately runs the old experiment and would overwrite results.json. All fine traces are CSV files. The time column starts at the change of motion or, for the smooth cases, at −1 with steering ending at 0. Columns fx and fy are field forces on the source, vx and vy describe the source, and field_px and field_py describe field momentum. The last three columns include the bare source for bookkeeping. Constrained motion can exchange momentum with the steering device.
