import Mathlib.Data.Nat.Choose.Central
import Mathlib.Algebra.GCDMonoid.Finset
import Mathlib.Data.Nat.Sqrt
import Mathlib.Algebra.Polynomial.Derivative
import CompressedPolynomial
import Mathlib.Algebra.Polynomial.Degree.Operations
namespace ZeroDivisors
open Polynomial Finset

/-- Selected clique vertices contribute forced choices, free classes contribute sizes. -/
structure Occupancy where
  forced : ℕ
  sizes : List ℕ
deriving DecidableEq

def Occupancy.capacity (g : Occupancy) := g.forced + g.sizes.sum

/-- Ranks with multiplicity. The initial forced vertices form a single choice. -/
noncomputable def ranksFor : List ℕ → List ℕ
  | [] => [0]
  | m :: ms => ((Finset.range m).powerset.erase ∅).toList.flatMap
      (fun s => (ranksFor ms).map (s.card + ·))

noncomputable def Occupancy.ranks (g : Occupancy) := (ranksFor g.sizes).map (g.forced + ·)

noncomputable def rankPoly (L : List ℕ) : Polynomial ℤ := (L.map (fun k => (X : Polynomial ℤ)^k)).sum

theorem rankPoly_coeff (L : List ℕ) (k : ℕ) : (rankPoly L).coeff k = (L.count k : ℤ) := by
  induction L with
  | nil => simp [rankPoly]
  | cons a t ih =>
    by_cases h : a=k <;> simp_all [rankPoly, coeff_X_pow, add_comm, eq_comm]

theorem rankPoly_shift (L : List ℕ) (j : ℕ) :
    rankPoly (L.map (j+·)) = X^j * rankPoly L := by
  induction L with
  | nil => simp [rankPoly]
  | cons a t ih =>
    simp only [List.map_cons,rankPoly,List.sum_cons] at *
    rw [ih, mul_add, pow_add]

theorem rankPoly_append (L R : List ℕ) : rankPoly (L++R) = rankPoly L + rankPoly R := by
  simp [rankPoly]

theorem rankPoly_flat (S : List α) (f : α → List ℕ) :
    rankPoly (S.flatMap f) = (S.map (fun s => rankPoly (f s))).sum := by
  induction S with
  | nil => simp [rankPoly]
  | cons s t ih => simp [rankPoly_append,ih]

theorem ranksFor_cons (m : ℕ) (ms : List ℕ) :
    rankPoly (ranksFor (m::ms)) = ((1+X)^m-1) * rankPoly (ranksFor ms) := by
  classical
  rw [ranksFor,rankPoly_flat]
  simp only [rankPoly_shift]
  rw [Finset.sum_map_toList]
  rw [← Finset.sum_mul]
  congr 1
  let A := (Finset.range m).powerset
  have e : ∅ ∈ A := by simp [A]
  have r := Finset.sum_erase_add A (fun S : Finset ℕ => (X : Polynomial ℤ)^S.card) e
  simp only [card_empty,pow_zero] at r
  have all : ∑ S ∈ A, (X : Polynomial ℤ)^S.card = (1+X)^m := by
    have h := Finset.prod_add (s := Finset.range m) (fun _ => (X : Polynomial ℤ)) (fun _ => 1)
    simpa [A,add_comm] using h.symm
  rw [← all, ← r, add_sub_cancel_right]
end ZeroDivisors

namespace ZeroDivisors
open Polynomial Finset

theorem ranksFor_le {ms : List ℕ} {k : ℕ} (h : k ∈ ranksFor ms) : k ≤ ms.sum := by
  induction ms generalizing k with
  | nil => simpa [ranksFor] using h
  | cons m ms ih =>
    obtain ⟨S,hS,hm⟩ := List.mem_flatMap.mp h
    obtain ⟨T,hT,rfl⟩ := List.mem_map.mp hm
    have sub := Finset.mem_powerset.mp (Finset.mem_erase.mp (Finset.mem_toList.mp hS)).2
    have bound := Finset.card_le_card sub
    simp at bound
    exact Nat.add_le_add bound (ih hT)

theorem ranksFor_top (ms : List ℕ) (pos : ∀ m ∈ ms, 0<m) : ms.sum ∈ ranksFor ms := by
  induction ms with
  | nil => simp [ranksFor]
  | cons m ms ih =>
    have hm := pos m (by simp)
    apply List.mem_flatMap.mpr
    refine ⟨Finset.range m, ?_, List.mem_map.mpr ⟨ms.sum, ih (fun t ht => pos t (by simp [ht])), ?_⟩⟩
    · simp [Nat.ne_of_gt hm]
    · simp

def occupancyGroups (n : ℕ) (L : List ℕ) : List Occupancy :=
  match L with
  | [] => [⟨0,[]⟩]
  | s :: tail =>
    let rest := occupancyGroups n tail
    let withS := occupancyGroups n (tail.filter (fun t => decide (¬s*t ∣ n)))
    rest ++ (if s*s ∣ n then (List.replicate s.totient (withS.map (fun g => ⟨g.forced+1,g.sizes⟩))).flatten
      else withS.map (fun g => ⟨g.forced,s.totient::g.sizes⟩))
termination_by L.length
decreasing_by all_goals simp_wf; all_goals first | omega | simpa using List.length_filter_le (fun t => !decide (s*t.val ∣ n)) tail.attach

noncomputable def groupPoly (g : Occupancy) := rankPoly g.ranks
noncomputable def groupSum (G : List Occupancy) := (G.map groupPoly).sum

theorem group_formula (g : Occupancy) :
    groupPoly g = X^g.forced * (g.sizes.map (fun m => (1+X : Polynomial ℤ)^m-1)).prod := by
  rw [groupPoly,Occupancy.ranks,rankPoly_shift]
  congr 1
  induction g.sizes with
  | nil => simp [ranksFor,rankPoly]
  | cons m ms ih => simp [ranksFor_cons,ih]

end ZeroDivisors

namespace ZeroDivisors
open Polynomial Finset

private theorem sum_transform (G : List Occupancy) (f : Occupancy → Occupancy) (p : Polynomial ℤ)
    (hf : ∀ g, groupPoly (f g) = p * groupPoly g) : groupSum (G.map f) = p * groupSum G := by
  induction G with
  | nil => simp [groupSum]
  | cons g G ih => simpa [groupSum, hf, mul_add] using congrArg (fun z => p*groupPoly g+z) ih

