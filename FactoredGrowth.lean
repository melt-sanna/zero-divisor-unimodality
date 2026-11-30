import FactoredVerifier
import FiniteGrowth
import FiniteSieve

namespace Rather.FiniteVerifier
open ZeroDivisors

/-- The same table can be reused by all prefix and tail computations. -/
structure OrderTableOK (n : ℕ) (L : List ℕ) (w : ℕ → ℕ) : Prop where
  nodup : L.Nodup
  mem_iff : ∀ s, s∈L ↔ s∈properOrders n
  weights : ∀ s∈L, w s = s.totient ∧ w (n/s) = (n/s).totient

theorem OrderTableOK.valid {n L w} (tab : OrderTableOK n L w) (s : ℕ) (hs : s∈L) :
    validOrder n s := by
  simpa [validOrder,properOrders,and_comm,and_left_comm,and_assoc] using (tab.mem_iff s).mp hs

theorem factoredTable {n : ℕ} (F : List FastOrders.Factor) (eq : FastOrders.value F=n)
    (pr : ∀ t∈F,t.1.Prime) (sort : (F.map Prod.fst).Pairwise (· < ·)) :
    OrderTableOK n (FastOrders.orderList n F) (FastOrders.weight F) := by
  refine ⟨List.nodup_dedup _,FastOrders.correct_list n F eq pr,?_⟩
  intro s hs
  refine ⟨FastOrders.weight_on n F eq pr sort s hs,FastOrders.weight_of_dvd F pr sort _ ?_⟩
  have hd := (FastOrders.correct_list n F eq pr s).mp hs
  simp [properOrders] at hd
  rw [eq]; exact Nat.div_dvd_of_dvd hd.2.2

theorem OrderTableOK.length_eq {n L w} (tab : OrderTableOK n L w) :
    (properOrders n).length = L.length :=
  ((List.perm_ext_iff_of_nodup (List.nodup_range.filter _) tab.nodup).mpr
    (fun s => (tab.mem_iff s).symm)).length_eq

theorem OrderTableOK.vertex_count {n L w} (tab : OrderTableOK n L w) (hn : 0<n) :
    vertexCount n = (L.map w).sum := by
  have allv : classUnion n L = (vertices n).toFinset := by
    ext x
    simp only [classUnion,Finset.mem_filter,List.mem_toFinset,and_iff_left_iff_imp]
    intro hx
    apply (tab.mem_iff _).mpr
    obtain ⟨lt,ne,hg⟩ := (vertex_iff_gcd n x hn).mp hx
    have d := Nat.gcd_dvd_left n x
    have small := (Nat.le_of_dvd (Nat.pos_of_ne_zero ne) (Nat.gcd_dvd_right n x)).trans_lt lt
    have ord : 1<n/n.gcd x := by
      have e := Nat.mul_div_cancel' d
      by_contra! lo
      have h := Nat.mul_le_mul_left (n.gcd x) lo
      omega
    simp [properOrders,orderClass,Nat.div_lt_self hn hg,Nat.div_dvd_of_dvd d,ord]
  rw [vertexCount,←allv,classUnion_card n hn L tab.nodup tab.valid,
    ← List.map_congr_left (f:=w) (g:=Nat.totient) (fun s hs => (tab.weights s hs).1)]

theorem OrderTableOK.degree_sum {n L w} (tab : OrderTableOK n L w) :
    degreeSum n = (L.map (fun s => w s*orderDegree n s)).sum := by
  have eq : (properOrders n).toFinset = L.toFinset := by ext s; simp [tab.mem_iff]
  rw [degreeSum,eq,List.sum_toFinset _ tab.nodup]
  exact congrArg List.sum (List.map_congr_left (fun s hs => by rw [(tab.weights s hs).1]))

structure GrowthWitness where
  first : ℕ
  e : ℕ
  f : ℕ
  D : ℕ
deriving Repr

/-- Certifies every difference below start using only small order/weight data. -/
def growthTest (n : ℕ) (L : List ℕ) (w : ℕ → ℕ) (start : ℕ) (g : GrowthWitness) : Bool :=
  let N := (L.map w).sum
  let E := (L.map fun s => w s*orderDegree n s).sum
  let B := FiniteCover.ceilBits n
  let H := L.length+3*B+4
  let A := FiniteSieve.orientedWeight n L w
  decide (g.first*(2*N+4*E)≤N^2 ∧ 2*(g.first+1)≤N ∧
    (start≤g.first+1 ∨ (
      (g.first+1 ≤ 2*H-1 →
        (g.first+1)*(4*2^g.e)≤A ∧ (2*H-1)*(4*2^g.f)≤A ∧
        g.D≤(g.first+1)*g.e ∧ g.D≤(2*H-1)*g.f ∧
        (2*H-1+2)*2*((1+n.sqrt)*2^L.length)<2^g.D) ∧
      (start≤2*H ∨ 2*(start-1)+2*H≤A))))

