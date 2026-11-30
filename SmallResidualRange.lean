import SmallResidualData
namespace Rather.SmallResidualRange
open Rather.FiniteVerifier ZeroDivisors
set_option maxRecDepth 20000
set_option maxHeartbeats 0
/-- The exact finite scan uses Lean's compiler-backed evaluator. -/
theorem acceptance : checkAll = true := by native_decide
theorem all_small (n : ℕ) (lo : 2≤n) (hi : n≤2048) : Unimodal (coefficients n) := by
  apply checkRange_sound 2 tables acceptance n lo
  change n<2049
  omega
#print axioms all_small
end Rather.SmallResidualRange