private theorem sum_copies (G : List Occupancy) (w : ℕ) :
    groupSum (List.replicate w G).flatten = (w : Polynomial ℤ) * groupSum G := by
  induction w with
  | zero => simp [groupSum]
  | succ w ih => simp only [List.replicate_succ,List.flatten_cons, Nat.cast_succ,add_mul,one_mul]
                 simpa [groupSum,add_comm] using congrArg (groupSum G + ·) ih

theorem groups_correct (n : ℕ) (L : List ℕ) :
    groupSum (occupancyGroups n L) = orderRec n (X : Polynomial ℤ) L := by
  cases hl : L with
  | nil => simp [occupancyGroups,groupSum,group_formula,orderRec]
  | cons s tail =>
    subst L
    let F := tail.filter (fun t => decide (¬s*t ∣ n))
    have r := groups_correct n tail
    have f := groups_correct n F
    rw [occupancyGroups.eq_2,orderRec.eq_2]
    have app (A B : List Occupancy) : groupSum (A++B) = groupSum A + groupSum B := by simp [groupSum]
    rw [app,r]
    by_cases h : s*s ∣ n
    · rw [if_pos h,if_pos h,sum_copies,sum_transform _ _ X, ← f]
      · ring
      · intro g; simp [group_formula,pow_succ]; ring
    · rw [if_neg h,if_neg h,sum_transform _ _ ((1+X)^s.totient-1), ← f]
      intro g; simp [group_formula]; ring
termination_by L.length
decreasing_by all_goals subst_vars; all_goals simp_wf <;> exact List.length_filter_le _ _

theorem graph_group_expansion (n : ℕ) (hn : 0<n) :
    blockPoly n (vertices n).toFinset = groupSum (occupancyGroups n (properOrders n)) := by
  rw [groups_correct,full_orderRec n hn]
end ZeroDivisors
namespace ZeroDivisors
open Polynomial Finset

theorem group_sizes_pos (n : ℕ) (L : List ℕ) (pos : ∀ s ∈ L, 0<s)
    (g : Occupancy) (hg : g ∈ occupancyGroups n L) : ∀ m ∈ g.sizes, 0<m := by
  cases hl : L with
  | nil => subst L; simp [occupancyGroups] at hg; subst g; simp
  | cons s tail =>
    subst L
    let F := tail.filter (fun t => decide (¬s*t ∣ n))
    have pt : ∀ t ∈ tail, 0<t := fun t ht => pos t (by simp [ht])
    have pf : ∀ t ∈ F, 0<t := fun t ht => pt t (List.mem_filter.mp ht).1
    rw [occupancyGroups.eq_2] at hg
    rcases List.mem_append.mp hg with h | h
    · exact group_sizes_pos n tail pt g h
    · split at h
      · obtain ⟨A,hA,hm⟩ := List.mem_flatten.mp h
        have e := (List.mem_replicate.mp hA).2
        subst A
        obtain ⟨q,hq,rfl⟩ := List.mem_map.mp hm
        exact group_sizes_pos n F pf q hq
      · obtain ⟨q,hq,rfl⟩ := List.mem_map.mp h
        intro m hm
        rcases List.mem_cons.mp hm with rfl | h'
        · exact Nat.totient_pos.mpr (pos s (by simp))
        · exact group_sizes_pos n F pf q hq m h'
termination_by L.length
decreasing_by all_goals subst_vars; all_goals simp_wf <;> exact List.length_filter_le _ _

theorem group_rank_le {g : Occupancy} {k : ℕ} (hk : k ∈ g.ranks) : k ≤ g.capacity := by
  obtain ⟨t,ht,rfl⟩ := List.mem_map.mp hk
  exact Nat.add_le_add_left (ranksFor_le ht) _

theorem group_rank_top {g : Occupancy} (p : ∀ m ∈ g.sizes, 0<m) : g.capacity ∈ g.ranks :=
  List.mem_map.mpr ⟨_,ranksFor_top _ p,rfl⟩

theorem groupSum_ranks (G : List Occupancy) : groupSum G = rankPoly (G.flatMap Occupancy.ranks) := by
  rw [rankPoly_flat]; rfl

def graphAlpha (n : ℕ) := (allGraphSets n (vertices n).toFinset).sup Finset.card

theorem group_rank_exists (n k : ℕ) (hn : 0<n) :
    (∃ g ∈ occupancyGroups n (properOrders n), k ∈ g.ranks) ↔
    ∃ S ∈ allGraphSets n (vertices n).toFinset, S.card = k := by
  have e := congrArg (fun p : Polynomial ℤ => p.coeff k) (graph_group_expansion n hn)
  simp only [blockPoly_coeff,groupSum_ranks,rankPoly_coeff] at e
  have en := Int.ofNat_inj.mp e
  rw [← List.mem_flatMap, ← List.count_pos_iff, ← en]
  simp only [graphCount,Finset.card_pos,Finset.Nonempty,graphSets,allGraphSets,Finset.mem_filter,
    Finset.mem_powersetCard,Finset.mem_powerset]
  constructor <;> rintro ⟨S,h⟩ <;> exact ⟨S,by tauto⟩

theorem group_capacity_le_alpha (n : ℕ) (hn : 0<n) (g : Occupancy)
    (h : g ∈ occupancyGroups n (properOrders n)) : g.capacity ≤ graphAlpha n := by
  have pos : ∀ s ∈ properOrders n, 0<s := by
    intro s hs; simp [properOrders] at hs; omega
  obtain ⟨S,hS,eq⟩ := (group_rank_exists n _ hn).mp ⟨g,h,group_rank_top (group_sizes_pos n _ pos g h)⟩
  rw [← eq]
  exact Finset.le_sup (f := Finset.card) hS

theorem group_capacity_attained (n : ℕ) (hn : 0<n) :
    ∃ g ∈ occupancyGroups n (properOrders n), g.capacity = graphAlpha n := by
  have ne : (allGraphSets n (vertices n).toFinset).Nonempty := ⟨∅,by simp [allGraphSets]⟩
  obtain ⟨S,hS,e⟩ := Finset.exists_mem_eq_sup _ ne Finset.card
  obtain ⟨g,hg,hk⟩ := (group_rank_exists n (graphAlpha n) hn).mpr ⟨S,hS,e.symm⟩
  exact ⟨g,hg,le_antisymm (group_capacity_le_alpha n hn g hg) (group_rank_le hk)⟩
end ZeroDivisors

namespace ZeroDivisors
open Polynomial Finset
theorem group_coeff_nonneg (g : Occupancy) (k : ℕ) : 0 ≤ (groupPoly g).coeff k := by
  rw [groupPoly,rankPoly_coeff]; positivity