theorem growthTest_sound {n L w} (tab : OrderTableOK n L w) (hn : 0<n) {start : ℕ}
    (g : GrowthWitness) (pass : growthTest n L w start g = true) :
    ∀ k<start, coefficient n k ≤ coefficient n (k+1) := by
  intro k hk
  obtain ⟨budget,left,ranges⟩ := of_decide_eq_true pass
  rw [← tab.vertex_count hn,←tab.degree_sum] at budget
  rw [← tab.vertex_count hn] at left
  rcases ranges with early | ⟨mid,range⟩
  · apply initial_growth n k hn ((Nat.mul_le_mul_right _ (show k≤g.first by omega)).trans budget) (by omega)
  · let B := FiniteCover.ceilBits n
    let H := L.length+3*B+4
    have alpha := FiniteSieve.orientedWeight_le n hn L tab.nodup tab.valid w tab.weights
    apply certified_prefix n B H g.first g.e g.f g.D k hn budget left (by dsimp [H]; omega)
      (FiniteCover.ceilBits_bound n) (by rw [tab.length_eq]) ?_ ?_
    · intro hm
      obtain ⟨a,b,c,d,e⟩ := mid hm
      exact ⟨a.trans alpha,b.trans alpha,c,d,tab.length_eq ▸ e⟩
    · rcases range with early | remaining
      · exact Or.inr (Or.inl (by change start≤2*H at early; omega))
      · exact Or.inr (Or.inr ((show 2*k+2*H ≤ 2*(start-1)+2*H by omega).trans (remaining.trans alpha)))

end Rather.FiniteVerifier
namespace Rather.FiniteVerifier
open ZeroDivisors

theorem tableSolo_sound {n L w} (hn : 0<n) (tab : OrderTableOK n L w) (T : TailProvider w n L)
    {A cut start : ℕ} (g : GrowthWitness)
    (middle : soloAccept T A cut start=true) (early : growthTest n L w start g=true) :
    Unimodal (coefficients n) := by
  apply unimodal_of_steps
  apply soloAccept_steps T middle _ _ (growthTest_sound tab hn g early)
  intro k
  rw [← literal_coeff n k,full_on_orders n hn L tab.nodup tab.mem_iff,
    ← peeledTerms_sound w n L (fun s hs => (tab.weights s hs).1)]

theorem tableTail_sound {n L w} (hn : 0<n) (tab : OrderTableOK n L w) (T : TailProvider w n L)
    {A cut start : ℕ} (g : GrowthWitness) (r : RunCertificate)
    (middle : tailAccept T A cut start r=true) (early : growthTest n L w start g=true) :
    Unimodal (coefficients n) := by
  apply unimodal_of_steps
  apply tailAccept_steps T A cut start r middle _ _ (growthTest_sound tab hn g early)
  intro k
  rw [← literal_coeff n k,full_on_orders n hn L tab.nodup tab.mem_iff,
    ← peeledTerms_sound w n L (fun s hs => (tab.weights s hs).1)]

def soloFactored (n : ℕ) (F : List FastOrders.Factor) (A cut start : ℕ) (g : GrowthWitness) : Bool :=
  let L := FastOrders.orderList n F
  let w := FastOrders.weight F
  growthTest n L w start g && soloAccept (ordinaryTail w n L) A cut start

theorem soloFactored_sound {n : ℕ} (hn : 0<n) (F : List FastOrders.Factor) (eq : FastOrders.value F=n)
    (pr : ∀ t∈F,t.1.Prime) (sort : (F.map Prod.fst).Pairwise (· < ·))
    (A cut start : ℕ) (g : GrowthWitness) (accept : soloFactored n F A cut start g=true) :
    Unimodal (coefficients n) := by
  simp only [soloFactored,Bool.and_eq_true] at accept
  obtain ⟨early,middle⟩ := accept
  exact tableSolo_sound hn (factoredTable F eq pr sort) _ g middle early
end Rather.FiniteVerifier
