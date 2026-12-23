# Bose–Einstein Condensation, Superfluid Stiffness, and Optical Drude Weight in the Three-Dimensional Bose–Hubbard Model

We prove uniform Bose–Einstein condensation (BEC), off-diagonal long-range
order (ODLRO), superfluid stiffness, and a persistent optical Drude weight in
the standard single-orbital soft-core Bose–Hubbard model on every periodic
simple cubic lattice $\Lambda = (\mathbb Z / \ell \mathbb Z)^3$ of arbitrary
integer side length $\ell \ge 3$ and volume $V = \ell^3$:

$$
H_{\mathrm{phys}}
  = -t \sum_{\langle x, y \rangle} \bigl(b_x^\dagger b_y + b_y^\dagger b_x\bigr) +
    \frac{U}{2} \sum_{x \in \Lambda} n_x (n_x - 1),
$$

with uniform nearest-neighbor hopping $t > 0$ and on-site repulsion $U \ge 0$,
where each undirected nearest-neighbor bond $\langle x, y \rangle$ is counted
once and the constant chemical-potential term $-\mu N$ is omitted in the
canonical $N$-particle symmetric sector. The construction imposes no local
occupation cutoff, no parity restriction on $\ell$, and no half-filling or
particle–hole symmetry. Write $\rho = N / V$ for the particle density,
$g = U / t$ for the dimensionless interaction strength, and
$\mathcal T = k_B T_{\mathrm{phys}} / t$ for the dimensionless temperature.

Throughout the uniform parameter wedge

$$
\ell \ge 3, \qquad
0 < \rho \le 2, \qquad
0 < g \le 2^{-26}, \qquad
0 \le \mathcal T \le 2^{-18} g \rho,
$$

covering both the ground state ($\mathcal T = 0$) and strictly positive
temperatures up to the upper endpoint ($\mathcal T = 2^{-18} g \rho$), the
zero-momentum condensate fraction $q_0$, every entry of the one-body density
matrix $\gamma_{xy}^{(1)} = \langle b_x^\dagger b_y \rangle$, the superfluid
stiffness $\Upsilon_{j,\ell}$, and the two-sided optical Drude weight
$D_{j,\ell}$ satisfy

$$
q_0 \ge \frac{83}{100}, \qquad
\gamma_{xy}^{(1)} \ge \frac{33\rho}{50}, \qquad
2\rho \ge D_{j,\ell} \ge \frac{\Upsilon_{j,\ell}}{t} \ge \frac{161\rho}{100}
$$