theorem group_degree (g : Occupancy) (p : ∀ m ∈ g.sizes, 0<m) :
    (groupPoly g).natDegree = g.capacity := by
  apply le_antisymm
  · apply Polynomial.natDegree_le_iff_coeff_eq_zero.mpr
    intro k hk
    rw [groupPoly,rankPoly_coeff]
    have nh : k ∉ g.ranks := fun h => (Nat.not_le_of_lt hk) (group_rank_le h)
    have hz : ¬0 < g.ranks.count k := fun h => nh (List.count_pos_iff.mp h)
    exact_mod_cast Nat.eq_zero_of_not_pos hz
  · apply Polynomial.le_natDegree_of_ne_zero
    rw [groupPoly,rankPoly_coeff]
    exact_mod_cast (List.count_pos_iff.mpr (group_rank_top p)).ne'

theorem alpha_choose_le (n k : ℕ) :
    (graphAlpha n).choose k ≤ graphCount n k (vertices n).toFinset := by
  have ne : (allGraphSets n (vertices n).toFinset).Nonempty := ⟨∅,by simp [allGraphSets]⟩
  obtain ⟨S,hS,e⟩ := Finset.exists_mem_eq_sup _ ne Finset.card
  have hs := Finset.mem_filter.mp hS
  unfold graphAlpha
  rw [e, ← Finset.card_powersetCard]
  apply Finset.card_le_card
  intro T hT
  obtain ⟨sub,card⟩ := Finset.mem_powersetCard.mp hT
  apply Finset.mem_filter.mpr
  exact ⟨Finset.mem_powersetCard.mpr ⟨sub.trans (Finset.mem_powerset.mp hs.1),card⟩,
    fun a ha b hb => hs.2 a (sub ha) b (sub hb)⟩
end ZeroDivisors

namespace ZeroDivisors

theorem square_classes_join {n s t : ℕ} (hs : s*s ∣ n) (ht : t*t ∣ n) : s*t ∣ n := by
  apply (Nat.pow_dvd_pow_iff (by decide : 2 ≠ 0)).mp
  simpa [pow_two,Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm] using Nat.mul_dvd_mul hs ht

theorem forced_bound (n : ℕ) (L : List ℕ) (g : Occupancy) (hg : g ∈ occupancyGroups n L) :
    g.forced ≤ 1 ∧ (g.forced ≠ 0 → ∃ t ∈ L, t*t ∣ n) := by
  cases hl : L with
  | nil => subst L; simp [occupancyGroups] at hg; subst g; simp
  | cons s tail =>
    subst L
    let F := tail.filter (fun t => decide (¬s*t ∣ n))
    rw [occupancyGroups.eq_2] at hg
    rcases List.mem_append.mp hg with h | h
    · obtain ⟨le,wit⟩ := forced_bound n tail g h
      refine ⟨le,fun ne => ?_⟩
      obtain ⟨t,ht,d⟩ := wit ne
      exact ⟨t,by simp [ht],d⟩
    · split at h
      next hs =>
        obtain ⟨A,hA,hm⟩ := List.mem_flatten.mp h
        have e := (List.mem_replicate.mp hA).2
        subst A
        obtain ⟨q,hq,rfl⟩ := List.mem_map.mp hm
        have ih := forced_bound n F q hq
        have z : q.forced = 0 := by
          by_contra ne
          obtain ⟨t,ht,d⟩ := ih.2 ne
          have out := (List.mem_filter.mp ht).2
          simp only [decide_eq_true_eq] at out
          exact out (square_classes_join hs d)
        exact ⟨by simp [z],fun _ => ⟨s,by simp,hs⟩⟩
      next =>
        obtain ⟨q,hq,rfl⟩ := List.mem_map.mp h
        obtain ⟨le,wit⟩ := forced_bound n F q hq
        refine ⟨le,fun ne => ?_⟩
        obtain ⟨t,ht,d⟩ := wit ne
        exact ⟨t,List.mem_cons_of_mem _ (List.mem_filter.mp ht).1,d⟩
termination_by L.length
decreasing_by all_goals subst_vars; all_goals simp_wf <;> exact List.length_filter_le _ _
end ZeroDivisors

namespace ZeroDivisors
open Polynomial Finset
private def PosCoeff (p : Polynomial ℤ) := ∀ k, 0 ≤ p.coeff k
private noncomputable def deficit (T : ℕ) (p : Polynomial ℤ) := (1+X)*p.derivative - C (T : ℤ)*p
private theorem pos_mul {p q : Polynomial ℤ} (hp : PosCoeff p) (hq : PosCoeff q) :
    PosCoeff (p*q) := by
  intro k; rw [coeff_mul]; exact Finset.sum_nonneg fun i _ => mul_nonneg (hp _) (hq _)

private theorem deficit_prod {p q : Polynomial ℤ} {T U : ℕ}
    (hp : PosCoeff p) (hq : PosCoeff q) (dp : PosCoeff (deficit T p)) (dq : PosCoeff (deficit U q)) :
    PosCoeff (deficit (T+U) (p*q)) := by
  have e : deficit (T+U) (p*q) = deficit T p*q+p*deficit U q := by
    simp [deficit,derivative_mul]; ring
  intro k; rw [e,coeff_add]
  exact add_nonneg (pos_mul dp hq k) (pos_mul hp dq k)

private theorem free_deficit (m : ℕ) : deficit m ((1+X)^m-1) = C (m : ℤ) := by
  cases m with
  | zero => simp [deficit]
  | succ m =>
    unfold deficit
    rw [derivative_sub,derivative_pow_succ]
    simp [pow_succ]
    ring

private theorem forced_deficit (j : ℕ) : PosCoeff (deficit j (X^j)) := by
  cases j with
  | zero => intro k; simp [deficit]
  | succ j =>
    have e : deficit (j+1) (X^(j+1)) = C ((j+1 : ℕ) : ℤ)*X^j := by
      unfold deficit
      rw [derivative_pow_succ]
      simp [pow_succ]; ring
    intro k; rw [e,coeff_C_mul,coeff_X_pow]; split <;> simp <;> omega

private theorem free_group_deficit (ms : List ℕ) : PosCoeff (deficit ms.sum (rankPoly (ranksFor ms))) := by
  induction ms with
  | nil => intro k; simp [deficit,ranksFor,rankPoly]
  | cons m ms ih =>
    rw [ranksFor_cons,List.sum_cons]
    apply deficit_prod _ _ _ ih
    · have e : rankPoly (ranksFor [m]) = (1+X)^m-1 := by
        rw [ranksFor_cons]; simp [ranksFor,rankPoly]
      intro k; rw [← e,rankPoly_coeff]; positivity
    · intro k; rw [rankPoly_coeff]; positivity
    · intro k; rw [free_deficit,coeff_C]; split <;> simp

