import FiniteVerifier
import FastOrders

namespace Rather.FiniteVerifier

def factoredAccept (n A : ℕ) (F : List FastOrders.Factor) (runs : RunCertificate) : Bool :=
  let t := peeledTerms (FastOrders.weight F) n (FastOrders.orderList n F)
  accept A (degrees t) (weight t) runs

theorem factoredAccept_sound {n A : ℕ} (hn : 0<n) (F : List FastOrders.Factor)
    (eq : FastOrders.value F = n) (pr : ∀ t ∈ F,t.1.Prime)
    (sort : (F.map Prod.fst).Pairwise (· < ·)) (runs : RunCertificate)
    (pass : factoredAccept n A F runs = true) :
    ZeroDivisors.Unimodal (ZeroDivisors.coefficients n) := by
  apply accept_graph n A _ _ runs pass
  intro k
  rw [← ZeroDivisors.literal_coeff n k, FastOrders.full_rec n hn F eq pr,
    ← peeledTerms_sound _ _ _ (FastOrders.weight_on n F eq pr sort),poly_coeff]

end Rather.FiniteVerifier
namespace Rather.FiniteVerifier

def factoredTailAccept (n A cut start : ℕ) (F : List FastOrders.Factor) (r : RunCertificate) :=
  tailAccept (ordinaryTail (FastOrders.weight F) n (FastOrders.orderList n F)) A cut start r

theorem factoredTailAccept_sound {n A cut start : ℕ} (hn : 0<n) (F : List FastOrders.Factor)
    (eq : FastOrders.value F=n) (pr : ∀ t ∈ F,t.1.Prime)
    (sort : (F.map Prod.fst).Pairwise (· < ·)) (r : RunCertificate)
    (pass : factoredTailAccept n A cut start F r = true)
    (growth : ∀ k<start,ZeroDivisors.coefficient n k ≤ ZeroDivisors.coefficient n (k+1)) :
    ZeroDivisors.Unimodal (ZeroDivisors.coefficients n) := by
  apply ZeroDivisors.unimodal_of_steps
  apply tailAccept_steps _ _ _ _ _ pass _ _ growth
  intro k
  rw [← ZeroDivisors.literal_coeff n k, FastOrders.full_rec n hn F eq pr,
    ← peeledTerms_sound _ _ _ (FastOrders.weight_on n F eq pr sort)]

def factoredPrefix (n A start : ℕ) (F : List FastOrders.Factor) (rs : List ℕ) : Bool :=
  let t := peeledTerms (FastOrders.weight F) n (FastOrders.orderList n F)
  decide (start≤A ∧ ∀ l ∈ degrees t,l≤A) && cover true A (degrees t) (weight t) start 0 rs

theorem factoredPrefix_sound {n A start : ℕ} (hn : 0<n) (F : List FastOrders.Factor)
    (eq : FastOrders.value F=n) (pr : ∀ t ∈ F,t.1.Prime)
    (sort : (F.map Prod.fst).Pairwise (· < ·)) (rs : List ℕ)
    (pass : factoredPrefix n A start F rs = true) :
    ∀ k<start,ZeroDivisors.coefficient n k ≤ ZeroDivisors.coefficient n (k+1) := by
  intro k hk
  simp only [factoredPrefix,Bool.and_eq_true,decide_eq_true_eq] at pass
  have z := cover_sound true _ _ pass.1.2 pass.1.1 rs pass.2 (Nat.zero_le k) hk

  rw [← poly_coeff,← poly_coeff,peeledTerms_sound _ _ _ (FastOrders.weight_on n F eq pr sort),
     ← FastOrders.full_rec n hn F eq pr,ZeroDivisors.literal_coeff,ZeroDivisors.literal_coeff] at z
  exact_mod_cast z
end Rather.FiniteVerifier
