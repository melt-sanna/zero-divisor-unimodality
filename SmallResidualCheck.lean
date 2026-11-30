import IntegerResidual

namespace Rather.FiniteVerifier
open ZeroDivisors

/-- A completely explicit prime decomposition makes this range checker reducible
in the Lean kernel, including its primality checks. -/
def smallRecord (n : ℕ) (F : List FastOrders.Factor) : Bool :=
  decide (0<n ∧ FastOrders.value F=n ∧ (F.map Prod.fst).Pairwise (· < ·)) &&
    F.all (fun t => decide (2≤t.1) && FiniteCover.trial t.1 t.1 2) &&
    integerFactored F n

theorem smallRecord_sound {n : ℕ} {F : List FastOrders.Factor} (h : smallRecord n F=true) :
    Unimodal (coefficients n) := by
  simp only [smallRecord,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true] at h
  obtain ⟨⟨⟨hn,eq,sorted⟩,primeTests⟩,pass⟩ := h
  exact integerFactored_sound F n hn eq (fun t ht =>
    (FiniteCover.trial_exact (primeTests t ht).1).mp (primeTests t ht).2) sorted pass

def checkRange : ℕ → List (List FastOrders.Factor) → Bool
  | _,[] => true
  | n,F::rest => smallRecord n F && checkRange (n+1) rest

theorem checkRange_sound (first : ℕ) (tables : List (List FastOrders.Factor))
    (h : checkRange first tables=true) :
    ∀ n, first≤n → n<first+tables.length → Unimodal (coefficients n) := by
  induction tables generalizing first with
  | nil => simp only [List.length_nil,Nat.add_zero]; intro n lo hi; omega
  | cons F t ih =>
    simp only [checkRange,Bool.and_eq_true] at h
    intro n lo hi
    by_cases one : first=n
    · subst n; exact smallRecord_sound h.1
    · exact ih (first+1) h.2 n (by omega) (by simpa [Nat.add_assoc,Nat.add_comm,Nat.add_left_comm] using hi)
end Rather.FiniteVerifier
