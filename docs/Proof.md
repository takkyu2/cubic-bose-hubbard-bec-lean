# Proof Guide: Bose–Einstein Condensation, Superfluid Stiffness, and Optical Drude Weight in the Three-Dimensional Bose–Hubbard Model

[Overview](../README.md) · [Independent specification](../Challenge.lean) ·
[Proofs](../Solution.lean) · [Module index](Modules.md) ·
[Verification](Verification.md)

This guide traces the complete mathematical argument proved in Lean 4 and links
each analytical step to the corresponding declaration under `BH/`. Every decimal
constant below denotes an exact rational number. Throughout, the physical cubic
side length is $\ell = L + 3$, the volume is $V = \ell^3$, the density is
$\rho = N / V$, the dimensionless coupling is $g = U / t$, and the dimensionless
temperature is $T = \mathcal T = k_B T_{\mathrm{phys}} / t$ (with $\beta = 1 / T$
when $T > 0$).

The core challenge is to obtain lower bounds that do not degrade as the box
volume grows at fixed density and fixed positive temperature. In small boxes
($\ell \le 800 h$), multiplying the kinetic energy by $\ell^2$ directly bounds
both the condensate depletion and the loss of superfluid stiffness. In large
boxes ($\ell \ge 800 h$), the argument selects a labelled particle and transports
it across a path of mesoscopic cells by exchanging roles with surrounding
particles along the route. Estimating the overlap between two independent
transport trials bounds the quadratic cost uniformly in the transport distance.
Applying this mechanism to open paths yields a lower bound on the zero-momentum
occupation, while applying it to once-winding paths yields a divergence-free
configuration-space current that bounds the twist curvature from below.

In the labelled path representation, a *label* refers to a particle index
$i \in \lbrace 1, \ldots, N \rbrace$ introduced to expand traces as sums over labelled
configurations; multiple labels may occupy the same lattice site. A *mark* (or
*tag*) records an auxiliary sampling label indicating a region where particle
roles may be exchanged. Even in Section 5, where adjacent particle-number
sectors are compared, every sector sum is taken over the full symmetric bosonic
space.

## 1. Reading the proof from the top down

