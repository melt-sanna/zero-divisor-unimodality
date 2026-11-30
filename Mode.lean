import SmallShapes
import GroupExpansion

namespace ZeroDivisors

theorem alpha_le_vertices (n : ℕ) : graphAlpha n ≤ (vertices n).length := by
  apply Finset.sup_le
  intro S h
  have sub := Finset.mem_powerset.mp (Finset.mem_filter.mp h).1
  exact (Finset.card_le_card sub).trans (List.toFinset_card_le _)

theorem zero_beyond_alpha (n k : ℕ) (h : graphAlpha n<k) : coefficient n k=0 := by
  rw [← graphCount_eq_coefficient]
  apply Finset.card_eq_zero.mpr
  apply Finset.eq_empty_iff_forall_notMem.mpr
  intro S hs
  obtain ⟨sub,ok⟩ := Finset.mem_filter.mp hs
  obtain ⟨sub,card⟩ := Finset.mem_powersetCard.mp sub
  have inAll : S∈allGraphSets n (vertices n).toFinset :=
    Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr sub,ok⟩
  have le : S.card ≤ graphAlpha n := Finset.le_sup (f:=Finset.card) inAll
  omega

/-- The finite-list convention used in Conjecture yields a peak bounded by
the true independence number, and nonincrease on the entire zero tail. -/
theorem mode_of_unimodal (n : ℕ) (h : Unimodal (coefficients n)) :
    ∃ m ≤ graphAlpha n,
      (∀ k<m, coefficient n k ≤ coefficient n (k+1)) ∧
      (∀ k, m≤k → coefficient n (k+1) ≤ coefficient n k) := by
  have entry (k : ℕ) (hk : k ≤ (vertices n).length) :
      (coefficients n)[k]! = coefficient n k := by
    simp [coefficients,Nat.lt_succ_of_le hk]
  have len : (coefficients n).length-1 = (vertices n).length := by simp [coefficients]
  have av := alpha_le_vertices n
  by_cases e : ∃ k, k < graphAlpha n ∧ coefficient n (k+1)<coefficient n k
  · let m := Nat.find e
    have spec : m<graphAlpha n ∧ coefficient n (m+1)<coefficient n m := Nat.find_spec e
    refine ⟨m,spec.1.le,?_,?_⟩
    · intro k before
      have no := Nat.find_min e before
      omega
    · intro k later
      by_cases ka : k<graphAlpha n
      · by_cases km : k=m
        · subst k; exact spec.2.le
        have mle : m<(coefficients n).length-1 := by omega
        have kle : k<(coefficients n).length-1 := by omega
        have use := h ⟨m,mle⟩ ⟨k,kle⟩ (show m<k by omega)
        change (coefficients n)[m]! > (coefficients n)[m+1]! →
          (coefficients n)[k]! ≥ (coefficients n)[k+1]! at use
        rw [entry m (by omega),entry (m+1) (by omega),entry k (by omega),entry (k+1) (by omega)] at use
        exact use spec.2
      · rw [zero_beyond_alpha n (k+1) (by omega)]; omega
  · refine ⟨graphAlpha n,le_rfl,?_,?_⟩
    · intro k hk
      by_contra! drop
      exact e ⟨k,hk,drop⟩
    · intro k hk
      rw [zero_beyond_alpha n (k+1) (by omega)]; omega

end ZeroDivisors
