import GroupExpansion
import Mathlib.Algebra.BigOperators.Ring.List
import Mathlib.Data.Nat.Choose.Bounds
import Mathlib.Tactic.NormNum

namespace ZeroDivisors
open Finset Polynomial

/-- A row has a binomial degree and a weight exponent used only in estimates. -/
abbrev BinRow := ℕ × ℕ

def expandRows : List ℕ → List BinRow
  | [] => [(0,0)]
  | m :: ms => (List.range m).flatMap fun e =>
      (expandRows ms).map fun p => (m-1-e+p.1, e/2+p.2)

theorem row_budget (ms : List ℕ) (r : BinRow) (hr : r ∈ expandRows ms) :
    r.1 + 2*r.2 + ms.length ≤ ms.sum := by
  induction ms generalizing r with
  | nil => simp [expandRows] at hr; simp [hr]
  | cons m ms ih =>
    obtain ⟨e,he,h⟩ := List.mem_flatMap.mp hr
    obtain ⟨p,hp,rfl⟩ := List.mem_map.mp h
    have he' := List.mem_range.mp he
    have h' := ih p hp
    simp only [List.length_cons,List.sum_cons]
    omega

private theorem range_shift_two (m : ℕ) : List.range (m+2) = 0 :: 1 :: (List.range m).map (·+2) := by
  induction m with
  | zero => decide
  | succ t h =>
    rw [show t+1+2=(t+2)+1 by omega,List.range_succ,h,List.range_succ]
    simp

private theorem sum_flat {β : Type*} [AddCommMonoid β] (s : List α) (f : α → List β) :
    (s.flatMap f).sum = (s.map (fun i => (f i).sum)).sum := by
  induction s with
  | nil => simp
  | cons x xs ih => simp [ih]

private theorem half_sum (m : ℕ) :
    ((List.range m).map (fun e => (1/2:ℚ)^(e/2))).sum ≤ 4 := by
  induction m using Nat.twoStepInduction with
  | zero => norm_num
  | one => norm_num [List.range_succ]
  | more m ih _ =>
    rw [range_shift_two]; simp only [List.map_cons,List.sum_cons,List.map_map]
    have ht : ((List.range m).map
        ((fun e : ℕ => (1/2:ℚ)^(e/2)) ∘ (·+2))).sum =
        (1/2:ℚ)*((List.range m).map (fun e => (1/2:ℚ)^(e/2))).sum := by
      rw [← List.sum_map_mul_left]
      congr 1
      apply List.map_congr_left
      intro e _
      simp [Nat.add_div_right,pow_succ,mul_comm]
    rw [ht]; norm_num at *; linarith

def rowWeight (p : BinRow) := (1/2:ℚ)^p.2

theorem rowWeightSum (ms : List ℕ) :
    ((expandRows ms).map rowWeight).sum ≤ (4:ℚ)^ms.length := by
  induction ms with
  | nil => norm_num [expandRows,rowWeight]
  | cons m ms ih =>
    simp only [expandRows,List.map_flatMap,sum_flat,List.length_cons]
    have term (e : ℕ) :
        (((expandRows ms).map fun p => (m-1-e+p.1,e/2+p.2)).map rowWeight).sum =
          ((1/2:ℚ)^(e/2)) * ((expandRows ms).map rowWeight).sum := by
      rw [← List.sum_map_mul_left]
      simp [List.map_map,Function.comp_def,rowWeight,pow_add]
    simp_rw [term]
    rw [List.sum_map_mul_right]
    calc
      _ ≤ 4 * ((expandRows ms).map rowWeight).sum :=
        mul_le_mul_of_nonneg_right (half_sum m) (List.sum_nonneg fun x hx => by
          obtain ⟨p,_,rfl⟩ := List.mem_map.mp hx
          exact pow_nonneg (by norm_num) _)
      _ ≤ _ := by rw [pow_succ,mul_comm]; exact mul_le_mul_of_nonneg_right ih (by norm_num)

private theorem geomBlock (m : ℕ) :
    (X:Polynomial ℤ) * ((List.range m).map
      (fun e => (1+X:Polynomial ℤ)^(m-1-e))).sum = (1+X)^m-1 := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [List.range_succ_eq_map]
    simp only [List.map_cons,List.sum_cons,List.map_map,Nat.add_one_sub_one,Nat.sub_zero,mul_add]
    have hs : ((List.range m).map ((fun e => (1+X:Polynomial ℤ)^(m-e)) ∘ Nat.succ)) =
        ((List.range m).map fun e => (1+X:Polynomial ℤ)^(m-1-e)) := by
      apply List.map_congr_left
      intro e _
      simp only [Function.comp_apply]
      congr 1
      omega
    rw [hs, ih, pow_succ]; ring

noncomputable def rowPoly (p : BinRow) := (1+X:Polynomial ℤ)^p.1

theorem expandRows_correct (ms : List ℕ) :
    X^ms.length * ((expandRows ms).map rowPoly).sum =
      (ms.map (fun m => (1+X:Polynomial ℤ)^m-1)).prod := by
  induction ms with
  | nil => simp [expandRows,rowPoly]
  | cons m ms ih =>
    simp only [expandRows,List.map_flatMap,sum_flat,List.length_cons,List.map_cons,List.prod_cons]
    have term (e : ℕ) :
        (((expandRows ms).map fun p => (m-1-e+p.1,e/2+p.2)).map rowPoly).sum =
          (1+X:Polynomial ℤ)^(m-1-e)*((expandRows ms).map rowPoly).sum := by
      rw [← List.sum_map_mul_left]
      simp [List.map_map,Function.comp_def,rowPoly,pow_add]
    simp_rw [term]
    rw [List.sum_map_mul_right,← ih,← geomBlock,pow_succ]
    ring

theorem occupancy_rows (g : Occupancy) :
    groupPoly g = X^(g.forced+g.sizes.length)*((expandRows g.sizes).map rowPoly).sum := by
  rw [group_formula,← expandRows_correct,pow_add,mul_assoc]

/-- A short row of degree l and auxiliary exponent e obeys l+e+3H≤A.
Consequently its entire coefficient at any fixed rank is bounded by its
geometric weight times 2^(A-3H). -/
theorem short_row_mass (a H k : ℕ) (ms : List ℕ) (p : BinRow)
    (hp : p ∈ expandRows ms) (hc : ms.sum ≤ a) (hs : p.1+6*H ≤ a) :
    (p.1.choose k:ℚ) ≤ (2:ℚ)^(a-3*H)*rowWeight p := by
  have hb := row_budget ms p hp
  have e : p.1+p.2 ≤ a-3*H := by omega
  have h : (2:ℚ)^(p.1+p.2) ≤ (2:ℚ)^(a-3*H) := pow_le_pow_right₀ (by norm_num) e
  have h' := mul_le_mul_of_nonneg_right h (show (0:ℚ) ≤ rowWeight p from by
    unfold rowWeight; positivity)
  have cancel : (2:ℚ)^(p.1+p.2)*rowWeight p = (2:ℚ)^p.1 := by
    unfold rowWeight
    rw [pow_add,mul_assoc,← mul_pow]; norm_num
  rw [cancel] at h'
  apply le_trans _ h'
  exact_mod_cast Nat.choose_le_two_pow p.1 k

end ZeroDivisors
