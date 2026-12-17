# SSV research • Inertia of a localized field

12 December 2026 • Standalone benchmark • 26 simulations • No OPH inputs

## Question

Does knowing a packet's resting shape, energy, internal oscillation and resistance to spatial distortion suffice to predict its translational inertia? Here they leave an ambiguity. The same packet can cost more energy to move through space if its local amplitude is more expensive to change over time.

This is a model comparison. It supplies field dynamics and self-binding and tests their consequences. No point particle, particle mass, guiding potential or confining box wall is used. The field has an explicit frequency scale and kinetic terms. A standard Q-ball is the baseline. The model does not derive the origin of inertia in nature.

## Results

For the steering runs at 384 × 384, a drive supplies momentum 0.41818 along x, pauses, then turns it through 90 degrees at constant magnitude over 16 model time units. All units are dimensionless. The limiting speed in the vacuum is set to one.

| Added temporal coefficient λ | Rest energy | Predicted slow inertia | Pₓ/vₓ before | Pᵧ/vᵧ after |
|---|---:|---:|---:|---:|
| 0 | 20.38963 | 20.38963 | 20.39444 | 20.39393 |
| 4 | 20.38963 | 22.72556 | 22.7303 | 22.7197 |

The apparent inertia rises by 11.45% for the same push. Halving the launch impulse on the 288 grid gives 20.3910 and 22.7253 before steering. The ratio P/v at finite speed includes finite-speed and transient corrections. For a relativistic packet moving steadily this ratio is γ times its rest mass. The continuum prediction concerns the zero-speed limit.

The internal charge current can point to either side of the total momentum during a turn. Over four units of turn time the largest absolute angle is 3.34° for λ=0 and 6.78° for λ=4. Over 32 units it drops to 0.055° and 0.179°. For λ=4 the fast turn reaches both −3.27° and +6.78°. A rigid delay of a monotonically rotating direction alone would give only a lag. The angle concerns internal charge transport. It is not the angle of the total energy current, an accelerometer reading, or evidence of a new force.

An undriven, quadrupolarly distorted initial packet retained over 99.97% of its net internal charge within radius 10 throughout the sampled interval to time 72 in both theories. With the binding terms removed, the unperturbed initial profile dispersed to 13.97% inside that radius at time 72. The latter control has the same initial field and field velocity, but a different energy functional. The bound runs show finite-time persistence. Neither spontaneous formation nor indefinite nonlinear stability was tested.

## Model and derivation

Use a two-component real scalar φ, equivalently one complex field. The internal U(1) rotation has a conserved charge. No identification with electric charge is intended. Let s=φ·φ. In the absence of a drive,

    L = (|φ_t|² + λ(φ·φ_t)² − |∇φ|²)/2 − U(s)
    U(s) = s/2 − s²/2 + s³/4
    π = φ_t + λ(φ·φ_t)φ
    P_i = −∫ π·∂ᵢφ d²x
    Q = ∫ Im(conj(φ) φ_t) d²x

For λ ≥ 0 the time kinetic form is positive. The λ term is λ(∂ₜs)²/8. It vanishes on a packet at rest rotating uniformly in its internal space, even if the resting spatial profile has been distorted. The instantaneous energy of any rigidly phase-rotating profile is unchanged across λ. The static spatial gradient cost is also unchanged. The maximum vacuum wave speed is common. Amplitude disturbances in the interior can propagate differently.

The baseline λ=0 uses Lorentz symmetry from the outset. The altered law introduces a preferred frame by changing the temporal coefficient alone. This is an intentional control. It would be unjustified to conclude that relativity permits different masses for the same isolated rest energy. What the experiment rules out is inferring the relativistic mass relation solely from the matched resting data and a common vacuum signal speed.

At rest φ=f(r) exp(iωt), ω=0.79. The field equation reduces for every λ to

    f'' + f'/r = (1−ω²)f − 2f³ + 1.5f⁵

The radial boundary solver uses f'(0)=0 and f(40)=0 to approximate decay at infinity. It gives Q=23.232364, E₀=20.389635 and E₀/Q=0.877639. In these units isolated infinitesimal waves have minimum energy per unit positive charge of one. This energy check alone does not exclude fission or other instabilities.