[`BH.uniform_order`](../Solution.lean#L148) deduces $N > 0$ from $\rho > 0$, sets
$g = U / t$, and invokes [`all_sides`](../BH/Winding.lean#L1665) using
$t (U / t) = U$ for $t > 0$. Every internal length scale, cell partition, trial
path family, and divergence-free current is constructed inside the proof and
requires no extra hypothesis in the public statements.

| Final estimate | Construction and hand-off |
| --- | --- |
| $q_0 \ge 83/100$ | [`Scale.condensation`](../BH/Displacements.lean#L2826) unifies positive and zero temperatures; at $T > 0$ it combines the small-box bound with [`City.condensate`](../BH/Displacements.lean#L2708). |
| $\gamma_{xy}^{(1)} \ge (2 q_0 - 1)\rho$ | [`gamma_lower`](../BH/Equilibrium.lean#L1168) writes the one-body kernel in Gram form with vectors $v_x$ and mean $\bar v$, expanding $\lVert v_x + v_y - 2\bar v \rVert^2 \ge 0$ using translation invariance. |
| $\Upsilon / t \ge 161\rho / 100$ | [`Scale.thermal_response`](../BH/Winding.lean#L1638) substitutes the configuration-space circulation into the two-time action inequality, and [`static_response`](../BH/Winding.lean#L1649) passes to $T = 0$. |
| $2\rho \ge D \ge \Upsilon / t$ | [`optical_identity`](../BH/Equilibrium.lean#L2271) isolates the equal-energy current terms, while [`optics`](../Solution.lean#L105) identifies the total mass and zero-frequency atom. |

At positive temperature, the proof introduces the common scales

$$
u = g \rho, \qquad
h = u^{-1/2}, \qquad
B_{\ast} = \rho h^3 = \frac{h}{g}.
$$

From $0 < g \le 2^{-26}$ and $0 < \rho \le 2$,
[`scale_exists`](../BH/KineticControl.lean#L1478) constructs $h \ge 5000$ with
$u h^2 = 1$, and [`bulk_floor`](../BH/TagTests.lean#L348) strengthens this to
$h \ge 5700$ and $B_{\ast} \ge 3.8 \times 10^{11}$. The temperature condition
$T \le 2^{-18} g \rho$ becomes $\beta \ge 2^{18} h^2$. (Here $B_{\ast}$ denotes the
correlation-volume particle number and is distinct from the basis-change matrix
`B`.) Boxes with $\ell \le 800 h$ are closed in Section 4, while boxes with
$\ell \ge 800 h$ use the multiscale construction of Sections 5 through 9. Neither
branch imposes an upper volume limit, a parity constraint on $\ell$, or a
positive lower bound on $\rho$.

## 2. Model identification and the two responses

In [Model](../BH/Model.lean) and [Equilibrium](../BH/Equilibrium.lean), each
column of `B` indexed by a multiset $M \in \mathrm{Fock}(L, N)$ equals
$1 / \sqrt{\mathrm{copies}(M)}$ on every labelled tuple $Y$ with `pack Y = M`
and zero elsewhere. These columns are orthonormal, and configurations sharing a
multiset differ solely by a label permutation. The
[complex image characterization](../BH/Observables.lean#L431) proves that the
complex range of `B` is the full permutation-invariant subspace of
$\mathbb C^{\Lambda^N}$.

Compressing the sum of single-particle matrix units produces
`hop N x y` $= B^{\mathsf T} \bigl(\sum_i \lvert x \rangle_i \langle y \rvert_i\bigr) B$.
Using [rectangular ladder products](../BH/Sectors.lean#L679), `BH.cubic_model`
identifies `hop` with $b_x^\dagger b_y$, shows that `hop N x x` is the diagonal
number operator $n_x$, and verifies the canonical bosonic commutation relations
with unrestricted local occupations $0, \ldots, N$. The $N = 0$ sector is
included in the structural theorems, while physical statements dividing by $N$
impose $N > 0$ (and in [`BH.cooling`](../Solution.lean#L132), which quantifies
over all $N \in \mathbb N$, the physical condensate-fraction cooling claim
applies to $N > 0$, whereas at $N = 0$ Lean's $0 / 0 = 0$ convention returns
`q L 0 g T = 0` identically for all $T$).

Strict positivity and simplicity of the ground state follow from
[configuration-graph connectivity](../BH/Equilibrium.lean#L277) and the
[Dirichlet form](../BH/Equilibrium.lean#L731). For Peierls phase $a = \phi / \ell$
per bond along axis $j$, the first derivative of $H(a)$ at $a = 0$ is
$J = i\thinspace\texttt{skew}(j)$ and the second derivative is `dia`. Energies are
measured in units of $t$. Since `stat` denotes the dimensionless free-energy
curvature with respect to the *per-bond* phase $a$, the
[chain rule](../BH/Equilibrium.lean#L2226) yields $\Upsilon / t = \texttt{stat} / V$.

* At $T > 0$, [differentiating the matrix exponential](../BH/Equilibrium.lean#L1335)
  in the eigenbasis produces the divided difference $(p_i - p_k) / (E_k - E_i)$
  on distinct-energy pairs and $\beta p_i$ on equal-energy pairs.
* At $T = 0$, [analyzing the simple lowest eigenvalue](../BH/Equilibrium.lean#L1784)
  and [differentiating the ground-state energy](../BH/Equilibrium.lean#L2009)
  establish genuine second differentiability without relying on Lean's default
  value of `deriv`.
* In [linear response](../BH/Observables.lean#L696), solving
  $z R = [H, R] + [J, P]$ for $\mathrm{Im} z > 0$ and inserting $R$ into
  the current trace automatically drops equal-energy pairs (where $p_i - p_k = 0$).
  Integrating the real part at $z = \omega + i\eta$ against any compactly
  supported continuous test function and sending $\eta \downarrow 0$ leaves a
  Poisson kernel of mass $\pi$ at each spectral line, yielding $\mathrm{Re}\sigma = \pi\thinspace d\mathcal M$
  and $D - \Upsilon / t = \beta \sum_{E_i = E_k} p_i \lvert J_{ik} \rvert^2 / V$
  for $T > 0$. At $T = 0$, simplicity of the real ground state forces $J_{00} = 0$,
  so the difference vanishes.

## 3. Reducing thermal curvature to a configuration-space variational bound

In [TwoTime](../BH/TwoTime.lean#L507), set $Z = \mathrm{Tr}(e^{-\beta H})$
and $v_s^M(Y) = (B e^{-s H})(Y, M)$. Both factors are strictly positive for
$0 < s < \beta$. Writing $\psi_s^M(Y) = \sqrt{v_s^M(Y) v_{\beta - s}^M(Y)}$,
the sum of $\psi_s^M(Y)^2$ over $(M, Y)$ equals $Z$. Let $\delta_{ia}$ shift
label $i$ by one lattice step in direction $a \in \lbrace 0, 1, 2 \rbrace$. For any family
of real functions $m_M$ on labelled configurations, define the configuration-space
action

$$
\mathcal C_j(s, m)
  = \sum_{M, a, i, Y} \psi_s^M(Y)\thinspace\psi_s^M(Y + \delta_{ia})
    \bigl(\mathbf 1_{a = j} + m_M(Y) - m_M(Y + \delta_{ia})\bigr)^2.
$$

Because $m_M$ is an arbitrary configuration-dependent potential, bounding
$\mathcal C_j(s, m)$ from below by duality requires a current whose pairing with
every discrete gradient vanishes. For $0 < r < \beta / 2$, the proof
[constructs a real matrix family](../BH/TwoTime.lean#L582) $R_r(s)$ in the
eigenbasis satisfying $R_r(r) = 0$ and

$$
\partial_s R_r(s) = \texttt{skew}(j)\thinspace e^{-s H} - H R_r(s).
$$

Writing $w_s^M(Y) = (B R_r(s))(Y, M)$ and introducing

$$
S_r(s) = \sum_{M, Y} v_{\beta - s}^M(Y) \frac{w_s^M(Y)^2}{v_s^M(Y)},
$$

[`squareMean_deriv`](../BH/TwoTime.lean#L841) expresses $\partial_s S_r(s)$ as a
production term minus the action evaluated at $m_M = w_s^M / v_s^M$. In
[`difference_deriv`](../BH/TwoTime.lean#L940), differentiating
$S_r(s) - S_r(\beta - s)$ adds the two time contributions; since $S_r(r) = 0$
and $S_r(\beta - r) \ge 0$, the
[endpoint increment is nonnegative](../BH/TwoTime.lean#L950).

Combining forward and backward steps shows via the
[bidirectional action bound](../BH/TwoTime.lean#L893) that the combined action
is at least $2 \mathcal C_j$. Sending the interior starting time $r \downarrow 0$
(which avoids endpoint division by zero) identifies the combined production term
in [`production_pair`](../BH/TwoTime.lean#L673) with $2 Z\thinspace\texttt{stat}$. For
any window margin $0 \le A \le \beta / 2$,
[`action_window`](../BH/TwoTime.lean#L1036) yields

$$
\Bigl[\ \mathcal C_j(s, m) \ge c \quad \text{for all } s \in (0, \beta) \text{ with } A \le s \le \beta - A \text{ and all } m\ \Bigr]
\;\Longrightarrow\;
2 c (\beta - 2 A) \le Z \beta\thinspace\texttt{stat}.
$$

It therefore suffices to construct a divergence-free current at each interior
time slice separately, with no need for time-independent currents or measurable
selection in $s$.

## 4. Global kinetic control and the small-box regime ($\ell \le 800 h$)

Set $K = \sum_j (2 N - \langle \texttt{dia}(j) \rangle)$,
$E_{\mathrm{tr}} = g N (N - 1) / (2 V)$, and $\epsilon = g^2 \rho N$. The shifted
Hamiltonian $H + 6 N$ is a sum of a nonnegative kinetic operator and the
repulsive on-site contact interaction. To bound the contact term on each embedded
Neumann cube $Q$ without imposing a site-occupation cutoff, the proof scales the
cube contact form by the cube-occupation weight
$\mathrm{cut}(C, N_Q) = \min(1, C / N_Q)$ for $N_Q = \sum_{x \in Q} n_x > 0$
(and $0$ when $N_Q = 0$) and applies
[`cut_tangent`](../BH/KineticControl.lean#L263),
$C n - (C / 2)^2 \le \mathrm{cut}(C, n)\thinspace n^2$,
retaining arbitrarily large site occupations.

1. Combining [`block_contact`](../BH/KineticControl.lean#L392) with an average
   over all torus translations embeds Neumann cubes of side
   $\min(\ell, \lfloor h / 2 \rfloor)$. Using an explicit
   [orthonormal cosine basis](../BH/KineticControl.lean#L1017) and
   [shell-by-shell inverse eigenvalue sums](../BH/KineticControl.lean#L1315),
   [`energy_lower`](../BH/KineticControl.lean#L1556) proves
   $\langle H \rangle + 6 N \ge E_{\mathrm{tr}} - 0.9\epsilon + K / 4$.
2. For any $w > 0$ with $w^2 \le a$,
   [`entropy_box`](../BH/KineticControl.lean#L1446) bounds the canonical entropy
   above by $a K + 7 V / (2 w^3)$. Comparing the partition function with the
   constant trial vector and choosing $a = h^2 / 8$, $w = h / 3$ in
   [`tight_kinetic`](../BH/Displacements.lean#L2763) gives $K \le 4\epsilon$.
3. When $\ell \le 800 h$, we have $\ell^2 g \le h^2 / 100$ and hence
   $\ell^2 K \le N / 25$. Applying
   [`condensate_cost`](../BH/TwoTime.lean#L1742), $8 N (1 - q_0) \le 3 \ell^2 K$,
   immediately yields the condensate bound.
4. For the stiffness, combining a
   [periodic coordinate-line resistance bound](../BH/TwoTime.lean#L1780) with
   the [heat-kernel boundary entropy estimate](../BH/KineticControl.lean#L1645)
   gives [`Scale.straight`](../BH/KineticControl.lean#L1805):

$$
\left(\frac{9}{5} N - \frac{9}{2} \ell^2 K\right) (\beta - 2 h^2)
  \le \beta\thinspace\texttt{stat} + 27 \ell^2 g N.
$$

Substituting the kinetic bound above into this inequality closes both lower
bounds in [`before_mesh`](../BH/Displacements.lean#L2795). From Section 5
onward we assume $\ell \ge 800 h$.

## 5. Uniform local density cap and simultaneous deficit bounds

In large boxes, factors of $\ell^2 K$ grow without bound. Instead, the proof
ensures a rich supply of particles in mesoscopic cells of scale $h$ and
resamples a subset of their paths. Define the shifted external-field Hamiltonian
in [`extH`](../BH/Sectors.lean#L29) as $H_N + 6 N + \sum_x w(x) n_x$, where
$H_N$ is `H` on the $N$-particle sector.

**Particle insertion and removal.** For real symmetric matrices $A, D$ of
possibly different dimensions and any rectangular matrix $C$,
[`Gibbs_change`](../BH/TwoTime.lean#L411) uses the tangent inequality for the
exponential in the eigenbases of $A$ and $D$ to prove

$$
(1 + \beta \mu) \langle C^{\mathsf T} C \rangle_A
  \le \beta \langle C^{\mathsf T} (D C - C A) \rangle_A +
    e^{\beta (\mu + F_A - F_D)} \langle C C^{\mathsf T} \rangle_D,
$$

where $F_A = -\beta^{-1} \log \mathrm{Tr}(e^{-\beta A})$.
[`quad_dyadic`](../BH/Sectors.lean#L2627) establishes a sector-by-sector local
quadratic contact bound on dyadic cubes of side $n$ with quadratic coefficient
$1 - 30 g + 28 g / n$, and [`increment_le`](../BH/LocalDensity.lean#L202) bounds
the canonical free-energy increment from $N$ to $N + 1$ by $1.001 u$ whenever
$\lvert w \rvert \le u / 50000$.

Specifically, taking $A$ and $D$ to be the external-field Hamiltonians on
sectors $N$ and $N + 1$, setting $\mu = F_D - F_A$ so the exponential factor
equals $1$, choosing a power of two $n = 2^k \in [h/4, h/2]$, and summing the
inequality over all translations $a$ of the
[translated cube creation sum](../BH/LocalDensity.lean#L25) $C_a$ gives
$(1 + \beta \mu) M_0 \le \beta C_0 + R_0$ in
[`insertion`](../BH/LocalDensity.lean#L59), where $M_0, C_0, R_0$ are the
translated sums of $\langle C_a^{\mathsf T} C_a \rangle_A$,
$\langle C_a^{\mathsf T}(D C_a - C_a A) \rangle_A$, and
$\langle C_a C_a^{\mathsf T} \rangle_D$. Writing $A_0 = n^6 N$, combining the
[kinetic lower bound](../BH/LocalDensity.lean#L145) on $M_0$, the
[quadratic contact and boundary upper bound](../BH/LocalDensity.lean#L160) on
$C_0$, and the [one-body bound](../BH/Sectors.lean#L2183) on $R_0$ yields

$$
M_0 \ge 0.9995 A_0, \qquad
C_0 \le 1.0002 A_0 u + \frac{u}{50000} M_0, \qquad
R_0 \le 2 A_0.
$$

Under $\beta u \ge 2^{17}$,
[`insert_arithmetic`](../BH/LocalDensity.lean#L191) deduces $\mu \le 1.001 u$.
In the reverse direction, [`ann_walk`](../BH/Sectors.lean#L1039) averages the
annihilation operator against the free lattice heat kernel.

**One-site density cap.** [`density_step`](../BH/LocalDensity.lean#L1486) shows
that a one-site density cap $M$ in sector $j$ implies a cap
$1.0095 \rho + 10^{-5} M$ in sector $j + 1$ (where $\rho = N / V$ is the target
sector density). Iterating across the admissible
particle-number range gives [`field_density`](../BH/LocalDensity.lean#L1631):
under $\lvert w \rvert \le u / 10^5$, every site satisfies
$\langle n_x \rangle_w \le 1.01 \rho$. Together with a particle-conserving
double commutator and an
[occupation-basis exponential test](../BH/LocalDensity.lean#L2148), this yields
two-sided local density control.

**Simultaneous lower tail on separated regions.** Using the periodic shortest
distance along each axis, define $p(x)$ as the three-axis product of the clipped
one-dimensional Gaussian $\max(\exp(-x_a^2 / (4 h^2)) - e^{-16}, 0)$, whose
support has half-width at most $8 h$ on each axis. For any separated set of
centers $I$ satisfying the hypothesis of
[`cloud_shortage`](../BH/Exposure.lean#L1526), writing $N_f = \sum_x f(x) n_x$,

$$
\Pr\left\lbrace\sum_{i \in I} N_{p(\cdot - c_i)^2} \le 1.7 B_{\ast} \lvert I \rvert\right\rbrace
  \le e^{-1.6 \times 10^{-7} B_{\ast} \lvert I \rvert}.
$$

This suppresses simultaneous particle deficits across arbitrarily many separated
regions without assuming independence.

## 6. Finite-box path traces and reserves

Write $Z_{\ast} = e^{-6 \beta N} Z$ for the partition function of $H + 6 N$.
[PathTrace](../BH/PathTrace.lean#L1412) defines the one-step discrete transfer
matrix

$$
P_\delta(X, Y)
  = e^{-g \delta (\mathrm{pairs}(X) + \mathrm{pairs}(Y)) / 2}
    \prod_{i = 1}^N p_\delta(X_i, Y_i),
$$

where $p_\delta$ is the single-particle lattice Laplacian heat kernel and
$\mathrm{pairs}(X)$ counts unordered pairs of distinct labels sharing a site.
Matching $P_0$ and the derivative at $\delta = 0$ and controlling nonnegative
row sums yields the entrywise Lie product limit of $P_{t/n}^n$ as $n \to \infty$
in [`mesh_limit`](../BH/PathTrace.lean#L1547). For every integer $n \ge 1$, the
discrete approximation is an exact finite sum; particle labels are introduced
solely for path expansion, and the
[closing matrix](../BH/PathTrace.lean#L2870) restores the symmetric canonical
trace.

### 6.1 Short-time path tests

Expanding a product of factors $1 + f$ over particle paths by the number
$k = 0, \ldots, N$ of marked labels separates the $k$ marked particles (where
dropping repulsion gives an upper bound) from the remaining $N - k$ interacting
particles. The operator [`extract`](../BH/PathTrace.lean#L937) splits the
symmetric sector into $(N - k)$- and $k$-particle sectors with factor
$\sqrt{\binom{N}{k}}$; appearing at both ends of the time slab, it avoids
overcounting label choices.

[`slab_step`](../BH/PathTrace.lean#L839) compares matrix traces in the
eigenbasis, [`grand_hsq`](../BH/PathTrace.lean#L645) bounds symmetric-power
Frobenius sums from the singular values of a contraction $R$, and
[`slab_discount`](../BH/PathTrace.lean#L442) inserts an exponential discount
$e^{-2000 k}$ in the auxiliary sector. For any time $r \le \beta / 2$ and
nonnegative one-body test kernel $C$, suppose the row and column sums of
$e^{1.01 u r} C$ are bounded respectively by positive functions $p, q'$
satisfying [`Mild`](../BH/PathTrace.lean#L280) with smoothness parameter $d > 0$
and common total sum bound $\sum_x p(x), \sum_y q'(y) \le S$, while the entries
satisfy $e^{1.01 u r} C(x, y) \le f(x) q'(y)$ for a nonnegative profile $f$.
Under $\beta d \ge 1000$,
[`slab_bound`](../BH/PathTrace.lean#L1383) proves

$$
\texttt{pathTest}(C)
  \le Z_{\ast} \exp\left(1.031 \rho S + 4 + 2 e^{-2000} \sum_x f(x)\right).
$$

This estimate drives both
[two-sided time smoothing](../BH/Exposure.lean#L550) and
[three-time position tests](../BH/Exposure.lean#L2074), and yields exponential
moments of time integrals [directly from single-time tests](../BH/Exposure.lean#L734)
without assuming independence across times.

### 6.2 Pinned bridges and shared observation cuts

[Reserves](../BH/Reserves.lean#L13) represents the one-dimensional lattice
walk as the difference of two Poisson variables, derives sharp Gaussian ratio
envelopes, and brackets the [central return probability](../BH/Reserves.lean#L426)
for $t \ge 250000$ by $0.281 \le \sqrt{t}\thinspace p_t(0) \le 0.283$. After
periodization and taking the three-axis product, the proof establishes
[reflection confinement](../BH/Exposure.lean#L164) and
[contact-time bounds](../BH/Exposure.lean#L1283).

Around an observation slice $y$ at time $s$ (with $s, \beta - s \ge 2 h^2$), the
proof places a short bridge of duration $h^2 / 8$ on each side and an outer arc
of duration $11 h^2 / 8$ beyond it, so each outer anchor $x, z$ lies at time
distance $3 h^2 / 2$ from $y$. Three steps secure usable particle pools under
the full interacting weight:

1. Weighting $p(y)^2$ by the outer-anchor survival factor $1 - \mathrm{failure}(x, z)$
   defines [`donor`](../BH/TagTests.lean#L268). The
   [outer-anchor loss](../BH/Pins.lean#L1099) is at most $0.0295 h^3$ under the
   free kernel. For any separated center set $I$,
   [`donor_supply`](../BH/TagTests.lean#L479) bounds the unnormalized mass of
   total supply below $0.94 B_{\ast} \lvert I \rvert$ by
   $4 Z_{\ast} \exp(4 - 6 \times 10^{-8} B_{\ast} \lvert I \rvert)$ on all sufficiently
   fine meshes.
2. Each mark region is either a single cell or the union of two adjacent cells,
   so at most $7$ regions cover any lattice site. By
   [`tint_identity`](../BH/TagTests.lean#L1183), in the free proposal with fixed
   inner-bridge endpoints $(u, v)$, the mark weight is independent of the
   observation site $y$ within the region; the interacting $y$-dependence is
   integrated afterward.
3. Within each region, the proof selects a hereditary pool of labels with
   controlled mutual contact exposure. [`Retains`](../BH/ReplacementCosts.lean#L561)
   requires an admissible insertion mass of at least $4/5$; iterating a
   [1,000-step single-label replacement comparison](../BH/TagTests.lean#L852)
   establishes [`pool_shortage`](../BH/ReplacementCosts.lean#L1473) with reserve
   threshold $B_{\ast} / (190 \times 10^6) \ge 2000$. After transferring the mark
   information to the short bridges, simultaneous depletion across any nonempty
   separated family $I$ has weight at most $8 Z_{\ast} e^{-294 \lvert I \rvert}$
   ([`depleted_all`](../BH/Coupling.lean#L1302)), and for either fixed
   half-bridge (before or after slice $s$), the unnormalized mixed moment of the
   product of excess-contact factors over $I$ is bounded by
   $8 Z_{\ast} e^{-3800 \lvert I \rvert}$
   ([`tax_all`](../BH/Coupling.lean#L1333)).

Neither exceptional bound assumes independence between distant regions; the
exponents linear in $\lvert I \rvert$ pay for the combinatorial entropy of
detours in Section 7.

## 7. Simultaneous marked resampling and projection

### 7.1 Nonuniform cell partition and role exchanges

Along each coordinate axis, set $m = 8 \lceil \ell / (2 h) \rceil$.
[`mesh_exists`](../BH/Grid.lean#L186) gives $m \ge 3200$ and
$0.249 h \le r = \lfloor \ell / m \rfloor \le h / 4$, partitioning the $\ell$
residues into $m$ cells of width $r$ or $r + 1$ (handling odd $\ell$ with no
remainder discarded, while $8 \mid m$ supports the auxiliary block division).
Each cell carries a single-cell mark together with adjacent-pair marks linking
it to its neighbors.

[`Board.split_sum`](../BH/PairedPaths.lean#L427) separates a marked trajectory
record $A$ into conserved exterior data $K$ (the unmarked paths together with
available mark types and anchor points) and an
[inner conditional sum](../BH/PairedPaths.lean#L420) given $K$, which is a
product of single-bridge free kernels multiplied by the exponentiated pairwise
path interaction $z(A) > 0$.

For a label subset $I$, let $E_{I, p}^A$ average the labels in $I$ independently
under $p_i$ while fixing $A$ outside $I$. The likelihood ratio used in
[`quotient`](../BH/TaggedGas.lean#L849) is

$$
Q_I(A) = \frac{E_{I, q}^A z}{E_{I, p}^A z},
$$

whose denominator is strictly positive and which satisfies
$E_{I, p}^A(z Q_I f) = E_{I, q}^A(z f)$ whenever $f$ depends only on data
outside $I$. The full [`likelihood`](../BH/TaggedGas.lean#L1848) conditions on
observed positions and incorporates the change of position law. For two
resampling sets written as disjoint unions $I \cup C$ and $J \cup C$,
[`Shield.paired`](../BH/TaggedGas.lean#L1085) splits the paired second moment
into unique-label factors, single-label partition ratios on $C$, and a bounded
global correction.

Given a connected path $S$ of adjacent-pair marks, selecting one label from each
mark region and cycling their observation positions along $S$ under fixed $K$
satisfies two key properties:

* **First-moment identity.** [`Table.charge_pay`](../BH/Coupling.lean#L2717)
  proves that for every test function invariant under simultaneous permutation
  of particle labels and positions, starting from any cell along $S$ produces
  the same joint law with the distinguished position uniform on the starting
  cell. Pairing with the reversed exchange cancels antisymmetric endpoint terms
  identically.
* **Second-moment bound.** To avoid accumulating interaction fees proportional
  to the total path length, [TaggedGas](../BH/TaggedGas.lean#L1920) isolates
  shared labels and nearby approaches between two resampling trials. Averaging
  over label choices, [`Table.charge_two`](../BH/Coupling.lean#L2759) yields an
  upper bound containing a factor

$$
1.026 \exp\bigl(5.72\thinspace\texttt{due} + \texttt{collisionCost}\bigr)
$$

alongside the nonnegative spatial test weights, where
[`due`](../BH/Coupling.lean#L2044) measures contact between distinguished marks
and nearby regions and [`collisionCost`](../BH/Coupling.lean#L1766) bounds label
coincidences and mutual contacts between candidates in nearby regions.

This quadratic estimate requires that every region's neighborhood be used at
most $619$ times per path and that supply remain above threshold along the path.
When supply suffices, [`team_rate`](../BH/Coupling.lean#L956) produces at least
$2000$ candidates with controlled mutual exposure. Introducing an adaptive
reserve-switch weight $R_k \in [0, 1]$,
[`risk_budget`](../BH/Coupling.lean#L1074) bounds the spatial integral of
$\sum_k \rho r^3 R_k$ over disjoint cell and pair regions by $0.000035\thinspace N Z_{\ast}$.

### 7.2 Multiscale path ensembles and Lipschitz detours

To control exponential moments of approaches between two long paths uniformly in
distance, the proof superposes independent finite uniform transverse
displacements at multiple longitudinal scales and
[rounds them to integer cell coordinates](../BH/ChoicesOfPaths.lean#L2888). For
open paths, the longest displacement coordinate serves as the longitudinal axis
and transverse fluctuations are folded back to
[fix both endpoints](../BH/Routes.lean#L1788). For once-winding paths, the
starting cell is averaged uniformly over translations.

At longitudinal separation $d \ge 2\thinspace\mathrm{span}_k$, undetermined transverse
displacements at scale $k$ can be averaged out. Given pointwise bound $a$ and
translation-sum bound $b$, [`rate`](../BH/ChoicesOfPaths.lean#L2655) takes the
minimum of $a$ and all eligible ratios $b / \mathrm{width}_k^2$. For $k \ge 6$,
each [eightfold increase in longitudinal span quadruples the transverse width](../BH/ChoicesOfPaths.lean#L2588).
Because the transverse slice is two-dimensional, the summed tail forms a
geometric series of ratio $8 / 4^2 = 1/2$, giving product bounds in
[`total_rate`](../BH/ChoicesOfPaths.lean#L2717) and
[`plain`](../BH/ChoicesOfPaths.lean#L3241), as well as the edge-conditioned
version [`anchored`](../BH/ChoicesOfPaths.lean#L3322).

Depleted regions depend solely on the conserved data $K$. Partitioning the
longitudinal axis into blocks of $264$ to $309$ cells, the proof constructs a
[periodic Lipschitz detour height](../BH/ChoicesOfPaths.lean#L106) changing by
at most $1$ between adjacent blocks, where every ascent requires a depletion
witness. Extracting separated witnesses and applying the simultaneous tail bound
of Section 6 shows in [`works_often`](../BH/ChoicesOfPaths.lean#L2050) that
failure of admissibility or endpoint conditions has probability at most
$10^{-32}$, while [`payment`](../BH/ChoicesOfPaths.lean#L1945) controls extra
detour exposure and [local multiplicity](../BH/Grid.lean#L1885) stays within
the budget of $619$.

### 7.3 Projecting back to physical two-time configurations

For a cell $x$, let $d_x = \rho \lvert x \rvert$ be its expected particle count,
let $z_x$ be the number of labels carrying its single-cell mark, and let $p$ be
the free-proposal mark rate, which satisfies $0.0397 \le p \le 0.045$ by
[`Principal.port`](../BH/PairedPaths.lean#L3217). Label selection introduces
inverse-count factors $p\thinspace d_x^2 / \max(z_x, f)$, where $f$ is the Section 6
reserve threshold; splitting $z_x$ into three regimes,
[`premium_bound`](../BH/PairedPaths.lean#L3497) bounds the weighted total fee
with coefficients $a, b, c \ge 0$ by $(1.0047 a + 0.00012 b + 0.003 c) N Z_{\ast}$.

Write $J(M, Y) = e^{-6 \beta N} \psi_s^M(Y)^2$ for the exact two-time physical
weight at slice $s$. On a sufficiently fine finite mesh,
[`stable_limit`](../BH/PairedPaths.lean#L3597) traps the projected marked weight
within $(1 \pm 10^{-8}) J$, while [`charge_bound`](../BH/PairedPaths.lean#L2021)
bounds the integrated relative entropy by $N Z_{\ast} / 4000000$ and
[`test_bias`](../BH/PairedPaths.lean#L3785) bounds the summed squared bias of
conditional mark probabilities relative to $p$ by $6 \times 10^{-8} N Z_{\ast}$.

Projecting a marked payment $W(A, i)$ (supported where label $i$ holds its
current cell's mark) onto $(M, Y, i)$ gives $w(M, Y, i)$ with quadratic cost

$$
Q(w) = \sum_{M, Y, i} \frac{w(M, Y, i)^2}{J(M, Y)}.
$$

Whenever the total mass is at least $0.9999 N Z_{\ast}$ and $p$ times the marked
second moment of $W$ is at most $(1 + e) N Z_{\ast}$,
[`mean_price`](../BH/PairedPaths.lean#L4117) establishes
$Q(w) \le (1.006 + 3.68 e) N Z_{\ast}$. Finally,
[`in_frame`](../BH/Displacements.lean#L2750) guarantees a finite mesh satisfying
all of these bounds at every interior time slice.

## 8. Open paths and the condensate fraction

Fix the midpoint $s = \beta / 2$. Write $a = e^{-3 \beta N} v_s^M(Y)$ and let
$b$ be the same heat-kernel entry after moving label $i$ to a target site $z$,
so $J(M, Y) = a^2$. Average uniformly over $z \in \Lambda$ and over the choice
of which end of the open path initiates the exchange.

By [`plain_pair`](../BH/Displacements.lean#L821), the paired trial bound is at
most $1.049 N Z_{\ast}$. Combining the endpoint cell weights yields
[`fresh`](../BH/Displacements.lean#L2219), whose
[total mass](../BH/Displacements.lean#L2225) is at least $0.9999 N Z_{\ast}$ and
whose [pre-projection second moment](../BH/Displacements.lean#L2283) satisfies
Section 7.3 with $e = 0.053$. The projected weight $w$ therefore satisfies

$$
\mathbb E \sum_{M, Y, i} w \ge 0.9999 N Z_{\ast}, \qquad
\mathbb E\thinspace Q(w) \le 1.202 N Z_{\ast}.
$$

Because $\tau = (b - a) / (b + a)$ is permutation-invariant and changes sign
when the move direction is reversed,
[`fresh_eval`](../BH/Displacements.lean#L2569) proves
$\mathbb E \sum w \tau = 0$. Meanwhile,
[`jumpPair_total`](../BH/Displacements.lean#L2674) gives
$\mathbb E \sum a b = N Z_{\ast} q_0$. Applying the
[pointwise scalar inequality](../BH/Displacements.lean#L2639)

$$
\frac{8}{5} (w + w\tau) \le \frac{16}{25} \frac{w^2}{a^2} + a b,
$$

summing, and dividing by $N Z_{\ast} > 0$ produces
$q_0 \ge 1.6 \times 0.9999 - 0.64 \times 1.202 = 0.83056$.
[`condensate`](../BH/Displacements.lean#L2708) records $q_0 \ge 83/100$; merging
with Section 4 then yields the entrywise bound
$\gamma_{xy}^{(1)} \ge (2 \cdot 83/100 - 1)\rho = 33\rho / 50$.

## 9. Winding paths and superfluid stiffness

Designate the chosen axis $j$ as longitudinal, fix an interior time slice $s$,
and average over paths winding once around the cell torus in direction $j$. For
the second-moment bound, two paths are conditioned simultaneously on traversing
specified oriented edges. Define the signed passage intensity $\lambda$ as the
uniform passage probability multiplied by the transverse cell count $m^2$. Along
the [longitudinal axis](../BH/Routes.lean#L2216), the forward intensity is $1$
and the backward intensity is $0$; along each transverse axis, the two opposite
intensities are [equal](../BH/Routes.lean#L2244) and satisfy an
[upper bound](../BH/Routes.lean#L2287) of at most $1/8$.

1. Combining both endpoints of a traversed edge with nonnegative weights summing
   to at most $1$, [`two_faces`](../BH/Displacements.lean#L1082) bounds the
   pre-projection quadratic coefficient by $1.051 \lambda^2 + 32 \times 10^{-11}$,
   which projects via [`receiptView_cost`](../BH/Winding.lean#L812) to at most
   $1.194 \lambda^2 + 2 \times 10^{-9}$.
2. Subtracting opposite orientations leaves a quadratic coefficient of at most
   $1.195$ in the [longitudinal estimate](../BH/Winding.lean#L865) and at most
   $0.013$ on each axis in the [transverse estimate](../BH/Winding.lean#L895)
   (using equal opposite intensities and $(u + v - 2\lambda J)^2 \ge 0$ to bound
   $(u - v)^2 / J$).
3. [Within-cell linear interpolation](../BH/Winding.lean#L43) connects opposite
   cell faces linearly in each coordinate and multiplies by $(r + 1)^2$ divided
   by the local transverse cell area so that flux conservation holds at every
   site even when cell widths alternate between $r$ and $r + 1$. Because this
   area factor lies in $[1, 1.0017]$, the squared
   [three-axis sum](../BH/Winding.lean#L959) has coefficient at most
   $1.004 (1.195 + 2 \cdot 0.013) \le 1.23$.
4. For permutation-invariant tests, the interpolated flow matches across every
   edge and has zero divergence at every site. Averaging over all label
   permutations yields [exact edge matching](../BH/Winding.lean#L1457) and
   [pointwise zero divergence](../BH/Winding.lean#L1463)
   without increasing the quadratic cost, allowing pairing against arbitrary
   real functions $m_M$.

Removing the shift $e^{-6\beta N}$ to restore the $Z$ normalization,
[`makes_loop`](../BH/Winding.lean#L1603) constructs a divergence-free
configuration-space current $k$ with total longitudinal throughput at least
$0.997 N Z$ and resistance

$$
\mathcal R(k)
  = \sum_{M, a, i, Y} \frac{k_M(a, i, Y)^2}{\psi_s^M(Y)\thinspace\psi_s^M(Y + \delta_{ia})}
  \le 1.2343 N Z.
$$

Completing the square in [`flux_dual`](../BH/KineticControl.lean#L2129) cancels
the gradient term identically. Choosing dual multiplier $4/5$ yields

$$
\mathcal C_j(s, m)
  \ge \left(2 \cdot \frac{4}{5} \cdot 0.997 - \left(\frac{4}{5}\right)^2 \cdot 1.2343\right) N Z
  \ge 0.8052 N Z.
$$

Returning to Section 3 with window margin $A = 2 h^2$, the temperature condition
$32768 A \le \beta$ allows [`circulation_static`](../BH/KineticControl.lean#L2171)
to conclude $\texttt{stat} \ge 1.61 N$, i.e., $\Upsilon_{j,\ell}/t \ge 161\rho/100$
in every coordinate direction $j$.

## 10. Zero temperature, thermodynamic limits, and bulk optical spectra

* **Cooling at fixed volume.** For $N > 0$ at fixed $(L, N)$,
  [`cooling`](../Solution.lean#L132) sends $\beta \to \infty$ to recover the
  zero-temperature values of $q_0$, $\gamma_{xy}^{(1)}$, $\Upsilon_{j,\ell}/t$,
  and $D_{j,\ell}$ (the Lean statement quantifies over all $N \in \mathbb N$; in
  the vacuum sector $N = 0$, the denominator of `q` vanishes and Lean's
  $0 / 0 = 0$ convention makes `q L 0 g T = 0` identically at every temperature,
  so the condensate-fraction clause there is convergence of the constant default
  value $0$). Shifting eigenvalues relative to the
  ground energy $E_0$, simplicity of the ground level implies
  $\beta e^{-\beta(E_i - E_0)} \to 0$ for every excited level while the ground
  diagonal current element vanishes, so the
  [equal-energy thermal correction disappears](../BH/TwoTime.lean#L1986) without
  requiring any volume-uniform spectral gap. Passing Sections 8 and 9 to
  $\beta \to \infty$ yields [`quantitative_bounds`](../BH/Winding.lean#L1673).
* **Arbitrary fixed target density.** [`density_limit`](../Solution.lean#L167)
  fixes $r \in (0, 2]$, $g \in (0, 2^{-26}]$, and $T \in [0, g r / 2^{18}]$, and
  sets $N_\ell = \lceil r V \rceil$. Since $r \le N_\ell / V \le 2$ and
  $N_\ell / V \to r$, every box remains admissible up to the upper temperature
  endpoint.
* **Exact unit filling.** [`unit_limit`](../Solution.lean#L190) sets $N = V$
  exactly in every box with fixed $g \in (0, 2^{-26}]$ and strictly positive
  temperature $T = g^2 / 2 \le g / 2^{18}$, taking lower and upper limits along
  all integer side lengths $\ell \ge 3$ with arbitrary moving sites and axes.
* **Bulk optical measures.** Each optical measure $\mu_\ell$ is defined and its
  boundary value taken in the finite box first. At unit filling,
  $\mu_\ell(\mathbb R) \le 2$, so applying the
  [extended-real compactification](../BH/Observables.lean#L270) (pushing half
  the measure forward to `EReal` and placing the remaining mass at $+\infty$)
  produces a sequence of Borel probability measures on `EReal`. Extracting a
  weakly convergent subsequence, restricting back to $\mathbb R$, and doubling
  gives vague convergence against all compactly supported continuous real
  functions. Because $\lbrace 0 \rbrace$ is closed, the lower bound $8/5$ on the
  zero-frequency atom persists in the limit;
  [`survives`](../BH/Observables.lean#L385) proves this persistence for every
  vaguely convergent subsequence, completing [`bulk_optical`](../Solution.lean#L204).
