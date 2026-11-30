import FiniteCoverageRuntime
namespace FiniteCoverageCertificate
open FiniteCoverageRuntime
/-- Compiled replay of all shape blocks. This theorem uses Lean's compiler trust. -/
theorem all_blocks_checked : checkAll = true := by native_decide


end FiniteCoverageCertificate