theorem group_extension (g : Occupancy) (k : ℕ) :
    ((g.capacity : ℤ)-k)*(groupPoly g).coeff k ≤ ((k : ℤ)+1)*(groupPoly g).coeff (k+1) := by
  have d : PosCoeff (deficit g.capacity (groupPoly g)) := by
    rw [groupPoly,Occupancy.ranks,rankPoly_shift,Occupancy.capacity]
    apply deficit_prod _ _ (forced_deficit _) (free_group_deficit _)
    · intro i; rw [coeff_X_pow]; split <;> simp
    · intro i; rw [rankPoly_coeff]; positivity
  have h := d k
  cases k with
  | zero => simp [deficit,add_mul,coeff_derivative] at *; linarith
  | succ k =>
    simp [deficit,add_mul,coeff_derivative] at h
    push_cast
    nlinarith only [h]
end ZeroDivisors


namespace ZeroDivisors
open Finset
theorem clique_weight_le_sqrt (n : ℕ) (hn : 0<n) (S : Finset ℕ)
    (hs : ∀ s ∈ S, s*s ∣ n) : ∑ s ∈ S, s.totient ≤ n.sqrt := by
  let M := S.lcm id
  have each (s : ℕ) (h : s ∈ S) : s ∣ n := dvd_trans (dvd_mul_right s s) (hs s h)
  have md : M ∣ n := Finset.lcm_dvd each
  have mp : 0<M := Nat.pos_of_dvd_of_pos md hn
  have prod (s : ℕ) (h : s ∈ S) : M * s ∣ n := by
    rw [Nat.mul_comm, ← Nat.dvd_div_iff_mul_dvd (each s h)]
    apply Finset.lcm_dvd
    intro t ht
    exact (Nat.dvd_div_iff_mul_dvd (each s h)).mpr (square_classes_join (hs s h) (hs t ht))
  have square : M*M ∣ n := by
    rw [← Nat.dvd_div_iff_mul_dvd md]
    apply Finset.lcm_dvd
    intro t ht
    apply (Nat.dvd_div_iff_mul_dvd md).mpr
    simpa [Nat.mul_comm] using prod t ht
  calc
    ∑ s ∈ S, s.totient ≤ ∑ s ∈ M.divisors, s.totient := by
      apply Finset.sum_le_sum_of_subset_of_nonneg
      · intro t ht
        exact Nat.mem_divisors.mpr ⟨Finset.dvd_lcm (f := id) ht,mp.ne'⟩
      · intros; omega
    _ = M := Nat.sum_totient M
    _ ≤ n.sqrt := Nat.le_sqrt.mpr (Nat.le_of_dvd hn square)
end ZeroDivisors

namespace ZeroDivisors
open Finset
def cliqueWeight (n : ℕ) (L : List ℕ) :=
  (L.map (fun s => if s*s ∣ n then s.totient else 0)).sum

private theorem weight_mono {L R : List ℕ} (h : L.Sublist R) (n : ℕ) : cliqueWeight n L ≤ cliqueWeight n R := by
  induction h with
  | slnil => simp
  | cons _ _ ih => simp [cliqueWeight] at *; omega
  | cons_cons _ _ ih => simp [cliqueWeight] at *; omega

private theorem weight_zero (n : ℕ) (L : List ℕ) (h : ∀ t ∈ L, ¬t*t ∣ n) : cliqueWeight n L = 0 := by
  induction L with
  | nil => rfl
  | cons s t ih =>
    have rest := ih (fun x hx => h x (by simp [hx]))
    simpa [cliqueWeight,h s (by simp)] using rest

private theorem complete_filter_zero {n s : ℕ} (L : List ℕ) (hs : s*s ∣ n) :
    cliqueWeight n (L.filter (fun t => decide (¬s*t ∣ n))) = 0 := by
  apply weight_zero
  intro t ht hd
  exact (of_decide_eq_true (List.mem_filter.mp ht).2) (square_classes_join hs hd)

theorem cliqueWeight_bound (n : ℕ) (hn : 0<n) (L : List ℕ) (nd : L.Nodup) :
    cliqueWeight n L ≤ n.sqrt := by
  let C := L.toFinset.filter (fun s => s*s ∣ n)
  have eq : cliqueWeight n L = ∑ s ∈ C, s.totient := by
    unfold cliqueWeight C
    rw [Finset.sum_filter]
    exact (List.sum_toFinset _ nd).symm
  rw [eq]
  exact clique_weight_le_sqrt n hn C (fun _ ht => (Finset.mem_filter.mp ht).2)

private theorem flatten_copies_len (w : ℕ) (l : List α) :
    (List.replicate w l).flatten.length = w*l.length := by
  induction w with
  | zero => simp
  | succ w ih => simp [List.replicate_succ,ih,Nat.succ_mul,Nat.add_comm]

theorem group_count_bound (n : ℕ) (L : List ℕ) :
    (occupancyGroups n L).length ≤ (1+cliqueWeight n L)*2^L.length := by
  cases hl : L with
  | nil => simp [occupancyGroups,cliqueWeight]
  | cons s tail =>
    subst L
    let F := tail.filter (fun t => decide (¬s*t ∣ n))
    have ht := group_count_bound n tail
    have hf := group_count_bound n F
    have len : F.length ≤ tail.length := List.length_filter_le _ _
    have pw := Nat.pow_le_pow_right (by decide : 0<2) len
    rw [occupancyGroups.eq_2,List.length_append]
    by_cases hs : s*s ∣ n
    · have wz : cliqueWeight n F = 0 := complete_filter_zero tail hs
      simp [wz] at hf
      have he := Nat.mul_le_mul_left s.totient (hf.trans pw)
      simp only [if_pos hs, flatten_copies_len,List.length_map]
      change _ ≤ (1+((if s*s ∣ n then s.totient else 0)+cliqueWeight n tail))*2^(tail.length+1)
      rw [if_pos hs,pow_succ]
      change (occupancyGroups n tail).length + s.totient*(occupancyGroups n F).length ≤ _
      nlinarith
    · have wm : cliqueWeight n F ≤ cliqueWeight n tail := weight_mono List.filter_sublist _
      have bound := hf.trans (Nat.mul_le_mul (Nat.add_le_add_left wm 1) pw)
      simp only [if_neg hs,List.length_map]
      change (occupancyGroups n tail).length+(occupancyGroups n F).length ≤
        (1+((if s*s ∣ n then s.totient else 0)+cliqueWeight n tail))*2^(tail.length+1)
      rw [if_neg hs,zero_add,pow_succ,← Nat.mul_assoc]
      omega
