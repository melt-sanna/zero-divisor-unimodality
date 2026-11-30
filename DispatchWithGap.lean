import PairGap
import ResidualDispatch

namespace Rather.FiniteVerifier

/-- Unified verification entry point for residual page proofs. -/
def dispatchWithGap (F : List FastOrders.Factor) (n : ℕ) : Bool :=
  separatedCheck F n || residualDispatch F n

theorem dispatchWithGap_sound (F : List FastOrders.Factor) (n : ℕ) (hn : 0<n)
    (eq : FastOrders.value F=n) (pr : ∀ t∈F,t.1.Prime)
    (sort : (F.map Prod.fst).Pairwise (· < ·)) (pass : dispatchWithGap F n=true) :
    ZeroDivisors.Unimodal (ZeroDivisors.coefficients n) := by
  simp only [dispatchWithGap,Bool.or_eq_true] at pass
  exact pass.elim (separatedCheck_sound F n hn eq pr sort) (residualDispatch_sound F n hn eq pr sort)
end Rather.FiniteVerifier