At first order in small translation speed v, take the displaced profile f(x−vt,y) and phase ω(t−vx). This phase gradient satisfies charge continuity to first order. The extra term in the field equation is proportional to the second time derivative of s, of order v² for steady translation. The canonical momentum to first order is therefore

    Pₓ/v → ∫ [(∂ₓf)² + ω²f² + λ f²(∂ₓf)²] d²x
          = E₀ + λ B
    B = π ∫ r f² f'² dr = 0.58398047

The second equality uses radial symmetry and the two-dimensional stationary scaling identity ∫U = ω²∫f²/2. This follows by rescaling the radial profile in the stationary functional E−ωQ. The gradient term is scale independent in two spatial dimensions. The radial code separately checks E₀−ωQ−∫|∇f|²/2. The dynamic solver uses only the field equations and the drive. No fitted mass or radial mass prediction enters it.

## How to reproduce

Run in this directory with Python 3.10+, NumPy, SciPy 1.13+, Matplotlib and a C++17 GNU compiler on Linux.

    python run.py
    python analyze.py

run.py invokes setup.py and the radial solver in probe.py, compiles evolve.cpp, then runs the trials in parallel. Change max_workers to reduce simultaneous resource use. analyze.py checks the traces and regenerates results.csv and field-test.png. CSVs ending in _L4 use λ=4. The middle parts of the filenames give grid side count and steps per time unit. reference.csv contains the radial reference integrals.

The grid is periodic with side 96. The gauge used for driving puts the prescribed phase gradient k(t) in the spatial derivative ∇−ik. Equivalently, locally use a scalar potential k'(t)·x and remove exp(−ik·x) from the field. Constant k gives no local driving force. In this gauge the propagating field ψ has the evolution

    (I+λψψᵀ)ψ_tt = (∇−ik)²ψ − (1−2s+1.5s²)ψ − λ|ψ_t|²ψ.

The drive applies a distributed force to the conserved internal charge. It prescribes the momentum history, never the particle position or velocity. k rises along x from zero to 0.018 over 16 units, holds until 32, then rotates through π/2 over 4, 16 or 32 units. The speed of the charge centre is free to change during this turn. Both ramps use 10u³−15u⁴+6u⁵ for 0≤u≤1. A half-impulse check uses 0.009. The deformation control multiplies the initial amplitude by 1+0.05(x²−y²)/(4+r²). The free control uses U=s/2 only.

The time integrator is RK4. First and second spatial derivatives use sixth-order centred stencils. The finest runs sample every 0.05, other runs every 0.5. For comparison, regressions use the common 0.5 sampling. Charge-centre speed is the slope over [16,32] and [end of turn,72]. The turn-angle measurement uses all samples. The highest resolution steering runs give relative impulse errors below 4×10⁻⁷ and absolute total energy minus integrated drive work under 1.5×10⁻⁶. This is large enough to obscure small turn-energy differences, especially in slower turns. The archive retains signed uncorrected turn energy ratios for diagnosis only. The box is finite, so fast tails can cross the periodic boundary. The free control's charge fraction is a diagnostic on this grid, not a continuum asymptote.

## Reading the data

E and Q denote energy and conserved internal charge. Px and Py include the drive's spatial phase. X,Y are charge centroids, Ex,Ey are energy centroids using the integrated-by-parts gradient density, Vx,Vy are integrated charge current divided by Q. inner is the signed charge fraction in a disk of radius 10 about the origin, peak is maximum field magnitude and rms is the charge-weighted size. The work check integrates Q V·k' and compares the result to the change in E. The impulse check compares P to Q(0)k. Only driven trials have fitted masses. Three grid sizes and a shorter time step at fixed grid check numerical sensitivity.

## Background and interpretation

Q-balls are a known localized field construction. Background reading includes the Q-ball overview in https://arxiv.org/abs/1005.4824 and the 2+1 dimensional numerical work in https://bh0.phas.ubc.ca/Theses/Phd/gutierrez.pdf (chapter 3). The coefficient comparison and steering protocol here are numerical benchmarks. No claim of novelty is made.

The next SSV question is what independently motivated update law would relate the cost of temporal and spatial changes for every field amplitude. Choosing Lorentz symmetry already supplies such a restriction. Deriving that restriction from a proposed microscopic process is a separate task.