termination_by L.length
decreasing_by all_goals subst_vars; all_goals simp_wf <;> exact List.length_filter_le _ _
end ZeroDivisors

namespace ZeroDivisors
def Occupancy.minimum (g : Occupancy) := g.forced + g.sizes.length
def boundedGroups (G : List Occupancy) (k : ℕ) := (G.filter (fun g => decide (g.minimum ≤ k))).length
private def allowance (l w : ℕ) : ℕ → ℕ
  | 0 => 1
  | k+1 => (l+1)^(k+1)+w*(l+1)^k

private theorem allowance_mono {a b u v : ℕ} (le : a≤b) (lw : u≤v) (k : ℕ) :
    allowance a u k ≤ allowance b v k := by
  cases k with
  | zero => rfl
  | succ k =>
    exact Nat.add_le_add (Nat.pow_le_pow_left (by omega) _) (Nat.mul_le_mul lw (Nat.pow_le_pow_left (by omega) _))

private theorem power_increment (d k : ℕ) :
    d^(k+1)+d^k ≤ (d+1)^(k+1) := by
  rw [pow_succ, pow_succ (d+1)]
  nlinarith [Nat.pow_le_pow_left (Nat.le_succ d) k,
    Nat.mul_le_mul_right (d+1) (Nat.pow_le_pow_left (Nat.le_succ d) k)]

private theorem allowance_free (l w k : ℕ) :
    allowance l w (k+1) + allowance l w k ≤ allowance (l+1) w (k+1) := by
  cases k with
  | zero => simp [allowance]
  | succ k =>
    have a := power_increment (l+1) (k+1)
    have b := Nat.mul_le_mul_left w (power_increment (l+1) k)
    simp only [allowance,Nat.mul_add] at *
    omega

private theorem bound_append (A B : List Occupancy) (k : ℕ) :
    boundedGroups (A++B) k = boundedGroups A k + boundedGroups B k := by simp [boundedGroups]

private theorem bound_copies (A : List Occupancy) (w k : ℕ) :
    boundedGroups (List.replicate w A).flatten k = w*boundedGroups A k := by
  induction w with
  | zero => simp [boundedGroups]
  | succ w ih => simp [List.replicate_succ,bound_append,ih,Nat.succ_mul,Nat.add_comm]

private theorem bound_map (A : List Occupancy) (f : Occupancy → Occupancy)
    (hf : ∀ g, (f g).minimum = g.minimum+1) (k : ℕ) :
    boundedGroups (A.map f) k = (match k with | 0 => 0 | j+1 => boundedGroups A j) := by
  cases k with
  | zero =>
    induction A with
    | nil => rfl
    | cons a A ih => simpa [boundedGroups,List.filter_cons,hf] using ih
  | succ j =>
    induction A with
    | nil => rfl
    | cons a A ih =>
      by_cases h : a.minimum ≤ j <;> simpa [boundedGroups,List.filter_cons,hf,h] using ih
end ZeroDivisors

namespace ZeroDivisors
private theorem bounded_aux (n : ℕ) (L : List ℕ) (k : ℕ) :
    boundedGroups (occupancyGroups n L) k ≤ allowance L.length (cliqueWeight n L) k := by
  cases hl : L with
  | nil => cases k <;> simp [occupancyGroups,boundedGroups,Occupancy.minimum,allowance,cliqueWeight]
  | cons s tail =>
    subst L
    let F := tail.filter (fun t => decide (¬s*t ∣ n))
    have len : F.length ≤ tail.length := List.length_filter_le _ _
    have wt : cliqueWeight n F ≤ cliqueWeight n tail := weight_mono List.filter_sublist _
    have rest := bounded_aux n tail k
    have cf : ∀ g : Occupancy, (Occupancy.mk (g.forced+1) g.sizes).minimum = g.minimum+1 := by
      intro g; simp [Occupancy.minimum]; omega
    have fr : ∀ g : Occupancy, (Occupancy.mk g.forced (s.totient::g.sizes)).minimum = g.minimum+1 := by
      intro g; simp [Occupancy.minimum]; omega
    rw [occupancyGroups.eq_2,bound_append]
    by_cases hs : s*s ∣ n
    · rw [if_pos hs,bound_copies,bound_map _ _ cf]
      have zero : cliqueWeight n F = 0 := complete_filter_zero tail hs
      cases k with
      | zero => simpa [allowance] using rest
      | succ k =>
        have hb := bounded_aux n F k
        rw [zero] at hb
        have small : boundedGroups (occupancyGroups n F) k ≤ (tail.length+1)^k := by
          apply hb.trans
          cases k <;> simp [allowance,Nat.pow_le_pow_left (Nat.succ_le_succ len)]
        have grow := Nat.mul_le_mul_left s.totient small
        have r := rest.trans (allowance_mono (Nat.le_succ _) (le_refl _) _)
        have g := grow.trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (Nat.le_succ _) k))
        change _ + s.totient * boundedGroups (occupancyGroups n F) k ≤ _
        have w : cliqueWeight n (s::tail) = s.totient + cliqueWeight n tail := by simp [cliqueWeight,hs]
        simp only [List.length_cons,allowance,w,Nat.add_mul,Nat.succ_eq_add_one] at *
        omega
    · rw [if_neg hs,bound_map _ _ fr]
      have w : cliqueWeight n (s::tail) = cliqueWeight n tail := by simp [cliqueWeight,hs]
      rw [w]
      cases k with
      | zero => simpa [allowance] using rest
      | succ k =>
        have hb := (bounded_aux n F k).trans (allowance_mono len wt k)
        exact (Nat.add_le_add rest hb).trans (allowance_free _ _ _)
termination_by L.length
decreasing_by all_goals subst_vars; all_goals simp_wf <;> exact List.length_filter_le _ _

theorem low_rank_group_count (n : ℕ) (hn : 0<n) (L : List ℕ) (nd : L.Nodup) (k : ℕ) :
    boundedGroups (occupancyGroups n L) (k+1) ≤
      (L.length+1)^(k+1) + n.sqrt*(L.length+1)^k := by
  exact (bounded_aux _ _ _).trans (allowance_mono (le_refl _) (cliqueWeight_bound n hn L nd) (k+1))
end ZeroDivisors

