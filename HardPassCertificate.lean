import HardPassRuntime

namespace HardPassCertificate

theorem all_pages_pass : HardPassRuntime.checkAll = true := by native_decide

theorem hard_bit_sound (page off : Nat) (p : page<117628) (h : off<PageTraversal.pageSize page)
    (bit : HardPassRuntime.bit (ResidualIndex.pageStart page+off)=false)
    (big : 2048 < PageTraversal.modulusAt page off) :
    ZeroDivisors.Unimodal (ZeroDivisors.coefficients (PageTraversal.modulusAt page off)) := by
  apply HardPassRuntime.point_sound _ _ bit big
  have pg := List.all_eq_true.mp all_pages_pass page (List.mem_range.mpr p)
  exact List.all_eq_true.mp pg off (List.mem_range.mpr h)

end HardPassCertificate
