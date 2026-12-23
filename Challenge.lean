module

public import Mathlib

/-!
# Canonical Bose–Hubbard gas on a periodic cubic lattice

The side is L+3 throughout. Columns of B are the normalized orbit sums
over all labellings of a multiset of N sites. Here g = U/t and T = kBT/t.
Energies, frequencies and D are in units of t. The physical Hamiltonian,
free energy and stiffness retain the factor t.
-/

@[expose] public section
noncomputable section

open Classical Matrix Filter Topology
open scoped ComplexConjugate

namespace BH

abbrev Axis := Fin 3
abbrev Site (L : ℕ) := Axis → ZMod (L + 3)
abbrev Labels (L N : ℕ) := Fin N → Site L
abbrev Fock (L N : ℕ) := Sym (Site L) N
abbrev Op (L N : ℕ) := Matrix (Fock L N) (Fock L N) ℝ
abbrev COp (L N : ℕ) := Matrix (Fock L N) (Fock L N) ℂ

def volume (L : ℕ) : ℝ := Fintype.card (Site L)
def rho (L N : ℕ) : ℝ := N / volume L
def step (L : ℕ) (j : Axis) : Site L := Pi.single j 1

variable {L N : ℕ}

def pack (X : Labels L N) : Fock L N := Sym.ofVector (List.Vector.ofFn X)
def occ (m : Fock L N) (x : Site L) : ℕ := (m : Multiset (Site L)).count x
def copies (m : Fock L N) : ℝ :=
  Fintype.card {X : Labels L N // pack X = m}
def B (L N : ℕ) : Matrix (Labels L N) (Fock L N) ℝ :=
  Matrix.of fun X m => if pack X = m then (Real.sqrt (copies m))⁻¹ else 0

/-- Sum of the N one-particle matrix units |x⟩⟨y|, restricted to symmetric tensors. -/
def hop (N : ℕ) (x y : Site L) : Op L N :=
  (B L N)ᵀ * (∑ i : Fin N, Matrix.of fun X Y : Labels L N =>
    if X i = x ∧ Function.update X i y = Y then (1 : ℝ) else 0) * B L N

def forward (L N : ℕ) (j : Axis) : Op L N :=
  ∑ x : Site L, hop N x (x + step L j)
def dia (L N : ℕ) (j : Axis) : Op L N := forward L N j + (forward L N j)ᵀ

/-- Multiply by i to obtain the Hermitian current. -/
def skew (L N : ℕ) (j : Axis) : Op L N := (forward L N j)ᵀ - forward L N j

def pairs (m : Fock L N) : ℝ :=
  (∑ x, (occ m x : ℝ) * (occ m x - (1 : ℝ))) / 2

def H (L N : ℕ) (g : ℝ) : Op L N :=
  diagonal (fun m => g * pairs m) - ∑ j, dia L N j
def physical (L N : ℕ) (t U : ℝ) : Op L N := t • H L N (U / t)

/-- Peierls phase a per bond along j, so the total twist is (L+3)a. -/
def twisted (L N : ℕ) (g : ℝ) (j : Axis) (a : ℝ) : COp L N :=
  (H L N g).map Complex.ofReal +
    ((1 - Real.cos a : ℝ) : ℂ) • (dia L N j).map Complex.ofReal +
    ((Real.sin a : ℂ) * Complex.I) • (skew L N j).map Complex.ofReal

variable {ι : Type} [Fintype ι] [DecidableEq ι]

/-- Lowest Rayleigh quotient of a Hermitian matrix. -/
def bottom (A : Matrix ι ι ℂ) : ℝ :=
  sInf {e | ∃ v : ι → ℂ, star v ⬝ᵥ v = 1 ∧ e = (star v ⬝ᵥ A *ᵥ v).re}
def free (T : ℝ) (A : Matrix ι ι ℂ) : ℝ :=
  if T = 0 then bottom A
  else -T * Real.log (NormedSpace.exp ((-(T : ℂ))⁻¹ • A)).trace.re

def freePhysical (L N : ℕ) (t U T : ℝ) (j : Axis) (φ : ℝ) : ℝ :=
  t * free T (twisted L N (U / t) j (φ / (L + 3 : ℝ)))
def stiffness (L N : ℕ) (t U T : ℝ) (j : Axis) : ℝ :=
  (L + 3 : ℝ)^2 * deriv (deriv (freePhysical L N t U T j)) 0 / volume L

theorem H_hermitian (L N : ℕ) (g : ℝ) : (H L N g).IsHermitian := by
  rw [IsHermitian, conjTranspose_eq_transpose_of_trivial, H, transpose_sub,
    diagonal_transpose, transpose_sum]
  simp only [dia, transpose_add, transpose_transpose, add_comm]

/-- Real orthonormal eigenvectors as columns, suitable at zero twist. -/
def modes (L N : ℕ) (g : ℝ) : Op L N :=
  (H_hermitian L N g).eigenvectorUnitary
def energies (L N : ℕ) (g : ℝ) : Fock L N → ℝ := (H_hermitian L N g).eigenvalues

def factor (E : ι → ℝ) (T : ℝ) (i : ι) : ℝ :=
  if T = 0 then (if ∀ k, E i ≤ E k then 1 else 0) else Real.exp (-E i / T)
def prob (E : ι → ℝ) (T : ℝ) (i : ι) : ℝ := factor E T i / ∑ k, factor E T k

/-- Gibbs state, with the normalized lowest spectral projector at T=0. -/
def state (L N : ℕ) (g T : ℝ) : Op L N :=
  modes L N g * diagonal (prob (energies L N g) T) * (modes L N g)ᵀ

def avg (g T : ℝ) (A : Op L N) : ℝ := (state L N g T * A).trace
def gamma (N : ℕ) (g T : ℝ) (x y : Site L) : ℝ := avg g T (hop N x y)

/-- The constant mode has amplitude 1/√V at every site. -/
def q (L N : ℕ) (g T : ℝ) : ℝ :=
  (∑ x : Site L, ∑ y, gamma N g T x y) / (volume L * N)
def line (E : ι → ℝ) (T : ℝ) (J : Matrix ι ι ℝ) (i k : ι) : ℝ :=
  if E i = E k then 0 else (prob E T i - prob E T k) / (E k - E i) * (J i k)^2

/-- Optical atom in the two-sided convention Re σ = π dM.
The sum runs over ordered pairs and omits all equal-energy transitions. -/
def drude (L N : ℕ) (g T : ℝ) (j : Axis) : ℝ :=
  let J := (modes L N g)ᵀ * skew L N j * modes L N g
  (avg g T (dia L N j) - ∑ i, ∑ k, line (energies L N g) T J i k) / volume L

/-- Rectangular annihilation matrix from N+1 to N particles. -/
def ann (N : ℕ) (x : Site L) : Matrix (Fock L N) (Fock L (N+1)) ℝ :=
  Matrix.of fun m n => if x ::ₛ m = n then Real.sqrt (occ m x + (1:ℝ)) else 0

open MeasureTheory

def transition (g : ℝ) (i k : Fock L N) := energies L N g k - energies L N g i
def strength (g T : ℝ) (j : Axis) (i k : Fock L N) :=
  line (energies L N g) T ((modes L N g)ᵀ * skew L N j * modes L N g) i k / volume L

/-- Two-sided optical measure in units of t, with Re σ = π dM. -/
def optical (L N : ℕ) (g T : ℝ) (j : Axis) : Measure ℝ :=
  ENNReal.ofReal (drude L N g T j) • Measure.dirac 0 +
    ∑ i : Fock L N, ∑ k, ENNReal.ofReal (strength g T j i k) • Measure.dirac (transition g i k)

/-- Spatially uniform current response for Im z > 0. -/
def conductivity (L N : ℕ) (g T : ℝ) (j : Axis) (z : ℂ) :=
  let J := (modes L N g)ᵀ * skew L N j * modes L N g
  let p := prob (energies L N g) T
  Complex.I / z * (↑(avg g T (dia L N j) / volume L) + ∑ i, ∑ k,
    ↑((p i - p k) * (J i k)^2 / volume L) / (z - transition g i k))

def Spectra.Converges (a : ℕ → Measure ℝ) (ν : Measure ℝ) :=
  ∀ f : CompactlySupportedContinuousMap ℝ ℝ,
    Tendsto (fun n => ∫ x, f x ∂a n) atTop (𝓝 (∫ x, f x ∂ν))

theorem nonvacuity (L N : ℕ) :
    Fintype.card (Site L) = (L+3)^3 ∧ Nonempty (Fock L N) ∧
    Fintype.card (Fock L N) = Nat.choose ((L+3)^3 + N - 1) N ∧
    (∀ m : Fock L N, ∑ x, occ m x = N) ∧ (∀ x : Site L, ∃ m : Fock L N, occ m x = N) ∧
    ((B L N).map Complex.ofReal)ᴴ * (B L N).map Complex.ofReal = 1 ∧
    ∀ f : Labels L N → ℂ, (∃ v, (B L N).map Complex.ofReal *ᵥ v = f) ↔
      ∀ (σ : Equiv.Perm (Fin N)) X, f (X ∘ σ) = f X := by sorry

theorem cubic_model (L N : ℕ) (t U : ℝ) (ht : 0 < t) :
    (∀ j, step L j ≠ 0) ∧ (∀ (x y : Site L) (j k : Axis),
      (x = y ∧ x + step L j = y + step L k ∨ x = y + step L k ∧ x + step L j = y) ↔
        x = y ∧ j = k) ∧
    physical L N t U = -(t • ∑ j, dia L N j) +
      diagonal (fun m => U/2 * ∑ x, (occ m x : ℝ) * (occ m x - (1 : ℝ))) ∧
    ∀ x y : Site L, hop N x x = diagonal (fun m => (occ m x : ℝ)) ∧
      (ann N x)ᵀ * ann N y = hop (N+1) x y ∧
      ann N x * (ann N y)ᵀ = hop N y x + (if x = y then (1 : ℝ) else 0) • 1 ∧
      ann N x * ann (N+1) y = ann N y * ann (N+1) x := by sorry

theorem canonical (L N : ℕ) (t U T : ℝ) (hT : 0 ≤ T) :
    let g := U/t
    let R := NormedSpace.exp ((-T⁻¹) • H L N g)
    (state L N g T).PosSemidef ∧ (state L N g T).trace = 1 ∧
    (∀ m n, 0 < state L N g T m n) ∧
    (0 < T → 0 < R.trace ∧ state L N g T = R.trace⁻¹ • R ∧
      ∀ j, freePhysical L N t U T j 0 = -(t*T) * Real.log R.trace) := by sorry

theorem ground_state (L N : ℕ) (g : ℝ) :
    ∃ e : ℝ, ∃ v : Fock L N → ℝ,
      (∀ j, free 0 (twisted L N g j 0) = e) ∧
      H L N g *ᵥ v = e • v ∧ v ⬝ᵥ v = 1 ∧ (∀ m, 0 < v m) ∧
      (∀ w : Fock L N → ℂ, e * (star w ⬝ᵥ w).re ≤
        (star w ⬝ᵥ (H L N g).map Complex.ofReal *ᵥ w).re) ∧
      (∀ w, (H L N g).map Complex.ofReal *ᵥ w = (e:ℂ) • w →
        ∃ r : ℂ, w = r • (Complex.ofReal ∘ v)) ∧
      ∀ m n, state L N g 0 m n = v m * v n := by sorry

theorem one_body (L N : ℕ) (g T : ℝ) (hn : 0 < N) (hT : 0 ≤ T) :
    let Γ := Matrix.of (gamma (L := L) N g T)
    let u := fun _ : Site L => (Real.sqrt (volume L))⁻¹
    Γ.PosSemidef ∧ Γ.trace = N ∧
    (∀ x y, Γ x x = rho L N ∧ 0 < Γ x y ∧ Γ x y ≤ rho L N ∧
      ∀ a, Γ (x+a) (y+a) = Γ x y) ∧
    q L N g T ∈ Set.Icc 0 1 ∧ (u ⬝ᵥ u = 1 ∧ q L N g T = (u ⬝ᵥ Γ *ᵥ u) / N) ∧
    ∀ w : Site L → ℂ, (star w ⬝ᵥ Γ.map Complex.ofReal *ᵥ w).re ≤ q L N g T * N * (star w ⬝ᵥ w).re := by sorry

open scoped Matrix.Norms.L2Operator in
theorem peierls (L N : ℕ) (t U T : ℝ) (hT : 0 ≤ T) (j : Axis) :
    let g := U/t
    let A := twisted L N g j
    (∀ a, (A a).IsHermitian ∧
      A a = (H L N g).map Complex.ofReal -
        ((Complex.exp (a * Complex.I) - 1) • (forward L N j).map Complex.ofReal +
         (Complex.exp (-(a:ℂ) * Complex.I) - 1) • (forward L N j)ᵀ.map Complex.ofReal) ∧
      ∃ z : ℝ, 0 < z ∧ (NormedSpace.exp ((-(T:ℂ))⁻¹ • A a)).trace = ↑z) ∧
    (HasDerivAt A (Complex.I • (skew L N j).map Complex.ofReal) 0 ∧
      HasDerivAt (deriv A) ((dia L N j).map Complex.ofReal) 0) ∧
    HasDerivAt (freePhysical L N t U T j) 0 0 ∧
    DifferentiableAt ℝ (deriv (freePhysical L N t U T j)) 0 := by sorry

theorem responses (L N : ℕ) (t U T : ℝ) (ht : 0 < t) (hT : 0 ≤ T) (j : Axis) :
    let g := U/t
    let E := energies L N g
    let J := (modes L N g)ᵀ * skew L N j * modes L N g
    0 ≤ stiffness L N t U T j / t ∧
    (stiffness L N t U T j / t ≤ drude L N g T j ∧ drude L N g T j ≤ 2*rho L N) ∧
    drude L N g 0 j = stiffness L N t U 0 j / t ∧
    (0 < T → drude L N g T j = stiffness L N t U T j / t +
      (∑ i, ∑ k, if E i = E k then prob E T i / T * (J i k)^2 else 0) / volume L) := by sorry

theorem optics (L N : ℕ) (g T : ℝ) (hT : 0 ≤ T) (j : Axis) :
    let μ := optical L N g T j
    0 ≤ drude L N g T j ∧ (∀ i k : Fock L N, 0 ≤ strength g T j i k) ∧
    μ {0} = ENNReal.ofReal (drude L N g T j) ∧
    μ Set.univ = ENNReal.ofReal (avg g T (dia L N j) / volume L) ∧
    μ Set.univ ≤ ENNReal.ofReal (2 * rho L N) ∧
    (∀ z : ℂ, 0 < z.im → conductivity L N g T j z = ∫ w, Complex.I / (z - w) ∂μ) ∧
    Tendsto (fun r : ℝ => (r:ℂ) * conductivity L N g T j (r * Complex.I))
      (𝓝[>] 0) (𝓝 (drude L N g T j : ℂ)) := by sorry

/-- Linear response in the occupation basis and the two-sided absorption spectrum. -/
theorem linear_response (L N : ℕ) (g T : ℝ) (hT : 0 ≤ T) (j : Axis) (z : ℂ) (hz : 0 < z.im) :
    let A := (H L N g).map Complex.ofReal
    let P := (state L N g T).map Complex.ofReal
    let J := Complex.I • (skew L N j).map Complex.ofReal
    let law := fun R : COp L N => z • R = A * R - R * A + (J * P - P * J)
    (∃! R, law R) ∧ (∀ R, law R → conductivity L N g T j z =
      Complex.I / z * ((↑(avg g T (dia L N j)) + (J * R).trace) / ↑(volume L))) ∧
    ∀ f : CompactlySupportedContinuousMap ℝ ℝ,
      Tendsto (fun r : ℝ => ∫ x : ℝ, f x * (conductivity L N g T j (x + r * Complex.I)).re)
        (𝓝[>] 0) (𝓝 (Real.pi * ∫ w, f w ∂optical L N g T j)) := by sorry

theorem cooling (L N : ℕ) (t U : ℝ) (ht : 0 < t) (j : Axis) :
    let g := U/t
    Tendsto (fun β => q L N g β⁻¹) atTop (𝓝 (q L N g 0)) ∧
    (∀ x y : Site L, Tendsto (fun β => gamma N g β⁻¹ x y) atTop (𝓝 (gamma N g 0 x y))) ∧
    Tendsto (fun β => stiffness L N t U β⁻¹ j / t) atTop (𝓝 (stiffness L N t U 0 j / t)) ∧
    Tendsto (fun β => drude L N g β⁻¹ j) atTop (𝓝 (drude L N g 0 j)) := by sorry

theorem ideal (L N : ℕ) (t : ℝ) (ht : 0 < t) (hn : 0 < N) (j : Axis) :
    free 0 (twisted L N 0 j 0) = -(6*N) ∧ q L N 0 0 = 1 ∧
    (∀ x y : Site L, gamma N 0 0 x y = rho L N) ∧
    stiffness L N t 0 0 j / t = 2*rho L N ∧ drude L N 0 0 j = 2*rho L N := by sorry

/-- All periodic sides L+3, at every integer particle number in the specified density range. -/
theorem uniform_order (L N : ℕ) (t U T : ℝ) (ht : 0 < t) (hρ : 0 < rho L N)
    (hr : rho L N ≤ 2) (hg : 0 < U/t) (hs : U/t ≤ 1/2^26) (hT : 0 ≤ T)
    (hu : T ≤ (U/t)*rho L N/2^18) :
    4/5 ≤ q L N (U/t) T ∧
    (∀ x y : Site L, 3 * rho L N / 5 ≤ gamma N (U/t) T x y) ∧
    ∀ j : Axis, 8 * rho L N / 5 ≤ stiffness L N t U T j / t ∧
      stiffness L N t U T j / t ≤ drude L N (U/t) T j ∧ drude L N (U/t) T j ≤ 2 * rho L N := by sorry

theorem quantitative (L N : ℕ) (t g T : ℝ) (hn : 0 < N) (hr : rho L N ≤ 2) (ht : 0 < t)
    (hg : 0 < g) (hs : g ≤ 1/2^26) (hT : 0 ≤ T) (hu : T ≤ g*rho L N/2^18) :
    83/100 ≤ q L N g T ∧ (∀ x y : Site L, 33*rho L N/50 ≤ gamma N g T x y) ∧
    ∀ j, 161*rho L N/100 ≤ stiffness L N t (t*g) T j / t := by sorry

/-- Any target density, with upward rounding of the particle number and T fixed. -/
theorem density_limit {t g T r : ℝ} (ht : 0 < t) (hg : 0 < g) (hs : g ≤ 1/2^26)
    (hr : 0 < r) (hu : r ≤ 2) (hT : 0 ≤ T) (hw : T ≤ g*r/2^18)
    (x y : (L : ℕ) → Site L) (j : ℕ → Axis) :
    let n := fun L => ⌈r * volume L⌉₊
    let S := fun L => stiffness L (n L) t (t*g) T (j L) / t
    let D := fun L => drude L (n L) g T (j L)
    Tendsto (fun L => rho L (n L)) atTop (𝓝 r) ∧
      4/5 ≤ liminf (fun L => q L (n L) g T) atTop ∧
      3*r/5 ≤ liminf (fun L => gamma (n L) g T (x L) (y L)) atTop ∧
      8*r/5 ≤ liminf S atTop ∧ liminf S atTop ≤ liminf D atTop ∧ limsup D atTop ≤ 2*r := by sorry

theorem unit_filling (L : ℕ) (t g : ℝ) (ht : 0 < t) (hg : 0 < g) (hs : g ≤ 1/2^26) :
    let n := (L+3)^3
    let T := g^2/2
    rho L n = 1 ∧ 0 < T ∧ 4/5 ≤ q L n g T ∧
    (∀ x y : Site L, 3/5 ≤ gamma n g T x y) ∧
    ∀ j, 8/5 ≤ stiffness L n t (t*g) T j / t ∧
      stiffness L n t (t*g) T j / t ≤ drude L n g T j ∧ drude L n g T j ≤ 2 := by sorry

/-- Fixed positive temperature, with arbitrary moving sites and directions. -/
theorem unit_limit {t g : ℝ} (ht : 0 < t) (hg : 0 < g) (hs : g ≤ 1/2^26)
    (x y : (L : ℕ) → Site L) (j : ℕ → Axis) :
    let T := g^2/2
    let n := fun L : ℕ => (L+3)^3
    let S := fun L => stiffness L (n L) t (t*g) T (j L) / t
    let D := fun L => drude L (n L) g T (j L)
    0 < T ∧
      4/5 ≤ liminf (fun L => q L (n L) g T) atTop ∧
      3/5 ≤ liminf (fun L => gamma (n L) g T (x L) (y L)) atTop ∧
      8/5 ≤ liminf S atTop ∧ liminf S atTop ≤ liminf D atTop ∧
      limsup D atTop ≤ 2 := by sorry

/-- Existence of a vague limit point and persistence of the optical atom in every such limit. -/
theorem bulk_optical {g : ℝ} (hg : 0 < g) (hs : g ≤ 1/2^26) (j : ℕ → Axis) :
    let μ := fun L => optical L ((L+3)^3) g (g^2/2) (j L)
    (∃ ν : FiniteMeasure ℝ, ∃ φ : ℕ → ℕ, StrictMono φ ∧ Spectra.Converges (μ ∘ φ) ν) ∧
    ∀ (ν : FiniteMeasure ℝ) (φ : ℕ → ℕ), Spectra.Converges (μ ∘ φ) ν →
      ENNReal.ofReal (8/5) ≤ (ν : Measure ℝ) {0} := by sorry

end BH