namespace ZeroDivisors
private theorem rank_min_free {k : ℕ} {ms : List ℕ} (h : k ∈ ranksFor ms) : ms.length ≤ k := by
  induction ms generalizing k with
  | nil => simp
  | cons m ms ih =>
    obtain ⟨S,hS,hm⟩ := List.mem_flatMap.mp h
    obtain ⟨T,hT,rfl⟩ := List.mem_map.mp hm
    have hp := Finset.card_pos.mpr (Finset.nonempty_iff_ne_empty.mpr
      (Finset.mem_erase.mp (Finset.mem_toList.mp hS)).1)
    have ht := ih hT
    simp; omega

theorem rank_minimum {k : ℕ} {g : Occupancy} (h : k ∈ g.ranks) : g.minimum ≤ k := by
  obtain ⟨t,ht,rfl⟩ := List.mem_map.mp h
  exact Nat.add_le_add_left (rank_min_free ht) _

theorem active_group_count (n : ℕ) (hn : 0<n) (L : List ℕ) (nd : L.Nodup) (k : ℕ) :
    ((occupancyGroups n L).filter (fun g => decide ((k+1) ∈ g.ranks))).length ≤
      (L.length+1)^(k+1) + n.sqrt*(L.length+1)^k := by
  apply le_trans _ (low_rank_group_count n hn L nd k)
  unfold boundedGroups
  generalize occupancyGroups n L = G
  induction G with
  | nil => simp
  | cons g gs ih =>
    by_cases h : k+1 ∈ g.ranks
    · simp [h,rank_minimum h,ih]
    · by_cases p : g.minimum ≤ k+1 <;> simp [h,p] <;> omega
end ZeroDivisors

namespace ZeroDivisors
open Finset Polynomial
private theorem flat_const_len (L : List α) (f : α → List β) (c : ℕ) (hf : ∀ a, (f a).length = c) :
    (L.flatMap f).length = L.length*c := by
  induction L with
  | nil => simp
  | cons a L ih => simp [ih,hf,Nat.succ_mul,Nat.add_comm]

private theorem ranks_len (ms : List ℕ) : (ranksFor ms).length ≤ 2^ms.sum := by
  induction ms with
  | nil => simp [ranksFor]
  | cons m ms ih =>
    rw [ranksFor,flat_const_len _ (fun s : Finset ℕ => (ranksFor ms).map (s.card + ·)) (ranksFor ms).length (fun _ => List.length_map _),List.sum_cons,pow_add]
    apply Nat.mul_le_mul _ ih
    simpa using (Finset.card_le_card (Finset.erase_subset (∅ : Finset ℕ) (range m).powerset))

theorem group_coeff_bound (g : Occupancy) (k : ℕ) : (groupPoly g).coeff k ≤ (2:ℤ)^g.capacity := by
  rw [groupPoly,rankPoly_coeff]
  have h := List.count_le_length (a := k) (l := g.ranks)
  have h' : g.ranks.length ≤ 2^g.sizes.sum := by simpa [Occupancy.ranks] using ranks_len g.sizes
  exact_mod_cast h.trans (h'.trans (Nat.pow_le_pow_right (by decide) (Nat.le_add_left _ _)))

private theorem single_growth (g : Occupancy) (k : ℕ) :
    (groupPoly g).coeff k -
      (if k ∈ g.ranks then ((k:ℤ)+2)*(2*4^k) else 0) ≤
      ((k:ℤ)+1)*((groupPoly g).coeff (k+1)-(groupPoly g).coeff k) := by
  have nn := group_coeff_nonneg g (k+1)
  have nn' := group_coeff_nonneg g k
  by_cases active : k ∈ g.ranks
  · rw [if_pos active]
    by_cases large : 2*k+2 ≤ g.capacity
    · have h := group_extension g k
      have cap : (2:ℤ)*k+2 ≤ g.capacity := by exact_mod_cast large
      have := mul_nonneg (sub_nonneg.mpr cap) nn'
      have cost : 0 ≤ ((k:ℤ)+2)*(2*4^k) := by positivity
      nlinarith
    · have b := group_coeff_bound g k
      have c : (2:ℤ)^g.capacity ≤ 2^(2*k+1) := by
        apply pow_le_pow_right₀ (by norm_num); omega
      have eq : (2:ℤ)^(2*k+1) = 2*4^k := by rw [pow_succ,pow_mul]; ring_nf
      rw [eq] at c
      have := mul_nonneg (show 0 ≤ (k:ℤ)+2 by positivity) (sub_nonneg.mpr (b.trans c))
      have := mul_nonneg (show 0 ≤ (k:ℤ)+1 by positivity) nn
      nlinarith
  · rw [if_neg active]
    have h : (groupPoly g).coeff k = 0 := by
      rw [groupPoly,rankPoly_coeff]
      have hn : ¬0 < List.count k g.ranks := fun h => active (List.count_pos_iff.mp h)
      simp [Nat.eq_zero_of_not_pos hn]
    rw [h,zero_sub,sub_zero]; positivity
end ZeroDivisors

namespace ZeroDivisors
theorem minimum_le_orders (n : ℕ) (L : List ℕ) (g : Occupancy) (hg : g ∈ occupancyGroups n L) :
    g.minimum ≤ L.length := by
  cases hl : L with
  | nil => subst L; simp [occupancyGroups] at hg; subst g; simp [Occupancy.minimum]
  | cons s tail =>
    subst L
    let F := tail.filter (fun t => decide (¬s*t ∣ n))
    have len : F.length ≤ tail.length := List.length_filter_le _ _
    rw [occupancyGroups.eq_2] at hg
    rcases List.mem_append.mp hg with h | h
    · exact (minimum_le_orders n tail g h).trans (Nat.le_succ _)
    · split at h
      · obtain ⟨A,hA,hm⟩ := List.mem_flatten.mp h
        have e := (List.mem_replicate.mp hA).2
        subst A
        obtain ⟨q,hq,rfl⟩ := List.mem_map.mp hm
        have b := minimum_le_orders n F q hq
        simp [Occupancy.minimum] at *; omega
      · obtain ⟨q,hq,rfl⟩ := List.mem_map.mp h
        have b := minimum_le_orders n F q hq
        simp [Occupancy.minimum] at *; omega
termination_by L.length
decreasing_by all_goals subst_vars; all_goals simp_wf <;> exact List.length_filter_le _ _
end ZeroDivisors
namespace ZeroDivisors
open Polynomial
noncomputable def activeCount (G : List Occupancy) (k : ℕ) :=
  (G.filter (fun g => decide (k ∈ g.ranks))).length

theorem groups_growth (G : List Occupancy) (k : ℕ) :
    (groupSum G).coeff k - ((k:ℤ)+2)*(2*4^k)*activeCount G k ≤
      ((k:ℤ)+1)*((groupSum G).coeff (k+1)-(groupSum G).coeff k) := by
  induction G with
  | nil => simp [groupSum,activeCount]
  | cons g G ih =>
    have h := single_growth g k
    have eq : groupSum (g::G) = groupPoly g + groupSum G := by simp [groupSum]
    rw [eq,coeff_add,coeff_add]
    by_cases a : k ∈ g.ranks
    · have e : activeCount (g::G) k = activeCount G k + 1 := by simp [activeCount,a]
      rw [e]; simp only [if_pos a] at h; push_cast; nlinarith
    · have e : activeCount (g::G) k = activeCount G k := by simp [activeCount,a]
      rw [e]; simp only [if_neg a] at h; nlinarith

theorem graph_growth_of_count (n k C : ℕ) (hn : 0<n)
    (c : activeCount (occupancyGroups n (properOrders n)) k ≤ C)
    (lower : (k+2)*(2*4^k)*C < (graphAlpha n).choose k) :
    coefficient n k < coefficient n (k+1) := by
  have h := groups_growth (occupancyGroups n (properOrders n)) k
  rw [← graph_group_expansion n hn,blockPoly_coeff,blockPoly_coeff,
    graphCount_eq_coefficient,graphCount_eq_coefficient] at h
  have al := alpha_choose_le n k
  rw [graphCount_eq_coefficient] at al
  have lt := (Nat.mul_le_mul_left ((k+2)*(2*4^k)) c).trans_lt (lower.trans_le al)
  have strict : ((k:ℤ)+2)*(2*4^k)*(activeCount (occupancyGroups n (properOrders n)) k : ℤ) <
      (coefficient n k : ℤ) := by exact_mod_cast lt
  by_contra! hf
  have neg : (coefficient n (k+1) : ℤ)-(coefficient n k : ℤ) ≤ 0 := by omega
  have := mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ (k:ℤ)+1 by positivity) neg
  linarith

