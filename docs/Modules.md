# Proof Module Index

[Overview](../README.md) · [Independent specification](../Challenge.lean) ·
[Proofs](../Solution.lean) · [Proof guide](Proof.md) ·
[Verification](Verification.md)

The public entry points are [Challenge.lean](../Challenge.lean) and
[Solution.lean](../Solution.lean). The table below lists all 21 implementation
modules under [`BH/`](../BH/) in topological order so that every module's direct
dependencies appear before it. Together they total 50,823 physical lines, and
[Solution.lean](../Solution.lean) imports the final module to prove all 17
public theorems. Auxiliary audit drivers reside in [Axioms.lean](../Axioms.lean)
and [scripts/Interface.lean](../scripts/Interface.lean).

## Dependency-ordered module summary

| Module | Lines | Direct `BH` dependencies | Mathematical role |
| --- | ---: | --- | --- |
| [Model](../BH/Model.lean) | 140 | *(Mathlib only)* | Microscopic Hamiltonian, Peierls twist, canonical state, and optical observables |
| [ChoicesOfPaths](../BH/ChoicesOfPaths.lean) | 3,347 | *(Mathlib only)* | Finite product sampling, periodic Lipschitz detour heights, and multiscale transverse displacements |
| [Equilibrium](../BH/Equilibrium.lean) | 2,295 | [Model](../BH/Model.lean) | Symmetric sector, canonical spectrum, one-body kernel, twist curvature, and Drude weight |
| [TwoTime](../BH/TwoTime.lean) | 2,327 | [Equilibrium](../BH/Equilibrium.lean) | Two-time heat kernel, test matrices, action inequality, and fixed-volume cooling |
| [KineticControl](../BH/KineticControl.lean) | 2,200 | [TwoTime](../BH/TwoTime.lean) | Kinetic energy, Neumann box sums, small-box stiffness, and configuration-space resistance |
| [Sectors](../BH/Sectors.lean) | 2,747 | [KineticControl](../BH/KineticControl.lean) | Particle insertion/removal, canonical commutators, and dyadic local quadratic bounds |
| [LocalDensity](../BH/LocalDensity.lean) | 3,043 | [Sectors](../BH/Sectors.lean) | One-site density cap in weak external fields and local deficit/excess tails |
| [Reserves](../BH/Reserves.lean) | 2,844 | [LocalDensity](../BH/LocalDensity.lean) | Free lattice heat kernel, Gaussian envelopes, and simultaneous deficit suppression |
| [PathTrace](../BH/PathTrace.lean) | 3,304 | [ChoicesOfPaths](../BH/ChoicesOfPaths.lean), [LocalDensity](../BH/LocalDensity.lean) | Short-time path tests, symmetric-power extraction, and discrete-mesh Lie product limit |
| [Exposure](../BH/Exposure.lean) | 2,304 | [PathTrace](../BH/PathTrace.lean), [Reserves](../BH/Reserves.lean) | Confined bridge contact times, time-integrated probes, and three-time position tests |
| [Pins](../BH/Pins.lean) | 1,917 | [Exposure](../BH/Exposure.lean) | Anchored free bridges, outer-pin tail bounds, and four-arc observation grids |
| [TagTests](../BH/TagTests.lean) | 2,024 | [Pins](../BH/Pins.lean) | Marked trajectory tests, reserve supply lower tails, and anchor disintegration |
| [ReplacementCosts](../BH/ReplacementCosts.lean) | 2,147 | [TagTests](../BH/TagTests.lean) | Single-path confined replacement comparisons and hereditary label pools |
| [TaggedGas](../BH/TaggedGas.lean) | 2,839 | [Pins](../BH/Pins.lean) | Conditional two-history resampling under pairwise repulsive interactions |
| [PairedPaths](../BH/PairedPaths.lean) | 4,143 | [ReplacementCosts](../BH/ReplacementCosts.lean), [TaggedGas](../BH/TaggedGas.lean) | Disintegrated path weights, inverse mark-count moments, and projected quadratic cost |
| [Coupling](../BH/Coupling.lean) | 2,800 | [PairedPaths](../BH/PairedPaths.lean) | Adaptive pool selection, connected mark exchanges, and paired second moments |
| [Grid](../BH/Grid.lean) | 2,009 | [Coupling](../BH/Coupling.lean) | Nonuniform periodic cell partitions, oriented slices, and feasible detour paths |
| [Routes](../BH/Routes.lean) | 2,731 | [Grid](../BH/Grid.lean) | Open and once-winding path intersections, conditional detour fees, and passage intensities |
| [Displacements](../BH/Displacements.lean) | 2,853 | [Routes](../BH/Routes.lean) | Uniform midpoint tag replacement, endpoint cancellation, and condensate fraction lower bound |
| [Winding](../BH/Winding.lean) | 1,735 | [Displacements](../BH/Displacements.lean) | Interpolated divergence-free circulations, superfluid stiffness, and all-side uniform bounds |
| [Observables](../BH/Observables.lean) | 1,074 | [Winding](../BH/Winding.lean) | Optical measures, complex symmetric tensors, linearized von Neumann law, and thermodynamic limits |

