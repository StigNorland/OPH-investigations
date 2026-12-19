# What changed after the first reconstruction

The first run left three discrepancies across two experiments. They remain visible in the [original run record](../results/README.md). These independent diagnostics also check whether the hopping signs, probe order and collision readout change a conclusion.

Run `python3 -m instruments.followup all` from this checkout with the [same dependencies](../requirements.txt) and g++ for the collision solver. Select any of `equilibrium`, `conventions`, `telegraph` and `remnants` individually. Each invocation uses a fresh directory. See the [environment and source hashes](../results/followup/diagnostics/environment.json).

## E101 and E112 · Numerical sensitivity

[Equilibrium instrument](../instruments/equilibrium.py) · [Measurements](../results/followup/diagnostics/equilibrium.json)

**E101.** At the specified k = 0.1885 the restoring coefficient is 0.01756526257. Direct quadrature against the second derivative of the normalized Gaussian agrees with the Fourier expression to 10⁻¹⁶. The reported 0.01756 differs by 5.263 × 10⁻⁶. If both printed numbers were rounded to nearest, the inputs can agree for 0.1884500 ≤ k < 0.1884986, with the upper endpoint approximate. This explains why rounding is plausible. The originally used precision is unknown.

**E112.** The frozen field trajectory already starts from a slightly different equilibrium. The archive contains scalar summaries and traces, but no full initial orbital. To separate the preparation and propagation errors, I used a second method to solve the stationary equations and a spectral evolution without operator splitting.

| Preparation | Lattice mass | RMS radius | Final centroid at Δτ = 0.1 |
|---|---:|---:|---:|
| Archived result | 122.11983862 | 2.94403273 | −0.088218857 |
| Archived code, fresh run | 122.11990465 | 2.94403080 | −0.088213916 |
| Fresh run with seed width 3.01 in place of 3 | 122.11986173 | 2.94403200 | −0.088217034 |
| Independent Newton equilibrium | 122.11986129 | 2.94403198 | −0.088217335 |

The package minimizes a normalized energy with L-BFGS-B. The independent calculation solves for an even orbital and its eigenvalue with Newton's method, eliminating the screened field at each step. Restricting the orbital to even functions fixes its center. The norm and orbital residuals are checked again on the full grid. Both a plain hyperbolic secant and the original optimizer output converge to the same profile. The mass agrees to better than 10⁻⁸ between the 256/0.25 and 320/0.2 domain/spacing choices. Extrapolating the moving solutions at velocities 0.001 and 0.0005 gives 122.11986116.

With the Newton profile held fixed, direct diagonalization of the frozen grid Hamiltonian gives a final centroid of −0.088209813 at τ = 600. The maximum position errors against this unsplit trajectory use all 301 saved times.

| Δτ | Max absolute position error |
|---:|---:|
| 0.2 | 4.60 × 10⁻⁵ |
| 0.1 | 1.15 × 10⁻⁵ |
| 0.05 | 2.88 × 10⁻⁶ |
| 0.025 | 7.19 × 10⁻⁷ |

The factor of four under step halving is consistent with second-order splitting. The original and fresh runs use the **same** Δτ. Their difference cannot be attributed to a change in time step. Changing only the optimizer seed shifts the trajectory by up to 3.12 × 10⁻⁶, comparable to the observed 4.94 × 10⁻⁶. The missing historical profile prevents a unique diagnosis. The mass enhancement is stable at the precision relevant to the original interpretation.

## E010 and E107 · The lower bound survives, the table changes

[Convention checks](../instruments/conventions.py) · [Measurements](../results/followup/diagnostics/conventions.json)

The six face products of the hopping signs are all −1 on the signed cube and all +1 on the ordinary cube. Rephasing a site multiplies both incident links in a face, leaving its face product unchanged. The cubes therefore define different kinetic models. Their four-up ground energies are −0.433013 and −0.375000 respectively.

I rebuilt each problem in the tensor product of the 70 up-spin configurations and eight positions of the down spin. Eliminating the complement of the ground-state response gives each model its own C₀ and C₁. The positive minimum eigenvalue of C₁ − 4C₀² checks the matrix inequality directly.

| Calculation | Range of eigenvalues of I + 4C₀² | Range of eigenvalues of I + C₁ | Minimum slack |
|---|---:|---:|---:|
| Signed cube | 1.476134–1.582817 | 1.526755–1.642713 | 0.050621 |
| Ordinary cube | 1.543569–1.719296 | 1.675250–2.065322 | 0.131681 |
| Historical coefficient substitution | 1.439779–1.624560 | Undetermined | Undetermined |

The reported E010 coefficients fit the signed reconstruction with matrix error 1.21 × 10⁻¹⁰ in Frobenius norm. Reusing the same two coefficients with the ordinary adjacency gives the earlier E107 table, but differs from its recomputed C₀ by 0.10876. Keep the temporal-response inequality. Qualify the four old numbers as a coefficient substitution.

## E019–020 and E043 · Two different ordering questions

**Weyl hopping.** Invert all three coordinates on the 3³ torus and lift this permutation to all 24,804 antisymmetrized three-fermion states. The induced permutation P includes the sign of reordering each occupied triple. For the kinetic operator H and contact D the computed residuals of P² − I, PHP + H and PDP − D all vanish. The hopping sign can be reversed by reflecting the complete configuration. Flipping it with the source and detector held fixed compares two different orientations. The calculation leaves the historical software provenance unresolved.

