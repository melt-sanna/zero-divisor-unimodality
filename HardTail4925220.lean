import HardTail
import FastOrders
import FiniteGrowth
import OrientedClasses

namespace HardTail4925220
open Rather.FiniteVerifier ZeroDivisors

private abbrev n := 4925220
private def F : List FastOrders.Factor := [(2,2),(3,1),(5,1),(23,1),(43,1),(83,1)]
private def ft : ℕ → ℕ
  | 1231305 => 606144
  | 1641740 => 606144
  | 2462610 => 606144
  | 410435 => 303072
  | 820870 => 303072
  | 985044 => 303072
  | 246261 => 151536
  | 328348 => 151536
  | 492522 => 151536
  | 82087 => 75768
  | 164174 => 75768
  | 214140 => 55104
  | 114540 => 28864
  | 53535 => 27552
  | 71380 => 27552
  | 107070 => 27552
  | 59340 => 14784
  | 28635 => 14432
  | 38180 => 14432
  | 57270 => 14432
  | 17845 => 13776
  | 35690 => 13776
  | 42828 => 13776
  | 14835 => 7392
  | 19780 => 7392
  | 29670 => 7392
  | 9545 => 7216
  | 19090 => 7216
  | 22908 => 7216
  | 10707 => 6888
  | 14276 => 6888
  | 21414 => 6888
  | 4945 => 3696
  | 9890 => 3696
  | 11868 => 3696
  | 5727 => 3608
  | 7636 => 3608
  | 11454 => 3608
  | 3569 => 3444
  | 7138 => 3444
  | 2967 => 1848
  | 3956 => 1848
  | 5934 => 1848
  | 1909 => 1804
  | 3818 => 1804
  | 4980 => 1312
  | 989 => 924
  | 1978 => 924
  | 2580 => 672
  | 1245 => 656
  | 1660 => 656
  | 2490 => 656
  | 1380 => 352
  | 645 => 336
  | 860 => 336
  | 1290 => 336
  | 415 => 328
  | 830 => 328
  | 996 => 328
  | 345 => 176
  | 460 => 176
  | 690 => 176
  | 215 => 168
  | 430 => 168
  | 516 => 168
  | 249 => 164
  | 332 => 164
  | 498 => 164
  | 115 => 88
  | 230 => 88
  | 276 => 88
  | 129 => 84
  | 172 => 84
  | 258 => 84
  | 83 => 82
  | 166 => 82
  | 69 => 44
  | 92 => 44
  | 138 => 44
  | 43 => 42
  | 86 => 42
  | 23 => 22
  | 46 => 22
  | 60 => 16
  | 15 => 8
  | 20 => 8
  | 30 => 8
  | 5 => 4
  | 10 => 4
  | 12 => 4
  | 3 => 2
  | 4 => 2
  | 6 => 2
  | 2 => 1
  | s => checkedWeight F s
private def ords : List ℕ := [
  1231305, 1641740, 2462610, 410435, 820870, 985044, 246261, 328348,
  492522, 82087, 164174, 214140, 114540, 53535, 71380, 107070,
  59340, 28635, 38180, 57270, 17845, 35690, 42828, 14835,
  19780, 29670, 9545, 19090, 22908, 10707, 14276, 21414,
  4945, 9890, 11868, 5727, 7636, 11454, 3569, 7138,
  2967, 3956, 5934, 1909, 3818, 4980, 989, 1978,
  2580, 1245, 1660, 2490, 1380, 645, 860, 1290,
  415, 830, 996, 345, 460, 690, 215, 430,
  516, 249, 332, 498, 115, 230, 276, 129,
  172, 258, 83, 166, 69, 92, 138, 43,
  86, 23, 46, 60, 15, 20, 30, 5,
  10, 12, 3, 4, 6, 2]
set_option maxRecDepth 65536
set_option maxHeartbeats 16000000
private def T := complementaryTail ft n ords (by decide) (by decide) (by decide)
private def kept : Terms :=
  [(3703308,1),(3702980,1),(3703368,1),(3703100,1),(3703188,-1),(3704232,1),
   (3704500,1),(3703576,-1),(3704112,1),(3702696,-1),(3703040,2),(3702652,-1)]

private theorem termEq : T.terms 3702501 = kept := by decide +kernel

theorem tail_pass : tailAccept T 3704500 3702500 1852074 ⟨1852250,[1852250],[3704500]⟩ = true  := by
  simp only [tailAccept,retained,show 3702500+1=3702501 from rfl,termEq]
  decide +kernel
private theorem permutation : ords.Perm (FastOrders.orderList n F) := by decide
private theorem complete (s : ℕ) : s ∈ ords ↔ s ∈ properOrders n :=
  permutation.mem_iff.trans (FastOrders.correct_list n F (by decide) (by decide) s)