## Section-by-section links

Except for [Model](../BH/Model.lean) (which links to its nine definition
groups), each bullet below links directly to one of the 246 section headers inside
the `BH/` Lean files.

### [Model](../BH/Model.lean) — Model and observable definitions

- [Periodic cubic lattice and full symmetric sector](../BH/Model.lean#L22)
- [Labelled configurations and normalized orbit sums](../BH/Model.lean#L35)
- [Hopping, pair interaction, and physical Hamiltonian](../BH/Model.lean#L43)
- [Peierls twist, free energy, and superfluid stiffness](../BH/Model.lean#L62)
- [Eigenbasis, canonical Gibbs state, and one-body kernel](../BH/Model.lean#L87)
- [Optical transitions and Drude weight](../BH/Model.lean#L105)
- [Rectangular annihilation matrices](../BH/Model.lean#L115)
- [Two-sided optical measure](../BH/Model.lean#L120)
- [Spatially uniform conductivity and vague convergence](../BH/Model.lean#L130)

### [ChoicesOfPaths](../BH/ChoicesOfPaths.lean) — Finite sampling, detour heights, and transverse displacements

- [A minimal periodic Lipschitz height avoiding unavailable sites](../BH/ChoicesOfPaths.lean#L13)
- [Packing witnesses for high excursions on the periodic base](../BH/ChoicesOfPaths.lean#L305)
- [Finite product probability and resampling at a specified set of indices](../BH/ChoicesOfPaths.lean#L499)
- [Finite simultaneous choices and exponential bounds on exceptional events](../BH/ChoicesOfPaths.lean#L806)
- [Joint excursion and exposure costs of two periodic paths](../BH/ChoicesOfPaths.lean#L978)
- [Simultaneous avoidance and exponential tolls on longitudinal blocks](../BH/ChoicesOfPaths.lean#L1520)
- [Cyclic partitions with two consecutive widths](../BH/ChoicesOfPaths.lean#L2105)
- [Uniform averages, independent finite variables and deferred decisions](../BH/ChoicesOfPaths.lean#L2479)
- [A multiscale schedule with finite transverse speed and summable collision rates](../BH/ChoicesOfPaths.lean#L2574)
- [Deferred transverse displacements with a movable reference point](../BH/ChoicesOfPaths.lean#L2754)
- [Two-sided renewal for local scores conditioned at a specified step](../BH/ChoicesOfPaths.lean#L3095)

### [Equilibrium](../BH/Equilibrium.lean) — Symmetric sector, canonical state, twist curvature, and Drude weight

- [The full symmetric sector and its normalized hopping amplitudes](../BH/Equilibrium.lean#L13)
- [Cubic torus, connectivity, and the labelled Schrödinger equation](../BH/Equilibrium.lean#L277)
- [Canonical spectral calculus, normalization, and the minimum principle](../BH/Equilibrium.lean#L437)
- [Dirichlet form and simplicity of the strictly positive ground state](../BH/Equilibrium.lean#L731)
- [Translation invariance, the one-particle density matrix, and the optical sum rule](../BH/Equilibrium.lean#L956)
- [Complete condensation and absence of optical transitions in the ideal ground state](../BH/Equilibrium.lean#L1240)
- [Matrix exponential derivative and the two cases of the divided difference](../BH/Equilibrium.lean#L1335)
- [Peierls family in an energy basis and invariance of the canonical free energy](../BH/Equilibrium.lean#L1470)
- [Thermal free energy and the static Kubo formula at nonzero temperature](../BH/Equilibrium.lean#L1598)
- [Simple lowest level via a rank-one lift and the resolvent identity](../BH/Equilibrium.lean#L1784)
- [Free-energy curvature at a simple ground level](../BH/Equilibrium.lean#L2009)
- [Physical twist response and the Drude atom in the two-sided convention](../BH/Equilibrium.lean#L2153)

### [TwoTime](../BH/TwoTime.lean) — Two-time heat kernel, action inequality, and cooling

- [The symmetric heat kernel and its strict positivity by the maximum principle](../BH/TwoTime.lean#L13)
- [Variations of general canonical Gibbs weights, including between sectors](../BH/TwoTime.lean#L272)
- [The displacement derivative of the heat kernel and the static spectral sum](../BH/TwoTime.lean#L507)
- [The exact displacement square identity on the labelled configuration graph](../BH/TwoTime.lean#L711)
- [From configuration-space conductance to the thermal helicity modulus](../BH/TwoTime.lean#L913)
- [Entropy dissipation for the two-time distribution](../BH/TwoTime.lean#L1062)
- [Collision counting, the constant trial vector and canonical energy bounds](../BH/TwoTime.lean#L1273)
- [Boundary entropy and the mean kinetic cost on the time circle](../BH/TwoTime.lean#L1492)
- [A finite-volume estimate by paths on the cubic torus](../BH/TwoTime.lean#L1635)
- [Resistance along periodic coordinate lines and a finite-temperature lower bound](../BH/TwoTime.lean#L1780)
- [Zero-temperature limits at fixed volume, including degenerate excited levels](../BH/TwoTime.lean#L1904)
- [Uniform bounds in the finite-size window](../BH/TwoTime.lean#L2060)
- [One-body changes of basis on the full symmetric N-particle sector](../BH/TwoTime.lean#L2155)

### [KineticControl](../BH/KineticControl.lean) — Kinetic energy, Neumann sums, and circulation duality

- [Contact projection and pair counting after a local orthogonal transformation](../BH/KineticControl.lean#L13)
- [Occupancy-dependent cutoff and weighted Young bounds without a local number restriction](../BH/KineticControl.lean#L240)
- [Local mode bound and averaging over all translates](../BH/KineticControl.lean#L411)
- [The canonical entropy estimate and the excited-mode partition product](../BH/KineticControl.lean#L645)
- [Embedded Neumann boxes and the edge count under translation](../BH/KineticControl.lean#L830)
- [An orthonormal cosine basis for the Neumann restriction in three dimensions](../BH/KineticControl.lean#L1017)
- [Shell sums without asymptotics for the Neumann spectrum and Bose factors](../BH/KineticControl.lean#L1315)
- [Uniform mean-field error at and below the interaction temperature](../BH/KineticControl.lean#L1457)
- [Control of the interior time window by the canonical free energy](../BH/KineticControl.lean#L1645)
- [Simultaneous bounds when 192 g² N does not exceed the side](../BH/KineticControl.lean#L1820)
- [Uniform resampling and the condensate at half imaginary time](../BH/KineticControl.lean#L1938)
- [Dual lower bounds for the twist curvature by finite circulations](../BH/KineticControl.lean#L2084)

### [Sectors](../BH/Sectors.lean) — Particle-number changes and local quadratic bounds

- [The shifted Hamiltonian in a site potential and general one-body variations](../BH/Sectors.lean#L13)
- [Heat evolution on real symmetric matrices and the lattice transition kernel](../BH/Sectors.lean#L256)
- [Mixed differences of the repulsive interaction under local reflections](../BH/Sectors.lean#L449)
- [Canonical commutation relations and cross-sector energy differences](../BH/Sectors.lean#L679)
- [A smoothed canonical removal inequality and domination of the annihilator](../BH/Sectors.lean#L898)
- [Kinetic cost of the weighted reflection and its local balance inequality](../BH/Sectors.lean#L1066)
- [An averaged reflection inequality relating local population to total contact](../BH/Sectors.lean#L1211)
- [Weak external fields, the interaction density, and transfer of bulk density to a profile](../BH/Sectors.lean#L1363)
- [Spatially averaged one-body correlations in a nonuniform field](../BH/Sectors.lean#L1668)
- [Normal ordering for the cost of a single-particle creation test](../BH/Sectors.lean#L1935)
- [Boundary cost and mass of the sharp cube probe averaged over translations](../BH/Sectors.lean#L2065)
- [Resolving the Neumann energy by local particle number](../BH/Sectors.lean#L2231)
- [A uniform quadratic contact bound on dyadic Neumann cubes](../BH/Sectors.lean#L2396)
- [Local second moments and the translated interaction cost](../BH/Sectors.lean#L2636)

### [LocalDensity](../BH/LocalDensity.lean) — One-site density cap and local deficit bounds

- [Canonical free energy increments from a translated creation operator](../BH/LocalDensity.lean#L13)
- [A local density equation with a heat-kernel remainder](../BH/LocalDensity.lean#L223)
- [A number-preserving double commutator for a smoothed donor](../BH/LocalDensity.lean#L366)
- [Averaging exchange trials against heat kernels](../BH/LocalDensity.lean#L512)
- [On-diagonal heat-kernel estimate via Neumann comparison and the occupation sum](../BH/LocalDensity.lean#L689)
- [The kinetic price and the retained population of a heat average](../BH/LocalDensity.lean#L795)
- [Reverse Poincaré inequality and second differences for the periodic lattice](../BH/LocalDensity.lean#L923)
- [Recover a pointwise bound from averages on a periodic cube](../BH/LocalDensity.lean#L1056)
- [Local on-site cost controls the mass of every translated dyadic cube](../BH/LocalDensity.lean#L1238)
- [Small-cube maximum principle and contraction of local density estimates](../BH/LocalDensity.lean#L1406)
- [Uniform one-site density cap and free-energy comparison in external fields](../BH/LocalDensity.lean#L1531)
- [A removal estimate on the complement of the smoothed donor](../BH/LocalDensity.lean#L1673)
- [Particle and contact bounds for packets and heat averages](../BH/LocalDensity.lean#L1855)
- [Local particle supply by a compactly supported reflection test](../BH/LocalDensity.lean#L2005)
- [Dirichlet cost of an exponential test in the occupation basis](../BH/LocalDensity.lean#L2148)
- [Exponential lower-tail bound by variational comparison in the same N sector](../BH/LocalDensity.lean#L2297)
- [Upper deviations by a bounded exponential test at fixed particle number](../BH/LocalDensity.lean#L2495)
- [A simultaneous upper tail for the local particle number](../BH/LocalDensity.lean#L2675)
- [Lower deviations for compact test functions with an integrated gradient bound](../BH/LocalDensity.lean#L2766)
- [One-dimensional discrete cutoffs, including the closing bond](../BH/LocalDensity.lean#L2880)

### [Reserves](../BH/Reserves.lean) — Free lattice heat kernel and spatial reserve profiles

- [The line walk, its Poisson representation and sharp ratio bounds](../BH/Reserves.lean#L13)
- [Discrete Gaussian envelopes from a continued fraction](../BH/Reserves.lean#L200)
- [Normalizing the Gaussian comparison and controlling its remainder](../BH/Reserves.lean#L357)
- [Poisson clocks and exact periodization on the cubic torus](../BH/Reserves.lean#L465)
- [Separation of coordinates and image sums](../BH/Reserves.lean#L621)
- [Periodic images and the minimal lift](../BH/Reserves.lean#L708)
- [A lower bound for the contribution of the smoothed donor](../BH/Reserves.lean#L845)
- [Local supply with a coherent number-preserving transfer](../BH/Reserves.lean#L989)
- [Products of tent functions and their edge energies on the torus](../BH/Reserves.lean#L1159)
- [Certified volume and cost of one compact trial on a cube](../BH/Reserves.lean#L1325)
- [Simultaneous exponential suppression of particle deficits in disjoint cubes](../BH/Reserves.lean#L1465)
- [A simultaneous lower-tail test for compact profiles](../BH/Reserves.lean#L1687)
- [The finite-difference cost of a clipped Gaussian](../BH/Reserves.lean#L1943)
- [Lattice Gaussian mass and Dirichlet bounds](../BH/Reserves.lean#L2074)
- [Pointwise Laplacian and edge estimates for the Gaussian trial](../BH/Reserves.lean#L2235)
- [Tilted upper bounds for the split walk](../BH/Reserves.lean#L2424)
- [Reflected endpoint comparison on periodic intervals](../BH/Reserves.lean#L2527)
- [Total variation, translated maxima and smoothing with only local mass control](../BH/Reserves.lean#L2691)

### [PathTrace](../BH/PathTrace.lean) — Short-time path tests, canonical trace, and mesh limit

- [Finite product approximation for sub-Markov semigroups](../BH/PathTrace.lean#L14)
- [Exponential moments in the remaining-particle sectors](../BH/PathTrace.lean#L171)
- [Uniform energy cost of extracting any number of labelled particles](../BH/PathTrace.lean#L358)
- [Norms and full partition product of the auxiliary modes](../BH/PathTrace.lean#L472)
- [Comparison of a time slab with two endpoint tests and a reverse trace](../BH/PathTrace.lean#L668)
- [Splitting the canonical symmetric power by a labelled subset](../BH/PathTrace.lean#L864)
- [Exponential tilt of the extraction operators](../BH/PathTrace.lean#L1038)
- [A finite path-test bound by endpoint compression and canonical extraction](../BH/PathTrace.lean#L1177)
- [Schur normalization and a spatial majorant for the auxiliary trace](../BH/PathTrace.lean#L1297)
- [Lie product limit of independent random walks with the on-site contact](../BH/PathTrace.lean#L1412)
- [Finite trajectory ensembles with pairwise repulsion](../BH/PathTrace.lean#L1588)
- [Extracting marked paths under repulsive contacts](../BH/PathTrace.lean#L1768)
- [A finite representation on every equally spaced time partition](../BH/PathTrace.lean#L1995)
- [Trajectory observables and the contact measure on a time mesh](../BH/PathTrace.lean#L2126)
- [Integrable three-dimensional return kernels on the discrete time grid](../BH/PathTrace.lean#L2251)
- [Hereditary pools of marked labels and one-coordinate replacements](../BH/PathTrace.lean#L2364)
- [One-coordinate comparison under a rank constraint](../BH/PathTrace.lean#L2591)
- [Single-time insertions at arbitrary mesh points](../BH/PathTrace.lean#L2752)
- [Closing trajectories in the canonical ensemble](../BH/PathTrace.lean#L2870)
- [The equilibrium law at an interior cut and its product moments](../BH/PathTrace.lean#L3057)
- [Uniform Gibbs domination at every contact point of the mesh](../BH/PathTrace.lean#L3148)

### [Exposure](../BH/Exposure.lean) — Confined bridge contacts and three-time tests

- [Return probabilities for pinned trajectories](../BH/Exposure.lean#L14)
- [A comparison principle for paths confined throughout the time grid](../BH/Exposure.lean#L164)
- [Local mass bounds imply admissible endpoint costs](../BH/Exposure.lean#L321)
- [A padded path estimate with a localized trace remainder](../BH/Exposure.lean#L429)
- [Equilibrium exponential tests at a sharp time](../BH/Exposure.lean#L612)
- [Integrating one-time tests without an independence hypothesis](../BH/Exposure.lean#L734)
- [Time-dependent Laplace parameters and the exponential remainder](../BH/Exposure.lean#L824)
- [A simultaneous exponential bound for integrated occupation probes](../BH/Exposure.lean#L996)
- [Two endpoints, the return envelope and uniform quadrature costs](../BH/Exposure.lean#L1079)
- [Simultaneous contact tails on a quadrature grid](../BH/Exposure.lean#L1241)
- [Exposure to a prescribed background on a confined bridge](../BH/Exposure.lean#L1283)
- [Simultaneous lower deviations at separated Gaussian centers](../BH/Exposure.lean#L1389)
- [Extending a measured time interval by two free smoothing factors](../BH/Exposure.lean#L1543)
- [Separated translates of a single measured kernel](../BH/Exposure.lean#L1663)
- [Joint position tests at three times under the canonical path law](../BH/Exposure.lean#L1778)
- [Sharper pointwise caps from the Poisson mass function](../BH/Exposure.lean#L2112)

### [Pins](../BH/Pins.lean) — Pinned bridges and mark selection

- [Radial integration of a truncated three-dimensional Gaussian](../BH/Pins.lean#L13)
- [A sharp spherical tail estimate for lattice midpoints](../BH/Pins.lean#L148)
- [Translated and truncated Gaussian sums on the torus](../BH/Pins.lean#L320)
- [Tail bounds for outer positions from a Gaussian-weighted observation](../BH/Pins.lean#L559)
- [Simultaneous conditioning of the outer positions of a tagged particle](../BH/Pins.lean#L805)
- [Confined heat kernels at the two time scales used for insertion](../BH/Pins.lean#L1117)
- [Gaussian pin law uniform in the central cell](../BH/Pins.lean#L1293)
- [The anchored insertion mass compared to the donor mass](../BH/Pins.lean#L1426)
- [Normalized free bridges, support and contact costs](../BH/Pins.lean#L1590)
- [One grid for four arcs and their common target](../BH/Pins.lean#L1769)

### [TagTests](../BH/TagTests.lean) — Marked tests and reserve supply

- [A quantitative entropy budget with the outside configuration fixed](../BH/TagTests.lean#L13)
- [Lower deviations of the supply with two outer pins](../BH/TagTests.lean#L251)
- [Reversed trajectory ensembles and independent auxiliary marks](../BH/TagTests.lean#L519)
- [Resolving an exterior arc at the observation time](../BH/TagTests.lean#L686)
- [A uniform joint shortage estimate from one thousand replacements](../BH/TagTests.lean#L852)
- [Exact disintegration at fixed anchors](../BH/TagTests.lean#L983)
- [A uniform-in-location disintegration on cells and pairs](../BH/TagTests.lean#L1125)
- [Two-time law on the inner pair of marked bridges](../BH/TagTests.lean#L1288)
- [The free four-arc proposal and its repulsive cost](../BH/TagTests.lean#L1499)
- [A lower comparison for the labelled trajectory proposal](../BH/TagTests.lean#L1620)
- [Marginal envelope for either inner pin under proposal sampling](../BH/TagTests.lean#L1770)
- [Contact with one fixed path on the central arc](../BH/TagTests.lean#L1906)

### [ReplacementCosts](../BH/ReplacementCosts.lean) — Single-path replacement estimates and label pools

- [Comparison of the new marked contribution with the old one at fixed outside data](../BH/ReplacementCosts.lean#L13)
- [How the four arc tests behave under confined replacements](../BH/ReplacementCosts.lean#L247)
- [Iterated insertion at separated targets in the interacting ensemble](../BH/ReplacementCosts.lean#L454)
- [Integrating the three unobserved arcs](../BH/ReplacementCosts.lean#L668)
- [Uniform control of time slices and donor counts in the marked ensemble](../BH/ReplacementCosts.lean#L798)
- [Localized tests on separated families of four-arc paths](../BH/ReplacementCosts.lean#L987)
- [Simultaneous large-exposure exceptions over all admissible pins](../BH/ReplacementCosts.lean#L1130)
- [Uniform exponential lower tails for the available reserve](../BH/ReplacementCosts.lean#L1309)
- [The time-marginal density after averaging a proposal and a uniform endpoint](../BH/ReplacementCosts.lean#L1507)
- [Averaged contacts of inner bridges with independent uniform endpoints](../BH/ReplacementCosts.lean#L1693)
- [Many labels with controlled mutual exposure on every retained target](../BH/ReplacementCosts.lean#L1877)
- [Comparison between two pools by the quadratic mean](../BH/ReplacementCosts.lean#L2047)

### [TaggedGas](../BH/TaggedGas.lean) — Simultaneous resampling under pair interactions

- [One-site estimates under repulsive tilts](../BH/TaggedGas.lean#L13)
- [Separation of two histories and their common labels](../BH/TaggedGas.lean#L223)
- [Recovering deleted interactions in two overlapping resampling laws](../BH/TaggedGas.lean#L611)
- [Conditional second moment before integration over the endpoints](../BH/TaggedGas.lean#L895)
- [Averaging bilinear fees with two distinguished endpoint laws](../BH/TaggedGas.lean#L1132)
- [Distinguished particles and the common-label second moment](../BH/TaggedGas.lean#L1342)
- [Conditional comparison on a union of resampled path families](../BH/TaggedGas.lean#L1620)
- [Boundary fields and the two-path estimate on the full product space](../BH/TaggedGas.lean#L1962)
- [Exact endpoint replacement with a distinguished observation](../BH/TaggedGas.lean#L2258)
- [Weighted two-family bound with a common linear correction on tag positions](../BH/TaggedGas.lean#L2481)

### [PairedPaths](../BH/PairedPaths.lean) — Joint mark laws, inverse counts, and projected costs

- [Free reference laws conditional on the discrete marks and bridge ends](../BH/PairedPaths.lean#L14)
- [Exact decomposition of the physical two-segment weight by conserved data](../BH/PairedPaths.lean#L280)
- [Pair interaction averaged on the fibers and its finite range](../BH/PairedPaths.lean#L453)
- [Joint exponential moments of excess exposure, uniformly over inner bridge ends](../BH/PairedPaths.lean#L704)
- [Two-history comparison on the disintegrated interacting gas](../BH/PairedPaths.lean#L1093)
- [Retaining the squared local particle deficit in the tangent estimate](../BH/PairedPaths.lean#L1332)
- [Thermal averaging of translated deficit squares](../BH/PairedPaths.lean#L1529)
- [Sharing the energy budget between small particle numbers and the two free arcs](../BH/PairedPaths.lean#L1674)
- [Uniform relative entropy budget for the discrete marked laws](../BH/PairedPaths.lean#L1848)
- [Sharp entropy comparison after marginalizing the exterior observation](../BH/PairedPaths.lean#L2064)
- [The reference mark rate is independent of the site in a cell](../BH/PairedPaths.lean#L2267)
- [Transfer of simultaneous tests under the conditional independent path law](../BH/PairedPaths.lean#L2441)
- [A shared budget for simultaneous shortages in a partition](../BH/PairedPaths.lean#L2659)
- [Simultaneous exponential tests for cell marks](../BH/PairedPaths.lean#L2955)
- [Inverse moments of the number of marked particles in a cell](../BH/PairedPaths.lean#L3185)
- [Conditional mark probabilities given a two-time configuration](../BH/PairedPaths.lean#L3527)
- [Second moment after projection onto physical observations](../BH/PairedPaths.lean#L3834)

### [Coupling](../BH/Coupling.lean) — Connected region selection and common position marginals

- [Mean interaction of a free marked proposal with a fixed admissible proposal](../BH/Coupling.lean#L13)
- [Simultaneous concentration of sums of vectors with mutually exclusive marks](../BH/Coupling.lean#L285)
- [Empirical occupation profiles of the edge reservoirs](../BH/Coupling.lean#L596)
- [Adaptive choice of pools with a bound on the spatial mean of the surcharge](../BH/Coupling.lean#L834)
- [Transfer of simultaneous shortage and exposure estimates to the inner law](../BH/Coupling.lean#L1102)
- [Sampling one marked particle from each traversed edge](../BH/Coupling.lean#L1361)
- [Integrating shared label coincidences and weak repulsion on two edge sets](../BH/Coupling.lean#L1588)
- [Interaction and local fees for two deterministic assignments](../BH/Coupling.lean#L1831)
- [Connected edge sets and a movable distinguished observation](../BH/Coupling.lean#L2143)
- [Matching all tag positions to one common marginal](../BH/Coupling.lean#L2411)
- [One common distribution and its weighted second moments](../BH/Coupling.lean#L2622)

### [Grid](../BH/Grid.lean) — Nonuniform periodic partitions and detours

- [The joint alarm and toll law supplied by the inner films](../BH/Grid.lean#L13)
- [A physical partition and its board of single cells and adjacent pairs](../BH/Grid.lean#L157)
- [Oriented slices of a path with signed transverse steps](../BH/Grid.lean#L673)
- [Connectivity, oriented circulation and bounded local multiplicity](../BH/Grid.lean#L1086)
- [A periodic transverse correction with bounded speed and separated test regions](../BH/Grid.lean#L1340)
- [Feasible paths and quantitative loss of endpoint or loop tests](../BH/Grid.lean#L1751)

### [Routes](../BH/Routes.lean) — Open and winding path intersections and passage intensities

- [Comparison of pair expenses along two adjusted paths](../BH/Routes.lean#L13)
- [Cost of a change of route at a specified post](../BH/Routes.lean#L517)
- [Intersection counts for one longitudinal slice under transverse translation](../BH/Routes.lean#L809)
- [Folded paths and localized bounds for three types of interaction](../BH/Routes.lean#L1069)
- [Exponential moment and transverse conditioning estimates for paired paths](../BH/Routes.lean#L1284)
- [An open path along any displacement on the discrete torus](../BH/Routes.lean#L1573)
- [Once-winding paths, reflection and exact direction frequencies](../BH/Routes.lean#L1862)
- [Conditional pair costs, including passages caused by a detour](../BH/Routes.lean#L2334)
- [Joint translations of paths and the deterministic cost bound](../BH/Routes.lean#L2541)

### [Displacements](../BH/Displacements.lean) — Tag replacement and condensation lower bound

- [Average excess of a translated pair of paths over the ordinary collision cost](../BH/Displacements.lean#L13)
- [Integrated payment for a pair, split into ordinary passes and diverted ones](../BH/Displacements.lean#L415)
- [Paired estimates for open paths and two adjacent faces of a cell](../BH/Displacements.lean#L771)
- [Moving one label and preserving the common distribution of the others](../BH/Displacements.lean#L1100)
- [Second moments for moving a marked tag with a spatial weight](../BH/Displacements.lean#L1478)
- [Transport between ordered endpoints with shared path data](../BH/Displacements.lean#L1757)
- [Uniform replacement-site experiment and its projected cost](../BH/Displacements.lean#L2078)
- [The uniform tag replacement pairs opposite endpoints exactly](../BH/Displacements.lean#L2311)
- [Condensation and off-diagonal order on every periodic cube](../BH/Displacements.lean#L2599)

### [Winding](../BH/Winding.lean) — Divergence-free currents, stiffness, and all-side conclusions

- [Linear interpolation of signed loop currents across nonuniform cells](../BH/Winding.lean#L13)
- [Both endpoints of a winding edge and the quadratic interpolation cost](../BH/Winding.lean#L243)
- [First moments of the interpolated charges under the canonical law](../BH/Winding.lean#L449)
- [Projection with signed transverse flows and a uniform resistance budget](../BH/Winding.lean#L674)
- [Conservation and physical one-step identities for symmetric observables](../BH/Winding.lean#L977)
- [Symmetrization gives a pointwise circulation without increasing its cost](../BH/Winding.lean#L1302)
- [A finite-volume circulation in the heat-kernel normalization](../BH/Winding.lean#L1479)
- [All side lengths and the fixed-temperature unit-filling corollary](../BH/Winding.lean#L1618)

### [Observables](../BH/Observables.lean) — Optical measures, model identities, linear response, and bulk limits

- [The optical measure, its Cauchy transform and its exact atom at zero frequency](../BH/Observables.lean#L13)
- [Optical limit points and persistence of the Drude atom at unit filling](../BH/Observables.lean#L211)
- [Complex symmetric tensors, Gibbs normalization and the response operators](../BH/Observables.lean#L431)
- [Linearized von Neumann equation and the optical boundary measure](../BH/Observables.lean#L696)
- [Thermodynamic bounds at arbitrary fixed target density](../BH/Observables.lean#L990)
