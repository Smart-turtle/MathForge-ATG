import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.Data.ZMod.Basic

/- A finite cut certificate. This proves the error-row estimate for identity
   matrices over any characteristic-zero field, independently of the preprints. -/
namespace ATGCut
open Matrix Finset

variable {ι K : Type*} [DecidableEq ι] [Field K] [CharZero K]

def corrected (m : ℕ) (G : Matrix ι ι ℤ) : Matrix ι ι ℤ :=
  Matrix.of fun i j => (if i = j then 1 else 0) - (m : ℤ) * G i j

variable [Fintype ι]

theorem congruent_rank (m : ℕ) (hm : 1 < m) (G : Matrix ι ι ℤ) :
    ((Int.castRingHom K).mapMatrix (corrected m G)).rank = Fintype.card ι := by
  have : Fact (1 < m) := ⟨hm⟩
  let A := corrected m G
  let f := Int.castRingHom (ZMod m)
  have h : f.mapMatrix A = 1 := by
    ext i j
    simp [A, corrected, f, Matrix.one_apply]
  have hd : A.det ≠ 0 := by
    intro hzero
    have e := f.map_det A
    rw [hzero, map_zero, h, Matrix.det_one] at e
    exact zero_ne_one e
  apply Matrix.rank_of_det_ne_zero
  change ((Int.castRingHom K).mapMatrix A).det ≠ 0
  rw [← RingHom.map_det]
  simpa using hd

/-- For I = Z + mG + F/h, the count on the right is h² times the squared
    Frobenius error. On clean rows no denominator assumption is needed. -/
theorem error_row_bound (m : ℕ) (hm : 1 < m)
    (Z : Matrix ι ι K) (G F : Matrix ι ι ℤ)
    (clean : ∀ i j, F i j = 0 → Z i j = (if i = j then 1 else 0) - (m : K) * (G i j : K)) :
    Fintype.card ι ≤ Z.rank + ∑ i, ∑ j, (F i j).natAbs ^ 2 := by
  classical
  let p := fun i => ∀ j, F i j = 0
  let good := univ.filter p
  let bad := univ.filter (fun i => ¬ p i)
  have hgood : good.card ≤ Z.rank := by
    let ι' := ↥good
    let r : ι' → ι := Subtype.val
    have hmtrx : Z.submatrix r r =
        (Int.castRingHom K).mapMatrix (corrected m (G.submatrix r r)) := by
      ext i j
      have hi : p (r i) := (mem_filter.mp i.property).2
      change Z (r i) (r j) = _
      rw [clean _ _ (hi (r j))]
      have heq : r i = r j ↔ i = j := Subtype.val_injective.eq_iff
      simp [corrected, heq]
    have hle := Matrix.rank_submatrix_le Z r r
    rw [hmtrx, congruent_rank m hm] at hle
    simpa [ι'] using hle
  have hbad : bad.card ≤ ∑ i, ∑ j, (F i j).natAbs ^ 2 := by
    calc
      bad.card = ∑ _i ∈ bad, (1 : ℕ) := by simp
      _ ≤ ∑ i ∈ bad, ∑ j, (F i j).natAbs ^ 2 := by
        refine sum_le_sum ?_
        intro i hi
        have hn : ¬ p i := (mem_filter.mp hi).2
        obtain ⟨j, hj⟩ := not_forall.mp (show ¬ ∀ j, F i j = 0 from hn)
        have hp : 0 < (F i j).natAbs := Int.natAbs_pos.mpr hj
        exact le_trans (Nat.one_le_iff_ne_zero.mpr (pow_ne_zero 2 hp.ne'))
          (single_le_sum (f := fun j => (F i j).natAbs ^ 2) (by intros; omega) (mem_univ j))
      _ ≤ _ := sum_le_sum_of_subset (subset_univ _)
  have hcard : good.card + bad.card = Fintype.card ι := by
    simpa [good, bad] using card_filter_add_card_filter_not (s := (univ : Finset ι)) p
  exact hcard ▸ Nat.add_le_add hgood hbad

/-- A flattening with r shared values and two internal label sets α, β.
    The target is 1 when the two shared values agree and 0 otherwise.
    Write Z = target - mG - F/h. The conclusion is the integral form of
    rank(Z) ≥ r - h² ‖F/h‖² / (|α||β|), valid without coprimality. -/
theorem shared_cut_bound {α β : Type*} [Fintype α] [Fintype β]
    (m h : ℕ) (hm : 1 < m) (_hh : 0 < h)
    (Z : Matrix (α × ι) (β × ι) K) (G F : Matrix (α × ι) (β × ι) ℤ)
    (decomp : ∀ a b i j, Z (a,i) (b,j) =
      (if i = j then 1 else 0) - (m : K) * (G (a,i) (b,j) : K) - (F (a,i) (b,j) : K) / h) :
    Fintype.card α * (Fintype.card β * Fintype.card ι) ≤
      Fintype.card α * (Fintype.card β * Z.rank) +
        ∑ a, ∑ b, ∑ i, ∑ j, (F (a,i) (b,j)).natAbs ^ 2 := by
  have block (a : α) (b : β) :
      Fintype.card ι ≤ Z.rank + ∑ i, ∑ j, (F (a,i) (b,j)).natAbs ^ 2 := by
    let r := fun i : ι => (a,i)
    let c := fun i : ι => (b,i)
    have hv := error_row_bound m hm (Z.submatrix r c) (G.submatrix r c)
      (F.submatrix r c) (by
        intro i j hzero
        change F (a,i) (b,j) = 0 at hzero
        simp [r, c, decomp, hzero])
    exact hv.trans (Nat.add_le_add_right (Matrix.rank_submatrix_le Z r c) _)
  have all := sum_le_sum (s := univ) fun a _ =>
    sum_le_sum (s := univ) fun b _ => block a b
  simpa [sum_add_distrib] using all

/-- Finite weighted selection, for losses already divided by their thresholds.
    The input must be a common family, with a strict margin. -/
theorem select_all {Ω J : Type*} [Fintype Ω] [Fintype J]
    (weight : Ω → ℚ) (loss : Ω → J → ℚ)
    (hw : ∀ x, 0 ≤ weight x) (hl : ∀ x j, 0 ≤ loss x j)
    (margin : ∑ x, weight x * (∑ j, loss x j) < ∑ x, weight x) :
    ∃ x, 0 < weight x ∧ ∀ j, loss x j < 1 := by
  by_contra h
  apply (not_le.mpr margin)
  refine sum_le_sum ?_
  intro x _
  rcases (hw x).eq_or_lt with hx | hx
  · simp [← hx]
  have hn : ¬ ∀ j, loss x j < 1 := fun hj => h ⟨x, hx, hj⟩
  obtain ⟨j, hj⟩ := not_forall.mp hn
  have he : 1 ≤ ∑ i, loss x i :=
    (le_of_not_gt hj).trans (single_le_sum (f := loss x) (fun i _ => hl x i) (mem_univ j))
  exact le_mul_of_one_le_right (hw x) he

#print axioms congruent_rank
#print axioms error_row_bound
#print axioms shared_cut_bound
#print axioms select_all
end ATGCut
