import FiniteSieveNativeProof
import FiniteCoverageNative

namespace FiniteCoverageCertificate
open ZeroDivisors FiniteCover FiniteCoverageRuntime

/-- The per-residue proof is the only remaining mathematical premise. -/
theorem conjecture_of_index (individual : ∀ n, 2≤n → ResidualIndex.mem n=true → Unimodal (coefficients n)) :
    Conjecture := by
  apply conjecture_of_kernel_blocks accepted
  · intro n hn h
    simp only [accepted,Bool.or_eq_true] at h
    rcases h with (simple | listed) | graph
    · exact FiniteSieve.cheap_sound n hn ((FiniteSieveNative.cheap_eq _ _) ▸ simple)
    · exact individual n hn listed
    · exact FiniteSieve.pass_sound _ _ (by omega) (factors_value n (by omega))
        (fun t ht => (factors_valid n t ht).1) (factors_sorted n) ((FiniteSieveNative.pass_eq _ _) ▸ graph)
  · intro es hes
    exact List.all_eq_true.mp all_blocks_checked es hes

end FiniteCoverageCertificate