for all sites $x, y \in \Lambda$ and axes $j \in \lbrace 0, 1, 2 \rbrace$
(combining [`BH.quantitative`](Challenge.lean#L253) with
[`BH.responses`](Challenge.lean#L200)). These bounds retain over $80\%$ of the
zero-temperature ideal Bose gas condensate fraction, stiffness, and Drude
weight ($q_0 = 1$, $D_{j,\ell} = \Upsilon_{j,\ell}/t = 2\rho$, proved in
[`BH.ideal`](Challenge.lean#L239)) and $66\%$ of uniform one-body coherence
($\gamma_{xy}^{(1)} = \rho$). On the exact same domain,
[`BH.uniform_order`](Challenge.lean#L245) records the bundled uniform bounds
$q_0 \ge 4/5$, $\gamma_{xy}^{(1)} \ge 3\rho/5$, and
$8\rho/5 \le \Upsilon_{j,\ell}/t \le D_{j,\ell} \le 2\rho$.

**Exact unit filling and order of limits.** Fix $t > 0$ and
$0 < g \le 2^{-26}$. Setting $N = \ell^3$ (exact commensurate unit filling,
$\rho = 1$) and holding the strictly positive temperature
$\mathcal T = g^2 / 2 > 0$ fixed, the finite-volume twist curvature and optical
conductivity boundary limit are taken first in each finite box. Sending
$\ell \to \infty$ through **all** integer side lengths $\ell \ge 3$ with
arbitrary site sequences $x_\ell, y_\ell \in \Lambda$ (including pairs at
diverging separation) and arbitrary coordinate directions $j_\ell$ yields

$$
\liminf_{\ell \to \infty} q_0 \ge \frac{4}{5}, \qquad
\liminf_{\ell \to \infty} \gamma_{x_\ell y_\ell}^{(1)} \ge \frac{3}{5}, \qquad
\frac{8}{5}
  \le \liminf_{\ell \to \infty} \frac{\Upsilon_{j_\ell, \ell}}{t}
  \le \liminf_{\ell \to \infty} D_{j_\ell, \ell}, \qquad
\limsup_{\ell \to \infty} D_{j_\ell, \ell} \le 2.
$$

Moreover, the unit-filling optical measures admit a vaguely convergent
subsequence, and **every** vague limit $\nu$ along any subsequence retains a
zero-frequency Drude atom satisfying $\nu(\lbrace 0 \rbrace) \ge 8/5$. For any
fixed target density $0 < r \le 2$ and fixed temperature
$0 \le \mathcal T \le 2^{-18} g r$, rounding the particle number upward to
$N_\ell = \lceil r \ell^3 \rceil$ gives analogous thermodynamic bounds with
$\rho_\ell \to r$.

[Independent specification](Challenge.lean) · [Proofs](Solution.lean) ·
[Proof guide](docs/Proof.md) · [Module index](docs/Modules.md) ·
[Verification](docs/Verification.md) · [Metadata](formalization.yaml) ·
[Citation](CITATION.cff)

## Verified theorems

All seventeen comparison targets listed in [comparator.json](comparator.json)
are closed propositions in the `BH` namespace. The independent specification in
[Challenge.lean](Challenge.lean) imports only `Mathlib` and places a single
intentional `by sorry` placeholder at each target theorem (while proving the
auxiliary Hermiticity lemma `H_hermitian` needed to define the eigenbasis). The
proof side builds independently from [BH/Model.lean](BH/Model.lean), assembles
all seventeen proofs in [Solution.lean](Solution.lean), never imports
`Challenge.lean`, contains no unfinished proofs, and depends solely on Lean's
three standard axioms (`propext`, `Classical.choice`, and `Quot.sound`).

| Theorem in `Challenge.lean` | Summary | Proof |
| --- | --- | --- |
| [`nonvacuity`](Challenge.lean#L140) | Verifies the lattice cardinality $(L+3)^3$, nonemptiness and binomial dimension $\binom{(L+3)^3 + N - 1}{N}$ of the $N$-particle symmetric sector, total occupation $N$, existence of configurations placing all $N$ bosons on any single site, and the isometric complex bijection from `Fock L N` onto the permutation-invariant subspace of labelled wavefunctions. | [Solution](Solution.lean#L19) |
| [`cubic_model`](Challenge.lean#L148) | Verifies that each nearest-neighbor step is nonzero and each undirected cubic-torus bond is counted once, identifies `physical` with the hopping plus on-site pair Hamiltonian, identifies `hop N x x` with the number operator $n_x$, identifies `(ann N x)ᵀ * ann N y` ($b_x^\dagger b_y$) with `hop (N+1) x y`, and establishes the bosonic commutators $[b_x, b_y^\dagger] = \delta_{xy} I$ and $b_x b_y = b_y b_x$ across adjacent particle-number sectors. | [Solution](Solution.lean#L29) |
| [`canonical`](Challenge.lean#L159) | Proves that `state L N g T` is positive semidefinite, has trace $1$, and has strictly positive matrix entries for all $\mathcal T \ge 0$; for $\mathcal T > 0$, identifies it with $e^{-H/\mathcal T} / \mathrm{Tr}(e^{-H/\mathcal T})$ and proves $F_{\mathrm{phys}}(0) = -t\mathcal T \log \mathrm{Tr}(e^{-H/\mathcal T})$. | [Solution](Solution.lean#L42) |
| [`ground_state`](Challenge.lean#L167) | Proves existence of a real strictly positive normalized ground eigenvector $v$ of $H$ attaining the complex Rayleigh-quotient minimum `free 0`, proves simplicity of the ground eigenspace over $\mathbb C$, and identifies `state L N g 0` with the rank-one projector $v v^{\mathsf T}$. | [Solution](Solution.lean#L52) |
| [`one_body`](Challenge.lean#L177) | For $N > 0$ and $\mathcal T \ge 0$, proves that the one-body density matrix $\gamma^{(1)}$ is positive semidefinite with trace $N$, diagonal $\rho$, strictly positive entries bounded by $\rho$, and translation invariance; identifies $q_0 \in [0, 1]$ with $\langle u_0, \gamma^{(1)} u_0 \rangle / N$ for $u_0(x) = V^{-1/2}$ and shows that $N q_0$ bounds every complex one-body Rayleigh quotient. | [Solution](Solution.lean#L63) |
| [`peierls`](Challenge.lean#L187) | Verifies Hermiticity, exact Peierls phase factors $e^{\pm ia}$, and positive real partition trace of the twisted Hamiltonian $H(a)$ for all $a \in \mathbb R$, computes its first and second derivatives $H'(0) = i\thinspace\texttt{skew}(j)$ and $H''(0) = \texttt{dia}(j)$, and proves $F_{\mathrm{phys}}'(0) = 0$ and differentiability of $F_{\mathrm{phys}}'$ at $\phi = 0$. | [Solution](Solution.lean#L77) |
| [`responses`](Challenge.lean#L200) | Proves $0 \le \Upsilon_{j,\ell}/t \le D_{j,\ell} \le 2\rho$, proves $D_{j,\ell} = \Upsilon_{j,\ell}/t$ at $\mathcal T = 0$, and establishes the exact finite-temperature identity separating $D_{j,\ell}$ from $\Upsilon_{j,\ell}/t$ by the equal-energy current matrix elements. | [Solution](Solution.lean#L93) |
| [`optics`](Challenge.lean#L210) | Proves nonnegativity of the Drude weight and every transition weight, identifies the zero-frequency atom $\mathcal M(\lbrace 0 \rbrace) = D$ and total mass $\mathcal M(\mathbb R) = \langle \texttt{dia}(j) \rangle / V \le 2\rho$, derives the Cauchy representation $\sigma(z) = \int \frac{i}{z - \omega}\thinspace d\mathcal M(\omega)$ for $\mathrm{Im} z > 0$, and proves $\lim_{\eta \downarrow 0} \eta \sigma(i\eta) = D$. | [Solution](Solution.lean#L105) |
| [`linear_response`](Challenge.lean#L221) | Proves that for $\mathrm{Im} z > 0$ the linearized von Neumann equation $z R = [H, R] + [J, P]$ has a unique solution $R$ in the occupation basis, expresses $\sigma(z)$ directly via $\mathrm{Tr}(J R)$, and proves the distributional boundary limit $\mathrm{Re}\sigma(\omega + i\eta) \to \pi\thinspace d\mathcal M(\omega)$ as $\eta \downarrow 0$ against every compactly supported continuous real test function. | [Solution](Solution.lean#L119) |
| [`cooling`](Challenge.lean#L232) | At fixed finite box $(L, N)$ and hopping $t > 0$, proves convergence of $\gamma_{xy}^{(1)}$, $\Upsilon_{j,\ell}/t$, and $D_{j,\ell}$ to their exact zero-temperature values as $\beta = \mathcal T^{-1} \to \infty$, together with the physical condensate fraction $q_0$ for $N > 0$ (in the vacuum sector $N = 0$, the denominator in `q` vanishes and Lean's $0 / 0 = 0$ convention returns `q L 0 g T = 0` identically for every temperature). | [Solution](Solution.lean#L132) |
| [`ideal`](Challenge.lean#L239) | At $g = 0$ and $\mathcal T = 0$ with $N > 0$, proves ground-state energy $-6N$ (in units of $t$), $q_0 = 1$, $\gamma_{xy}^{(1)} = \rho$, and $\Upsilon_{j,\ell}/t = D_{j,\ell} = 2\rho$. | [Solution](Solution.lean#L141) |
| [`uniform_order`](Challenge.lean#L245) | Main finite-volume theorem: for all $L, N \in \mathbb N$, $t > 0$, $0 < \rho \le 2$, $0 < U/t \le 2^{-26}$, and $0 \le \mathcal T \le (U/t)\rho / 2^{18}$, proves $q_0 \ge 4/5$, $\gamma_{xy}^{(1)} \ge 3\rho/5$, and $8\rho/5 \le \Upsilon_{j,\ell}/t \le D_{j,\ell} \le 2\rho$ for all $x, y$ and all directions $j$. | [Solution](Solution.lean#L148) |
| [`quantitative`](Challenge.lean#L253) | On the same parameter domain, establishes the sharpened uniform lower bounds $q_0 \ge 83/100$, $\gamma_{xy}^{(1)} \ge 33\rho/50$, and $\Upsilon_{j,\ell}/t \ge 161\rho/100$. | [Solution](Solution.lean#L160) |
| [`density_limit`](Challenge.lean#L259) | For any fixed target density $0 < r \le 2$, coupling $0 < g \le 2^{-26}$, and temperature $0 \le \mathcal T \le g r / 2^{18}$, proves $\rho_\ell \to r$ and the corresponding thermodynamic lower and upper limits along all integer side lengths using $N_\ell = \lceil r V \rceil$, with arbitrary moving sites and directions. | [Solution](Solution.lean#L167) |
| [`unit_filling`](Challenge.lean#L270) | Specializes the uniform bounds to exact unit filling $N = (L+3)^3$ ($\rho = 1$) at the fixed strictly positive temperature $\mathcal T = g^2/2 > 0$ for every $L \in \mathbb N$. | [Solution](Solution.lean#L179) |
| [`unit_limit`](Challenge.lean#L279) | Establishes the thermodynamic lower and upper limits along all integer side lengths at exact unit filling $N = (L+3)^3$ and fixed positive temperature $\mathcal T = g^2/2 > 0$ for arbitrary moving site pairs and directions. | [Solution](Solution.lean#L190) |
| [`bulk_optical`](Challenge.lean#L292) | At exact unit filling and fixed positive temperature $\mathcal T = g^2/2 > 0$, proves the existence of a vaguely convergent subsequence of the optical measures and shows that every vague subsequential limit $\nu$ satisfies $\nu(\lbrace 0 \rbrace) \ge 8/5$. | [Solution](Solution.lean#L204) |

## Reading the specification

Throughout [Challenge.lean](Challenge.lean), the natural parameter `L : ℕ`
encodes the physical side length $\ell = L + 3 \ge 3$, so all integer side
lengths at least three (including $\ell = 3$ and odd sizes) are covered.

| Component | Meaning |
| --- | --- |
| [Lattice and symmetric Fock sector](Challenge.lean#L22) | `Axis := Fin 3` indexes the three coordinate directions, and `Site L := Axis → ZMod (L + 3)` is the periodic cubic torus of cardinality $V = (L + 3)^3$. `Fock L N := Sym (Site L) N` indexes unordered multisets of $N$ sites with unrestricted local occupation (`0` to `N`). The matrix `B L N` maps each multiset to its normalized orbit sum over all $N$-tuples in `Labels L N`. |
| [Hamiltonian and ladder matrices](Challenge.lean#L43) | `hop N x y` compresses $\sum_{i=1}^N \lvert x \rangle_i \langle y \rvert_i$ to `Fock L N`. Summing nearest-neighbor hops along axis $j$ yields `forward`, the diamagnetic kinetic operator `dia = forward + forwardᵀ`, and the real skew-symmetric matrix `skew = forwardᵀ - forward` (so $J = i\thinspace\texttt{skew}$ is the Hermitian current). `H L N g` equals $H_{\mathrm{phys}} / t$ with dimensionless repulsion $g = U / t$, `physical L N t U` restores the hopping scale $t$, and `ann N x` is the rectangular annihilation matrix from `Fock L (N + 1)` to `Fock L N`. |
| [Peierls twist and stiffness](Challenge.lean#L62) | `twisted L N g j a` attaches the Peierls phase $a = \phi / \ell$ to each bond along direction $j$, giving total twist $\phi$ around the torus. At $\mathcal T > 0$, `free` evaluates $-\mathcal T \log \mathrm{Re}\mathrm{Tr}(e^{-A/\mathcal T})$; at $\mathcal T = 0$, it evaluates the lowest complex Rayleigh quotient `bottom A`. Multiplying by $t$ gives `freePhysical`, and `stiffness` computes $\Upsilon_{j,\ell} = \ell^2 F_{\mathrm{phys}}''(0) / V$. |
| [Canonical state and one-body kernel](Challenge.lean#L87) | At zero twist, `H L N g` is real symmetric (`H_hermitian`), with real orthonormal eigenbasis `modes` and eigenvalues `energies`. `state L N g T` is the canonical Gibbs density matrix for $\mathcal T > 0$ and the normalized lowest spectral projector for $\mathcal T = 0$. The one-body density matrix is `gamma N g T x y = avg g T (hop N x y)`, and for $N > 0$ the condensate fraction is `q L N g T = (∑ x, ∑ y, gamma N g T x y) / (volume L * N)` (in the vacuum sector $N = 0$, the denominator vanishes and Lean's division-by-zero convention $0 / 0 = 0$ returns `q L 0 g T = 0` for all $\mathcal T$). |
| [Optical measure, conductivity, and vague limits](Challenge.lean#L105) | Working in hopping units ($\hbar = 1$, unit charge, frequencies in units of $t$), `optical` defines the two-sided measure $\mathcal M = D \delta_0 + \sum_{E_i \ne E_k} b_{ik} \delta_{E_k - E_i}$ with $b_{ik} = \frac{p_i - p_k}{V(E_k - E_i)} \lvert J_{ik} \rvert^2$ summed over ordered pairs and $D = \langle \texttt{dia}(j) \rangle / V - \sum_{E_i \ne E_k} b_{ik}$. `conductivity` defines the spatially uniform response $\sigma(z)$ for $\mathrm{Im} z > 0$, and `Spectra.Converges` defines vague convergence against all compactly supported continuous real functions. |

At strictly positive temperature, [`BH.responses`](Challenge.lean#L200)
separates the optical Drude weight from the static superfluid stiffness by the
exact nonnegative contribution of equal-energy current matrix elements:

$$
D_{j,\ell} - \frac{\Upsilon_{j,\ell}}{t}
  = \frac{1}{V \mathcal T} \sum_{E_i = E_k} p_i \lvert J_{ik} \rvert^2 \ge 0.
$$

In the ground state ($\mathcal T = 0$), simplicity of the ground level forces
the diagonal current matrix element to vanish, so $D_{j,\ell} = \Upsilon_{j,\ell}/t$
exactly. At finite volume and $\mathcal T > 0$ the two quantities can differ,
although our lower bound $161\rho/100$ (and hence $8\rho/5$) applies uniformly
to both.

## How the proof works

The central analytical difficulty is obtaining bounds that do not deteriorate as
the box size $\ell$ grows at fixed density and fixed positive temperature.
Set $u = g\rho$, correlation length $h = u^{-1/2}$, and correlation-volume
particle count $B_{\ast} = \rho h^3 = h / g$. Under $0 < g \le 2^{-26}$ and
$0 < \rho \le 2$, we have $h \ge 5700$ and $B_{\ast} \ge 3.8 \times 10^{11}$; at
positive temperature $0 < \mathcal T \le 2^{-18} g \rho$, we also have
$\beta = \mathcal T^{-1} \ge 2^{18} h^2$. The proof branches at $\ell = 800 h$
with no upper volume bound, parity restriction, or positive lower bound on
$\rho$:

1. **Small-box regime ($\ell \le 800 h$).** Combining a Neumann box
   decomposition (with a cube-occupation weight that preserves arbitrarily
   large site occupations), explicit cosine-basis eigenvalue sums, and a
   canonical entropy bound controls the total kinetic excess $K \le 4 g^2 \rho N$.
   Since $\ell^2 g \le h^2 / 100$ in this regime, direct finite-box path and
   coordinate-line resistance estimates yield both $q_0 \ge 83/100$ and
   $\Upsilon_{j,\ell}/t \ge 161\rho/100$ directly.
2. **Large-box regime ($\ell \ge 800 h$): local density and particle reserves.**
   To avoid $\ell^2$ growth, the proof derives uniform canonical free-energy
   increments across adjacent particle-number sectors, establishes a uniform
   one-site density cap $\langle n_x \rangle_w \le 1.01\rho$ under weak external
   potentials $\lvert w \rvert \le u / 10^5$, and proves simultaneous
   exponential lower-tail bounds on separated truncated-Gaussian particle
   reserves without assuming spatial independence.
3. **Discrete-mesh path traces and marked bridges.** Using a finite time-mesh
   Lie product limit of independent lattice walks weighted by on-site pair
   contacts, symmetric-power extraction controls short-time path tests with
   exponentially discounted auxiliary modes. Conditioning on two outer anchor
   points around an observation cut isolates large pools of marked particles
   with controlled mutual contact costs, while simultaneous depletion and excess
   exposure events decay exponentially in the number of separated regions.
4. **Multiscale displacements, detours, and paired second moments.** Partitioning
   each axis into cells of width $r$ or $r + 1$ ($\approx h/4$, handling odd
   side lengths without discarding sites), open and once-winding paths of cells
   are randomized using multiscale transverse displacements and periodic
   Lipschitz detours around depleted regions. A two-history conditional
   resampling inequality bounds the second moment of paired path likelihood
   ratios uniformly in the path length, and projecting back onto physical
   two-time configurations transfers these bounds to configuration-space
   weights.
5. **Condensation, stiffness, zero temperature, and bulk limits.** For the
   condensate fraction, a uniform midpoint replacement along open paths pairs
   opposite endpoints with exact cancellation of the antisymmetric error, giving
   $q_0 \ge 83/100$ and hence $\gamma_{xy}^{(1)} \ge (2q_0 - 1)\rho \ge 33\rho/50$
   via a translation-invariant Gram inequality. For the superfluid stiffness,
   linearly interpolating signed loop currents across nonuniform cells and
   symmetrizing over particle labels yields a pointwise divergence-free
   circulation in configuration space; substituting it into a two-time
   configuration-space curvature inequality eliminates all gradient terms and
   proves $\Upsilon_{j,\ell}/t \ge 161\rho/100$. Fixed-volume cooling
   ($\beta \to \infty$) transfers all bounds to $\mathcal T = 0$, while
   compactifying the optical measures on the extended real line proves vague
   subsequential convergence and persistence of the zero-frequency atom at unit
   filling.

See [docs/Proof.md](docs/Proof.md) for a detailed section-by-section roadmap
with direct links to the Lean lemmas, and [docs/Modules.md](docs/Modules.md)
for a dependency-ordered index of all 21 implementation modules under `BH/`.

## Scope and background

The main theorems establish explicit sufficient conditions for condensation,
off-diagonal long-range order, superfluid stiffness, and a persistent optical
Drude weight. They do not locate critical temperatures or phase boundaries,
prove uniqueness of the thermodynamic limit of equilibrium states or optical
measures, determine a pointwise zero-frequency DC limit for the regular part of
the optical conductivity, interchange the thermodynamic limit with cooling or
optical boundary limits, or treat permutation cycle-length distributions. All
constants are proved analytically in Lean using exact rational arithmetic; no
floating-point approximation, Monte Carlo simulation, or numerical
diagonalization enters any proof.

Background and related references consulted for physical conventions, prior
context, and methodological lineage (none is assumed as a dependency; all
estimates are proved self-contained in Lean):

* **J. K. Freericks and H. Monien (1996)**, *Strong-coupling expansions for the
  pure and disordered Bose–Hubbard model*, Phys. Rev. B **53**, 2691–2700
  ([DOI](https://doi.org/10.1103/PhysRevB.53.2691),
  [arXiv:cond-mat/9508101v1](https://arxiv.org/abs/cond-mat/9508101v1), p. 2,
  Eq. (1)): standard soft-core Bose–Hubbard Hamiltonian with hopping and
  on-site interaction (here taken disorder-free, with uniform nearest-neighbor
  hopping and fixed particle number). No strong-coupling expansion from this
  paper is used.
* **G. Majumder and A. Garg (2016)**, *Drude weight in hard core Boson systems:
  possibility of a finite temperature ideal conductor*, Phys. Rev. B **94**,
  134508 ([DOI](https://doi.org/10.1103/PhysRevB.94.134508),
  [arXiv:1602.03687v3](https://arxiv.org/abs/1602.03687v3), pp. 2–3, Eqs. (3)
  and (6)): discusses the distinction between static superfluid stiffness and
  the spatially uniform optical Drude weight for hard-core lattice bosons. Here
  both quantities and their exact finite-temperature difference are derived
  directly for the soft-core canonical model; no numerical result enters any
  proof.
* **F. J. Dyson, E. H. Lieb, and B. Simon (1978)**, *Phase transitions in
  quantum spin systems with isotropic and nonisotropic interactions*, J. Stat.
  Phys. **18**, 335–383 ([DOI](https://doi.org/10.1007/BF01106729)): classical
  reflection-positivity and infrared-bound benchmark for three-dimensional
  hard-core lattice bosons at average half filling on even bipartite lattices.
  Soft-core occupancy, unit filling, and odd side lengths lie outside that
  symmetry; no theorem from this paper is assumed.
* **I. Benjamini, R. Pemantle, and Y. Peres (1998)**, *Unpredictable paths and
  percolation*, Ann. Probab. **26**, 1198–1211
  ([DOI](https://doi.org/10.1214/aop/1022855749), Theorem 1.3): probabilistic
  background for multiscale unpredictable paths used to randomize long
  trajectories. The finite-torus path ensembles here are constructed and
  bounded directly in Lean.
* **D. P. Sankovich (2018)**, *Proof of Bose condensation for weakly
  interacting lattice bosons*, J. Phys. Commun. **2**, 105015
  ([DOI](https://doi.org/10.1088/2399-6528/aae551)): studies weak-coupling
  condensation for soft-core lattice bosons in the grand-canonical ensemble via
  local Gaussian domination. Here we work in a fixed canonical sector without
  assuming ensemble equivalence.
* **D. Goel (2026)**, *Bose-Einstein condensation proved in the 3D
  Bose-Hubbard model at low filling and temperature for every on-site
  repulsion*, [Hexagon 2612.04104v2](https://hexagonmath.org/2612.04104v2)
  (Theorems A, A', and Corollary 8.1): proves canonical BEC and a cell-averaged
  one-body lower bound for every fixed $g \ge g_0$ at sufficiently low filling
  and side length above a threshold depending on the filling and $g_0$, as well
  as a grand-canonical bound at small chemical potential. There is overlap with
  our weak-repulsion regime at low filling; here we restrict to
  $0 < g \le 2^{-26}$ and prove explicit pointwise ODLRO, superfluid stiffness,
  and optical Drude-weight bounds across $0 < N/V \le 2$ (including exact unit
  filling $N = V$) for every integer $\ell \ge 3$.
* **I. D'Ambrosio (2026)**, *Bose-Einstein condensation implies static
  superfluidity in the Bose-Hubbard model*,
  [Hexagon 2612.05908v2](https://hexagonmath.org/2612.05908v2) (Theorem 2(a)):
  derives a positive lower limit for the static transverse stiffness in the
  grand-canonical Bose–Hubbard model from a grand-canonical condensation
  hypothesis. Here we bound both condensation and Peierls curvature directly at
  fixed $N$ without assuming ensemble equivalence, and also prove the optical
  Drude weight.
* **OpenAI (September 27, 2026)**, *A density-uniform condensate bound for
  dilute Bose gases*, OpenAI Math Release preprint
  ([GitHub, revision `231fff3d8465`](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/A-density-uniform-condensate-bound-for-dilute-Bose-gases-September-27-2026/paper.pdf),
  Sections 3–10): methodological background for local reserve control,
  Lipschitz detours, cyclic role exchanges, and paired-path comparisons in
  dilute continuum Bose gases. Our large-box proof adapts related ideas to the
  discrete cubic lattice and extends them to a pointwise divergence-free
  configuration-space current for the two-time variational stiffness bound,
  proving all estimates self-contained in Lean with no external result assumed.

## Verification

Verification requires Lean 4.36.0 and the pinned Mathlib v4.36.0 specified in
[lean-toolchain](lean-toolchain) and [lake-manifest.json](lake-manifest.json),
together with Git, Bash, `elan`, and Python 3.11 or newer. From the repository
root, fetch the pinned Mathlib cache once and run the single-pass verification
and dual-kernel comparison scripts:

```sh
python3 -B scripts/check.py --manifest
export PATH="$HOME/.elan/bin:$PATH"
export LEAN_NUM_THREADS=1 LEAN_IMPORT_WORKERS=1 OMP_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONHASHSEED=0
lake exe cache get
VERIFY_JOBS=2 ./scripts/verify.sh
./scripts/compare.sh
```

The offline command `python3 -B scripts/check.py --manifest` checks the SHA-256
fingerprints of all 25 Lean files and 11 verification support files against
[docs/verification/sources.sha256](docs/verification/sources.sha256) without
invoking Lean. [`scripts/verify.sh`](scripts/verify.sh) audits package metadata,
the canonical Apache-2.0 license text, pinned dependency checkouts, `module`
headers, file-size and line-count limits, prohibited tokens, and import-graph
reachability; performs a single clean build of `Challenge` and `Solution` (and
all 21 `BH/` modules) from an empty build directory; checks
[Axioms.lean](Axioms.lean) in parallel with seventeen independently restated
theorems in a fresh namespace; and executes
[`scripts/Interface.lean`](scripts/Interface.lean) to audit every local kernel
declaration and compare all 42 named model declarations.
[`scripts/compare.sh`](scripts/compare.sh) validates the committed
[comparator.json](comparator.json) (which omits `external_kernels`, as required
for Palomar submission), writes a temporary configuration enabling
`con-ron --jobs=2 --verified`, and runs Lake Comparator so that both `con-ron`
and Lean's default kernel independently accept all seventeen targets. See
[docs/Verification.md](docs/Verification.md) for measured timings, memory usage,
platform details, and `PalomarSubmission` static-check records.

## Provenance, licensing, and Palomar preflight

This standalone Lean 4.36.0 repository is authored and maintained by Kou Misaki
(Sakana AI, [ORCID 0009-0002-7439-7066](https://orcid.org/0009-0002-7439-7066))
and released under the [Apache License 2.0](LICENSE). Under the author's
research direction and specification review, OpenAI Codex designed and
implemented the Lean proofs and verification scripts. The local Lake interface
diagnostic and source verification harness were adapted from the author's
companion Apache-2.0 repositories
[`square-interchange-lean`](https://github.com/takkyu2/square-interchange-lean)
and [`kitaev-gap-lean`](https://github.com/takkyu2/kitaev-gap-lean), following
the independent specification layout of
[`square-xy-bec-lean`](https://github.com/takkyu2/square-xy-bec-lean)
(Palomar entry `PALOMAR-2026-12-19-000307`). The checks reported here constitute
a local self-assessment and do not constitute independent peer review.

Citation metadata is provided in [CITATION.cff](CITATION.cff), and
[formalization.yaml](formalization.yaml) follows Palomar's v0.4 layout (written
in the JSON subset of YAML so both YAML parsers and `scripts/check.py` read it
directly). The manual GitHub Actions workflow
[`.github/workflows/palomar-preflight.yml`](.github/workflows/palomar-preflight.yml)
invokes `PalomarRegistry/PalomarSubmission` on `palomar-standard-v1` to run a
mechanical preflight prior to registry submission (which requires the repository
to be public).