theorem graph_growth_early (n j : ℕ) (hn : 0<n)
    (h : (j+1+2)*(2*4^(j+1))*(((properOrders n).length+1)^(j+1)+n.sqrt*((properOrders n).length+1)^j)
      < (graphAlpha n).choose (j+1)) : coefficient n (j+1) < coefficient n (j+2) :=
  graph_growth_of_count _ _ _ hn (active_group_count n hn _ (List.nodup_range.filter _) j) h

theorem graph_growth_mid (n k : ℕ) (hn : 0<n)
    (h : (k+2)*(2*4^k)*((1+n.sqrt)*2^(properOrders n).length) < (graphAlpha n).choose k) :
    coefficient n k < coefficient n (k+1) := by
  apply graph_growth_of_count n k _ hn _ h
  apply (List.length_filter_le _ _).trans
  apply (group_count_bound n _).trans
  exact Nat.mul_le_mul_right _ (Nat.add_le_add_left (cliqueWeight_bound n hn _ (List.nodup_range.filter _)) _)
end ZeroDivisors

namespace ZeroDivisors
private def earlyCost (D W j : ℕ) := (j+3)*(2*4^(j+1))*(D^(j+1)+W*D^j)

private theorem early_cost_growth (D W j : ℕ) : earlyCost D W (j+1) ≤ 8*D*earlyCost D W j := by
  unfold earlyCost
  simp only [pow_succ]
  nlinarith only [Nat.zero_le (4^j*D^j*D^2), Nat.zero_le (4^j*D^j*D*W),
    Nat.zero_le (j*4^j*D^j*D^2),Nat.zero_le (j*4^j*D^j*D*W)]

theorem early_arithmetic (A D W H j : ℕ) (hh : 50 ≤ H) (hd : D ≤ H) (hp : 0<D)
    (ha : 144*H^2 ≤ A) (hw : 24*W ≤ A) (hj : j+2 ≤ 2*H) :
    earlyCost D W (j+1) < A.choose (j+2) := by
  have dl : 300*D ≤ A := by nlinarith [Nat.mul_le_mul_left H hh]
  have sum : D+W ≤ A := by omega
  induction j with
  | zero =>
    simp only [earlyCost, Nat.reduceAdd, pow_two, pow_one]
    rw [Nat.choose_two_right]
    have xx := Nat.mul_le_mul (show 256*D+2 ≤ A-1 by omega) sum
    have yy : 256*(D*D+W*D)+2 ≤ A*(A-1) := by nlinarith
    omega
  | succ j ih =>
    have old := ih (by omega)
    have rk : 8*D*(j+3) ≤ A-(j+2) := by
      have m := Nat.mul_le_mul hd (show j+3 ≤ 2*H by omega)
      have hh' := Nat.mul_le_mul_left H hh
      have ja : j+2 ≤ A := by nlinarith
      nlinarith [Nat.sub_add_cancel ja]
    have gr : 8*D*A.choose (j+2) ≤ A.choose (j+3) := by
      apply Nat.le_of_mul_le_mul_right (c := j+3) _ (by omega)
      rw [Nat.choose_succ_right_eq A (j+2)]
      nlinarith only [Nat.mul_le_mul_left (A.choose (j+2)) rk]
    exact (early_cost_growth D W (j+1)).trans_lt ((Nat.mul_lt_mul_of_pos_left old (by positivity : 0<8*D)).trans_le gr)

theorem graph_growth_through_2H (n H j : ℕ) (hn : 0<n) (hh : 50≤H)
    (hd : (properOrders n).length+1 ≤ H) (ha : 144*H^2 ≤ graphAlpha n)
    (hw : 24*n.sqrt ≤ graphAlpha n) (hj : j+2 ≤ 2*H) :
    coefficient n (j+2) < coefficient n (j+3) :=
  graph_growth_early n (j+1) hn (early_arithmetic _ _ _ _ _ hh hd (by omega) ha hw hj)
end ZeroDivisors



namespace ZeroDivisors
private theorem grow_top_step (k t : ℕ) (ht : t+1 ≤ k) :
    3*(2*k+t).choose k ≤ 2*(2*k+t+1).choose k := by
  have eq := Nat.choose_mul_succ_eq (2*k+t) k
  have sub : 2*k+t+1-k=k+t+1 := by omega
  rw [sub] at eq
  apply Nat.le_of_mul_le_mul_right (c := k+t+1) _ (by omega)
  nlinarith only [Nat.mul_le_mul_left ((2*k+t).choose k) (show 3*(k+t+1) ≤ 2*(2*k+t+1) by omega),eq]

