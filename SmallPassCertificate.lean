import SmallPassRuntime

namespace SmallPassCertificate

/-- Finite replay using Lean's native compiler-trust mechanism. -/
theorem all_pages_pass : SmallPassRuntime.checkPages 117628 = true := by native_decide

theorem small_bit_sound (page off : Nat) (p : page<117628) (h : off<PageTraversal.pageSize page)
    (bit : SmallPassRuntime.bit (ResidualIndex.pageStart page+off)=true) :
    ZeroDivisors.Unimodal (ZeroDivisors.coefficients (PageTraversal.modulusAt page off)) := by
  apply SmallPassRuntime.point_sound _ _ bit
  have pg := List.all_eq_true.mp all_pages_pass page (List.mem_range.mpr p)
  exact List.all_eq_true.mp pg off (List.mem_range.mpr h)

end SmallPassCertificate
