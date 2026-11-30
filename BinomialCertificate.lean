import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace Rather
open Finset

theorem chooseSlope (l k : ℕ) :
    ((k : ℤ)+1) * ((l.choose (k+1) : ℤ) - l.choose k) =
      ((l : ℤ)-2*k-1) * l.choose k := by
  have h := Nat.add_one_mul_choose_eq l k
  rw [Nat.choose_succ_succ] at h
  have h' := congrArg (fun a : ℕ => (a : ℤ)) h
  push_cast at h'
  nlinarith only [h']

def coeff (s : Finset ℕ) (c : ℕ → ℤ) (k : ℕ) : ℤ :=
  ∑ l ∈ s, c l * l.choose k

theorem coeffSlope (s : Finset ℕ) (c : ℕ → ℤ) (k : ℕ) :
    ((k : ℤ)+1) * (coeff s c (k+1) - coeff s c k) =
    ∑ l ∈ s, c l * (((l : ℤ)-2*k-1) * l.choose k) := by
  unfold coeff
  rw [← Finset.sum_sub_distrib, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro l _
  rw [← chooseSlope]
  ring

theorem unimodalOfSlopes (p : ℕ → ℤ) (m A : ℕ)
    (up : ∀ k < m, 0 ≤ p (k+1) - p k)
    (down : ∀ k, m ≤ k → k < A → p (k+1) - p k ≤ 0) :
    (∀ i j, i ≤ j → j ≤ m → p i ≤ p j) ∧
    (∀ i j, m ≤ i → i ≤ j → j ≤ A → p j ≤ p i) := by
  constructor
  · intro i j hij
    induction j, hij using Nat.le_induction with
    | base => simp
    | succ k hk ih => intro h; exact le_trans (ih (by omega)) (by have := up k (by omega); omega)
  · intro i j hi hij
    induction j, hij using Nat.le_induction with
    | base => simp
    | succ k hk ih => intro h; exact le_trans (by have := down k (by omega) (by omega); omega) (ih (by omega))
end Rather

namespace Rather
theorem signAggregation (s : Finset ℕ) (c lo hi : ℕ → ℤ) (k : ℕ)
    (bounds : ∀ l ∈ s, lo l ≤ c l * (((l : ℤ)-2*k-1) * l.choose k) ∧
      c l * (((l : ℤ)-2*k-1) * l.choose k) ≤ hi l) :
    (0 ≤ ∑ l ∈ s, lo l → coeff s c k ≤ coeff s c (k+1)) ∧
    (∑ l ∈ s, hi l ≤ 0 → coeff s c (k+1) ≤ coeff s c k) := by
  have low := Finset.sum_le_sum (fun l hl => (bounds l hl).1)
  have high := Finset.sum_le_sum (fun l hl => (bounds l hl).2)
  rw [← coeffSlope] at low high
  have hp : (0 : ℤ) < k+1 := by omega
  constructor
  · intro h
    have := nonneg_of_mul_nonneg_right (le_trans h low) hp
    omega
  · intro h
    have := nonpos_of_mul_nonpos_right (le_trans high h) hp
    omega
end Rather


namespace Rather
theorem ratioCross (A l k : ℕ) (h₁ : l ≤ A) (h₂ : k ≤ l) :
    l.choose k * A.choose (A-l) = (A-k).choose (A-l) * A.choose k := by
  have symm : (A-k).choose (A-l) = (A-k).choose (l-k) :=
    Nat.choose_symm_of_eq_add (by omega)
  rw [symm, Nat.choose_symm h₁, Nat.mul_comm, Nat.choose_mul h₂, Nat.mul_comm]
end Rather