theorem double_top_growth (k H : ℕ) (h : 2*H≤k) :
    2^H*(2*k).choose k ≤ (2*k+2*H).choose k := by
  induction H with
  | zero => simp
  | succ H ih =>
    have old := ih (by omega)
    have a := grow_top_step k (2*H) (by omega)
    have b := grow_top_step k (2*H+1) (by omega)
    rw [pow_succ]
    have E : 2*k+2*(H+1)=2*k+2*H+1+1 := by omega
    rw [E]
    rw [← Nat.add_assoc (2*k) (2*H) 1] at b
    nlinarith

theorem graphAlpha_le_n (n : ℕ) : graphAlpha n ≤ n := by
  apply Finset.sup_le
  intro S h
  have sub := Finset.mem_powerset.mp (Finset.mem_filter.mp h).1
  have r : (vertices n).toFinset ⊆ Finset.range n := by
    intro a ha
    exact Finset.mem_range.mpr ((mem_vertices_iff n a).mp (List.mem_toFinset.mp ha)).1
  simpa using Finset.card_le_card (sub.trans r)

theorem graph_growth_after_2H_weak (n B H k : ℕ) (hn : 0<n) (hh : 2≤H) (hb : n≤2^B)
    (hd : (properOrders n).length+3*B+4 ≤ H) (hk : 2*H≤k) (gap : 2*k+2*H≤graphAlpha n) :
    coefficient n k < coefficient n (k+1) := by
  have kn : k≤n := by have := graphAlpha_le_n n; omega
  have cen := Nat.four_pow_lt_mul_centralBinom k (by omega)
  rw [Nat.centralBinom_eq_two_mul_choose] at cen
  have grow := (double_top_growth k H hk).trans (Nat.choose_le_choose k gap)
  let l := (properOrders n).length
  have fac : 2*k*(k+2)*(1+n.sqrt) ≤ 16*n^3 := by
    have le := Nat.mul_le_mul (Nat.mul_le_mul (Nat.mul_le_mul_left 2 kn) (show k+2 ≤ 3*n by omega))
      (show 1+n.sqrt ≤ 2*n by have := Nat.sqrt_le_self n; omega)
    exact le.trans (by ring_nf; omega)
  have scale : 2*k*(k+2)*(1+n.sqrt)*2^l ≤ 2^H := by
    calc
      _ ≤ (16*(2^B)^3)*2^l := Nat.mul_le_mul_right _ (fac.trans (Nat.mul_le_mul_left 16 (Nat.pow_le_pow_left hb 3)))
      _ = 2^(l+3*B+4) := by rw [←pow_mul,pow_add,pow_add]; ring_nf
      _ ≤ 2^H := Nat.pow_le_pow_right (by decide) hd
  apply graph_growth_mid n k hn
  have ca := Nat.mul_lt_mul_of_pos_right cen (show 0<2*(k+2)*((1+n.sqrt)*2^l) by positivity)
  have bound := Nat.mul_le_mul_right ((2*k).choose k) scale
  change (k+2)*(2*4^k)*((1+n.sqrt)*2^l) < _
  nlinarith only [ca,bound,grow]
theorem graph_growth_after_2H (n B H k : ℕ) (hn : 0<n) (hh : 50≤H) (hb : n≤2^B)
    (hd : (properOrders n).length+3*B+4 ≤ H) (hk : 2*H≤k) (gap : 2*k+2*H≤graphAlpha n) :
    coefficient n k < coefficient n (k+1) :=
  graph_growth_after_2H_weak n B H k hn (by omega) hb hd hk gap
end ZeroDivisors

namespace ZeroDivisors
open Finset
theorem literal_zero (n : ℕ) : coefficient n 0 = 1 := by
  rw [← graphCount_eq_coefficient]
  have h : graphSets n 0 (vertices n).toFinset = {∅} := by
    ext S
    simp [graphSets]; rintro rfl; simp
  simp [graphCount,h]

theorem literal_one_le (n : ℕ) : coefficient n 1 ≤ n := by
  rw [← graphCount_eq_coefficient]
  have h := Finset.card_le_card (Finset.filter_subset (fun S => ∀ a ∈ S, ∀ b ∈ S, a ≠ b → (a*b)%n ≠ 0)
    ((vertices n).toFinset.powersetCard 1))
  change (graphSets n 1 (vertices n).toFinset).card ≤ _
  apply h.trans
  rw [Finset.card_powersetCard,Nat.choose_one_right]
  have sub : (vertices n).toFinset ⊆ Finset.range n := by
    intro a ha; exact Finset.mem_range.mpr ((mem_vertices_iff n a).mp (List.mem_toFinset.mp ha)).1
  simpa using Finset.card_le_card sub

theorem graph_increasing_to_center (n B H k : ℕ) (hn : 0<n) (hh : 50≤H) (hb : n≤2^B)
    (hd : (properOrders n).length+3*B+4 ≤ H)
    (ha : 144*H^2 ≤ graphAlpha n) (hw : 24*n.sqrt ≤ graphAlpha n)
    (gap : 2*k+2*H≤graphAlpha n) : coefficient n k < coefficient n (k+1) := by
  have high : 50 ≤ graphAlpha n := by nlinarith [Nat.mul_le_mul_left H hh]
  cases k with
  | zero =>
    have a := alpha_choose_le n 1
    rw [graphCount_eq_coefficient,Nat.choose_one_right] at a
    change coefficient n 0 < coefficient n 1
    rw [literal_zero]; omega
  | succ k =>
    cases k with
    | zero =>
      have a := alpha_choose_le n 2
      rw [graphCount_eq_coefficient,Nat.choose_two_right] at a
      have r := Nat.lt_succ_sqrt n
      have sq : (n.sqrt+1)*(n.sqrt+1) ≤ graphAlpha n*(graphAlpha n-1)/2 := by
        have l : 2*(n.sqrt+1) ≤ graphAlpha n := by omega
        have rr : n.sqrt+1 ≤ graphAlpha n-1 := by omega
        have m := Nat.mul_le_mul l rr
        rw [Nat.mul_assoc] at m
        omega
      have one := literal_one_le n
      nlinarith
    | succ j =>
      by_cases sm : j+2 ≤ 2*H
      · exact graph_growth_through_2H n H j hn hh (by omega) ha hw sm
      · exact graph_growth_after_2H n B H _ hn hh hb hd (by omega) gap
end ZeroDivisors


