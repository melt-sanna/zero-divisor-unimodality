import SmallPassRuntime
import HardPassRuntime

namespace ZeroDivisors

/-- Combine the two complementary decisions on the same slot, including
the direct finite proof for the initial moduli. -/
theorem index_assembly
    (small : ∀ n : ℕ, 2≤n → n≤2048 → Unimodal (coefficients n))
    (left : ∀ p off : ℕ, p<117628 → off<PageTraversal.pageSize p →
      SmallPassRuntime.bit (ResidualIndex.pageStart p+off)=true →
      Unimodal (coefficients (PageTraversal.modulusAt p off)))
    (right : ∀ p off : ℕ, p<117628 → off<PageTraversal.pageSize p →
      HardPassRuntime.bit (ResidualIndex.pageStart p+off)=false →
      2048<PageTraversal.modulusAt p off →
      Unimodal (coefficients (PageTraversal.modulusAt p off))) :
    ∀ n : ℕ, 2≤n → ResidualIndex.mem n=true → Unimodal (coefficients n) := by
  intro n hn indexed
  by_cases hsmall : n ≤ 2048
  · exact small n hn hsmall
  have page := ResidualIndex.mem_page_bound n indexed
  obtain ⟨i,lo,hi,eq⟩ := ResidualIndex.mem_witness n indexed
  let p := n/2048
  let off := i-ResidualIndex.pageStart p
  have offset : off < PageTraversal.pageSize p := by
    dsimp [off,p,PageTraversal.pageSize]; omega
  have id : PageTraversal.modulusAt p off = n := by
    change 2048*(n/2048)+ResidualIndex.lowAt
      (ResidualIndex.pageStart (n/2048)+(i-ResidualIndex.pageStart (n/2048)))=n
    rw [Nat.add_sub_of_le lo]
    exact eq.symm
  by_cases bit : SmallPassRuntime.bit (ResidualIndex.pageStart p+off)=true
  · simpa only [id] using left p off page offset bit
  · have hard : HardPassRuntime.bit (ResidualIndex.pageStart p+off)=false := by
      change SmallPassRuntime.bit _=false
      exact Bool.eq_false_iff.mpr bit
    simpa only [id] using right p off page offset hard (by omega)

end ZeroDivisors