**Spin probe.** A focused retrieval of the Nov 14 response identifies the table with χ₀₁, drive site 1 and read site 0. An independent numerical test builds the exchange Hamiltonian from spin swaps and applies positive and negative rotations at the driven site. Measuring the other spin after evolution gives the odd response. Since X² = I, dividing its centered difference by sin(2θ)/(2θ) removes the finite-angle factor exactly. Rotation angles 0.04, 0.02 and 0.01 give agreement within 1.3 × 10⁻¹³ with the commutator calculation.

| Model time | Drive 1, read 0 | Drive 0, read 1 |
|---:|---:|---:|
| 0.05 | −0.041726 | −0.041675 |
| 0.20 | −0.165050 | −0.161841 |
| 0.50 | −0.388302 | −0.344486 |
| 1.00 | −0.621905 | −0.406173 |

Only the right-hand column measures the transient response at the neighbor to a probe applied at the original excitation site. The stationary site-1 self-response is a separate control.

## E071 · A check independent of the random seed

[Crossing statistics](../instruments/telegraph.py) · [Measurements](../results/followup/diagnostics/telegraph.json)

Under the reconstruction's assumptions, each patch starts with equal probabilities for its two speeds and switches at rate λ per unit time. To compute passage through one unit of distance, multiply each row of the time generator by the inverse speed for that row. The travel time is the integral of inverse speed with respect to distance. A block matrix exponential gives its first four moments. The characteristic function gives the ensemble coherence of a 32-patch block.

| Rate | Historical tensor speed | Limit for independent patches | Historical block SD | Calculated block SD |
|---:|---:|---:|---:|---:|
| 0 | 0.8433 | 0.84327 | 2.2004 | 2.2361 |
| 0.25 | 0.8634 | 0.86693 | — | 2.0302 |
| 2 | 0.9120 | 0.92453 | 1.1908 | 1.2457 |
| 10 | 0.9493 | 0.94371 | 0.5549 | 0.6016 |

The observed inverse speeds and block variances differ from these expectations by at most 1.53 estimated standard errors under the model, treating the reported variances as unbiased. This is a scale comparison. The historical seed, variance convention and process are unknown.

For the alternating oscillator with k = 1 and modulation 0.6, all four reported half-periods are stable. A separate band with multiplier magnitude above one lies between half-periods 1.329846 and 1.946318. At 1.655765 the two multipliers are approximately −0.5471 and −1.8279, with product one. The same oscillator permits parametric growth under another switching period.

## E219 · Localized charge and the binding criterion

[Python driver](../instruments/remnants.py) · [Leapfrog kernel](../instruments/charge_line.cpp) · [Full measurements](../results/followup/diagnostics/remnants.json) · [Plot script](../experiments/DM/E219/plot_remnants.py)

On the finest grid, the positive concentration in the left half of the box meets the reported rest-energy criterion in two small windows. The verdict for the widest window changes when the time step is halved. **The surviving evidence cannot establish robust binding.** The pulse shape and initial time derivative are reconstructions. This result leaves the original experiment open.

![Two separated extrema of charge in the left half of the domain and the time-step sensitivity of the energy estimate](../results/followup/collision-readout.png)

The earlier half-box measurement combines oppositely charged regions and outgoing radiation. In this new test, sample both the maximum and minimum of the charge integrated in a sliding interval of half-width 6. Keep each center fixed while varying the integration half-width to 12 and 24. All windows must fit within the left half-box. Cross-check the opposite charge in the reflected window on the right. The centers are reselected at each time. Switching to the larger absolute value can move the measurement to another region entirely.

The table shows the positive extremum at time 400, with the first reconstruction's incoming velocity factor √2. The ratio is √(E² − P²)/|Q| with all quantities integrated over the same interval. The historical criterion is a ratio below one.

| Δx | Δt | Center | Q at radius 6 | Ratio at 6 | Ratio at 12 | Ratio at 24 |
|---:|---:|---:|---:|---:|---:|---:|
| 0.2 | 0.04 | −185.60 | 0.712 | 1.460 | 1.873 | 2.306 |
| 0.1 | 0.02 | −106.70 | 1.908 | 0.852 | 0.941 | 1.081 |
| 0.05 | 0.01 | −109.70 | 1.722 | 0.925 | 1.027 | 1.135 |
| 0.025 | 0.005 | −116.18 | 1.834 | 0.884 | 0.914 | 0.987 |
| 0.025 | 0.0025 | −118.03 | 1.793 | 0.880 | 0.938 | 1.059 |

At Δx = 0.025 and Δt = 0.005, the other extremum is near −327.33 with Q = −1.842 at radius 6. Its ratio there is 1.259. Using an incoming velocity factor of one in place of √2 in the initial derivative moves the peaks again. Both variants use the compact cosine-squared envelope from [the first reconstruction](METHODS.md#dark-matter). Neither selection rule nor velocity factor is known to be historical.

The [November summary](RECOVERY.md#supplementary-records) reports charges 2.033, 2.269, 2.330 and 2.461, and ratios 0.857, 0.801, 0.791 and 0.786 across the same spatial refinements. The local reconstruction does not reproduce that series. The missing phase, exact derivative and candidate selection matter even when total charge is conserved.

Across the nine runs, the largest sampled absolute total charge is below 3.1 × 10⁻¹² and the largest sampled relative energy drift is below 0.23%. The C++ and NumPy evolutions agree to better than 10⁻⁹ in the complex field at time 25 on the coarsest standard run. These checks test integration and symmetry. A finite moving window can exchange energy and charge with its surroundings.

To regenerate the graph from the saved results, run `python3 experiments/DM/E219/plot_remnants.py` from the repository root.
