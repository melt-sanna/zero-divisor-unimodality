import FiniteCoverageCertificate
import SmallPassCertificate
import HardPassCertificate
import SmallResidualRange
import IndexAssembly
import Mode

namespace ZeroDivisors

/-- Rather, Conjecture 1. For every n≥2 the independence polynomial
of the simple graph of nonzero zero divisors of Z/nZ is unimodal. -/
theorem rather_conjecture : Conjecture :=
  FiniteCoverageCertificate.conjecture_of_index
    (index_assembly Rather.SmallResidualRange.all_small
      SmallPassCertificate.small_bit_sound HardPassCertificate.hard_bit_sound)

theorem rather_conjecture_mode (n : ℕ) (hn : 2≤n) :
    ∃ m ≤ graphAlpha n,
      (∀ k<m, coefficient n k ≤ coefficient n (k+1)) ∧
      (∀ k, m≤k → coefficient n (k+1) ≤ coefficient n k) :=
  mode_of_unimodal n (rather_conjecture n hn)

/-- Include the zero ring if integer moduli are taken to start at one. -/
theorem rather_conjecture_positive (n : ℕ) (hn : 0 < n) : Unimodal (coefficients n) := by
  by_cases h : n = 1
  · subst n
    decide
  · exact rather_conjecture n (by omega)

end ZeroDivisors

#print ZeroDivisors.Conjecture
#print axioms ZeroDivisors.rather_conjecture
#print axioms ZeroDivisors.rather_conjecture_mode