private theorem weight_ok : ∀ s ∈ ords, ft s = s.totient := by
  have tab : ∀ s ∈ ords, ft s = FastOrders.weight F s := by decide
  intro s hs
  exact (tab s hs).trans (FastOrders.weight_on n F (by decide) (by decide) (by decide) s (permutation.mem_iff.mp hs))
private theorem valid : ∀ s ∈ ords, validOrder n s := by unfold validOrder; decide
private theorem nd : ords.Nodup := by decide
private theorem length_ok : (properOrders n).length = 94 := by
  have per : ords.Perm (properOrders n) := List.perm_of_nodup_nodup_toFinset_eq nd
      (List.nodup_range.filter _) (by ext s; simpa using complete s)
  rw [← per.length_eq]; decide

private theorem vertex_number : vertexCount n = 3712931 := by
  have allv : classUnion n ords = (vertices n).toFinset := by
    ext x
    simp only [classUnion,Finset.mem_filter,List.mem_toFinset,and_iff_left_iff_imp]
    intro hx
    apply (complete _).mpr
    obtain ⟨lt,ne,hg⟩ := (vertex_iff_gcd n x (by decide)).mp hx
    have d := Nat.gcd_dvd_left n x
    have small := (Nat.le_of_dvd (Nat.pos_of_ne_zero ne) (Nat.gcd_dvd_right n x)).trans_lt lt
    have ord : 1<n/n.gcd x := by
      have e := Nat.mul_div_cancel' d
      by_contra! lo
      have h := Nat.mul_le_mul_left (n.gcd x) lo
      omega
    simp [properOrders,orderClass,Nat.div_lt_self (by decide : 0<n) hg,Nat.div_dvd_of_dvd d,ord]
  rw [vertexCount,←allv,classUnion_card n (by decide) ords nd valid,
      ← List.map_congr_left (f:=ft) (g:=Nat.totient) weight_ok]
  decide

private theorem degree_number : degreeSum n = 217354560 := by
  have eq : (properOrders n).toFinset = ords.toFinset := by ext s; simp [complete]
  rw [degreeSum,eq,List.sum_toFinset _ nd]
  have replace : ords.map (fun s => s.totient * orderDegree n s) =
      ords.map (fun s => ft s * orderDegree n s) :=
    List.map_congr_left fun s hs => by rw [weight_ok s hs]
  rw [replace]; decide

private theorem alpha_lower : 3704500 ≤ graphAlpha n := by
  let selected := ords.filter (fun s => decide (ft (n/s)<ft s ∨ (ft (n/s)=ft s ∧ n/s<s)))
  have hd : selected.Nodup := nd.filter _
  have sub : selected ⊆ ords := List.filter_sublist.subset
  have indep : ∀ s∈selected, ∀ t∈selected, ¬s*t∣n := by decide
  have mem := classUnion_in_all n (by decide) selected indep
  have lb := Finset.le_sup (f:=Finset.card) mem
  rw [classUnion_card n (by decide) selected hd (fun s hs => valid s (sub hs))] at lb
  have replace : selected.map Nat.totient = selected.map ft :=
    List.map_congr_left fun s hs => (weight_ok s (sub hs)).symm
  rw [replace] at lb
  exact le_trans (by decide : 3704500 ≤ (selected.map ft).sum) lb

private theorem prefix_ok (k : ℕ) (h : k<1852074) :
    coefficient n k ≤ coefficient n (k+1) := by
  by_cases low : k≤15722
  · apply initial_growth n _ (by decide)
    · rw [vertex_number,degree_number]; omega
    · rw [vertex_number]; omega
  · apply (graph_growth_after_2H_weak n 23 177 k (by decide) (by decide) (by decide)
      (by rw [length_ok]; decide) (by omega) (by have := alpha_lower; omega)).le

theorem verified : Unimodal (coefficients 4925220) := by
  apply unimodal_of_steps
  apply tailAccept_steps _ _ _ _ _ tail_pass _ _ prefix_ok
  intro k
  rw [← literal_coeff n k, full_on_orders n (by decide) ords nd complete,← peeledTerms_sound _ _ _ weight_ok]

private theorem canonicalWeight : checkedWeight F = ft := by
  funext s
  unfold ft
  split <;> rfl

private theorem canonicalOrders : hardOrders n F = ords := by
  decide +kernel

def genericCert : HardTailCert :=
  ⟨3704500,3702500,1852074,⟨15722,5,11,115⟩,⟨1852250,[1852250],[3704500]⟩⟩

theorem generic_pass : hardTailCheck F n genericCert=true := by
  apply hardTailCheck_of_table F genericCert (by decide) ords ft canonicalOrders canonicalWeight nd
    (fun s hs => (valid s hs).1)
  · decide +kernel
  · exact tail_pass

theorem verified_by_generic : Unimodal (coefficients 4925220) :=
  hardTailCheck_sound F _ genericCert generic_pass

end HardTail4925220

