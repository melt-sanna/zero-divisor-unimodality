import HardTilt
import AutoResidual

namespace Rather.FiniteVerifier
open Finset ZeroDivisors

/-- At any degree with nonzero coefficient, a complementary pair contributes
either zero or the size of one of its classes. -/
def attainable (w : ℕ → ℕ) (n : ℕ) (K : Finset ℕ) (L : List ℕ) (k : ℕ) : Prop :=
  ∃ p : ℕ → ℕ, (∀ x,p x=0 ∨ ∃ s∈L,pairKey n s=x ∧ p x=blockSize w n s) ∧
    ∑ x∈K,p x=k

private theorem attainable_mono {w n K L M k} (sub : L⊆M) (h : attainable w n K L k) :
    attainable w n K M k := by
  obtain ⟨p,valid,sum⟩ := h
  refine ⟨p,fun x => (valid x).imp_right ?_,sum⟩
  rintro ⟨s,hs,r⟩; exact ⟨s,sub hs,r⟩

private theorem key_collision {n s t : ℕ} (hn : n≠0) (hs : s∣n) (ht : t∣n)
    (neq : s≠t) (eq : pairKey n s=pairKey n t) : s*t ∣ n := by
  have ds := Nat.div_div_self hs hn
  have dt := Nat.div_div_self ht hn
  have ps := Nat.mul_div_cancel' hs
  have pt := Nat.mul_div_cancel' ht
  unfold pairKey at eq
  rcases min_choice s (n/s) with a|a <;> rcases min_choice t (n/t) with b|b
  all_goals rw [a,b] at eq
  · contradiction
  · rw [eq,mul_comm,pt]
  · rw [←eq,ps]
  · rw [eq] at ds; omega

private theorem attainable_take {w n K s L k}
    (hn : n≠0) (nd : (s::L).Nodup) (valid : ∀ t∈s::L,t∣n)
    (key : pairKey n s∈K)
    (h : attainable w n K (L.filter (fun t => decide (¬s*t∣n))) k) :
    attainable w n K (s::L) (blockSize w n s+k) := by
  obtain ⟨p,allowed,total⟩ := h
  let a := pairKey n s
  have fresh : p a=0 := by
    rcases allowed a with h | ⟨t,ht,same,_⟩
    · exact h
    · have hit := List.mem_filter.mp ht
      have ne : s≠t := fun e => (List.nodup_cons.mp nd).1 (e ▸ hit.1)
      have edge := key_collision hn (valid s (by simp)) (valid t (by simp [hit.1])) ne same.symm
      simp [edge] at hit
  let q := fun x => if a=x then blockSize w n s + p x else p x
  refine ⟨q,?_,?_⟩
  · intro x
    by_cases e : a=x
    · subst x; exact Or.inr ⟨s,by simp,rfl,by simp [q,fresh]⟩
    · simp only [q,if_neg e]
      exact (allowed x).imp_right fun ⟨t,ht,r⟩ => ⟨t,by simp [(List.mem_filter.mp ht).1],r⟩
  · have eq (x : ℕ) : q x = (if a=x then blockSize w n s else 0)+p x := by
      by_cases e : a=x <;> simp [q,e]
    simp_rw [eq]; rw [Finset.sum_add_distrib,Finset.sum_ite_eq,if_pos key,total]

theorem attainable_of_weight (w : ℕ → ℕ) (n : ℕ) (K : Finset ℕ) (L : List ℕ) (k : ℕ)
    (hn : n≠0) (nd : L.Nodup) (valid : ∀ s∈L,s∣n) (keys : ∀ s∈L,pairKey n s∈K)
    (nonzero : weight (peeledTerms w n L) k ≠0) : attainable w n K L k := by
  cases hl : L with
  | nil =>
    have : k=0 := by by_contra! ne; simp [hl,peeledTerms,weight,Ne.symm ne] at nonzero
    subst k; exact ⟨fun _ => 0,by simp,by simp⟩
  | cons s rest =>
    subst L
    let F := rest.filter (fun t => decide (¬s*t∣n))
    let b := blockSize w n s
    have sub : F⊆rest := List.filter_sublist.subset
    have vr : ∀ t∈rest,t∣n := fun t ht => valid t (by simp [ht])
    have kr : ∀ t∈rest,pairKey n t∈K := fun t ht => keys t (by simp [ht])
    have ihR := attainable_of_weight w n K rest k hn (List.nodup_cons.mp nd).2 vr kr
    have ihF (j : ℕ) := attainable_of_weight w n K F j hn ((List.nodup_cons.mp nd).2.filter _)
      (fun t ht => vr t (sub ht)) (fun t ht => kr t (sub ht))
    have prepend {j : ℕ} (nz : weight (peeledTerms w n F) j ≠0) :
        attainable w n K (s::rest) (b+j) :=
      attainable_take hn nd valid (keys _ (by simp)) (ihF j nz)
    rw [peeledTerms.eq_2] at nonzero
    dsimp only at nonzero
    split at nonzero
    · rename_i h
      have same : F=rest := h.1
      have size : b=w s := if_neg h.2
      rw [←same,←size,weight_shift] at nonzero
      split at nonzero
      · rename_i fits
        have p := prepend (j:=k-b) (by simpa using nonzero)
        rwa [Nat.add_sub_of_le fits] at p
      · contradiction
    · by_cases r : weight (peeledTerms w n rest) k ≠0
      · exact attainable_mono (fun _ h => List.mem_cons_of_mem _ h) (ihR r)
      by_cases g : weight (peeledTerms w n F) k ≠0
      · exact attainable_mono (fun _ h => List.mem_cons_of_mem _ (sub h)) (ihF k g)
      have rr := not_ne_iff.mp r
      have gg := not_ne_iff.mp g
      simp only [weight_collect,weight_append,weight_shift,Nat.sub_zero,Nat.zero_le] at nonzero
      change _ + (if b≤k then _ * weight (peeledTerms w n F) (k-b) else 0) +
        (if 0≤k then _ * weight (peeledTerms w n F) k else 0) ≠ 0 at nonzero
      rw [rr,gg,mul_zero,ite_self,zero_add,add_zero] at nonzero
      split at nonzero
      · rename_i fits
        have p := prepend (j:=k-b) (right_ne_zero_of_mul nonzero)
        rwa [Nat.add_sub_of_le fits] at p
      · contradiction
termination_by L.length
decreasing_by all_goals subst_vars; all_goals simp_wf <;> exact List.length_filter_le _ _

end Rather.FiniteVerifier
namespace Rather.FiniteVerifier
open Finset ZeroDivisors

private theorem complement_order {n L w} (tab : OrderTableOK n L w) (hn : 0<n) {s : ℕ} (hs : s∈L) :
    n/s∈L := by
  obtain ⟨dvd,lo,hi⟩ := tab.valid s hs
  apply (tab.mem_iff _).mpr
  have pos : 1<n/s := by
    by_contra! bad
    have h := Nat.mul_le_mul_left s bad
    rw [Nat.mul_div_cancel' dvd,mul_one] at h
    omega
  simp [properOrders,Nat.div_lt_self hn lo,pos,Nat.div_dvd_of_dvd dvd]

theorem localCap_eq {n L w} (tab : OrderTableOK n L w) (hn : 0<n) (s : ℕ) (hs : s∈L) :
    keyCap w n L (pairKey n s) = max (blockSize w n s) (blockSize w n (n/s)) := by
  have hs' := (tab.valid s hs).1
  have dual : pairKey n (n/s)=pairKey n s := by simp [pairKey,Nat.div_div_self hs' hn.ne',min_comm]
  apply Nat.le_antisymm
  · apply Finset.sup_le
    intro t ht
    by_cases eq : pairKey n t=pairKey n s
    · rw [if_pos eq]
      have ht' := (tab.valid t (List.mem_toFinset.mp ht)).1
      have ds := Nat.div_div_self hs' hn.ne'
      have dt := Nat.div_div_self ht' hn.ne'
      have same : t=s ∨ t=n/s := by
        unfold pairKey at eq
        rcases min_choice s (n/s) with a|a <;> rcases min_choice t (n/t) with b|b
        all_goals rw [a,b] at eq
        · exact Or.inl eq
        · exact Or.inr (by rw [←eq,dt])
        · exact Or.inr eq
        · exact Or.inl (by rw [←eq] at ds; omega)
      rcases same with rfl | rfl
      · exact le_max_left ..
      · exact le_max_right ..
    · simp [eq]
  · apply max_le
    · simpa [keyCap] using Finset.le_sup
        (f:=fun t => if pairKey n t=pairKey n s then blockSize w n t else 0)
        (List.mem_toFinset.mpr hs)
    · simpa [dual,keyCap] using Finset.le_sup
        (f:=fun t => if pairKey n t=pairKey n s then blockSize w n t else 0)
        (List.mem_toFinset.mpr (complement_order tab hn hs))

/-- At one pair, choosing less than the maximum loses at least g. -/
def pairGapTest (w : ℕ → ℕ) (n : ℕ) (L : List ℕ) (g : ℕ) : Bool :=
  L.all fun s =>
    let b := blockSize w n s
    let m := max b (blockSize w n (n/s))
    decide (g≤m ∧ (b=m ∨ b+g≤m))

theorem weight_gap {n L w} (tab : OrderTableOK n L w) (hn : 0<n) {g k : ℕ}
    (test : pairGapTest w n L g=true) (nz : weight (peeledTerms w n L) k≠0) :
    k=pairUpper w n L ∨ k+g≤pairUpper w n L := by
  let K := pairClasses n L
  let m := keyCap w n L
  have cert := attainable_of_weight w n K L k hn.ne' tab.nodup
    (fun s hs => (tab.valid s hs).1) (fun s hs => Finset.mem_image.mpr ⟨s,List.mem_toFinset.mpr hs,rfl⟩) nz
  obtain ⟨p,allowed,sum⟩ := cert
  simp only [pairGapTest,List.all_eq_true,decide_eq_true_eq] at test
  have fits (x : ℕ) (hx : x∈K) : p x=m x ∨ p x+g≤m x := by
    rcases allowed x with zero | ⟨s,hs,key,chosen⟩
    · obtain ⟨s,hs,rfl⟩ := Finset.mem_image.mp hx
      have small := (test s (List.mem_toFinset.mp hs)).1
      right; rw [zero,zero_add]
      change g ≤ keyCap w n L (pairKey n s)
      rw [localCap_eq tab hn s (List.mem_toFinset.mp hs)]
      exact small
    · subst x
      rw [chosen,show m (pairKey n s)=_ from localCap_eq tab hn s hs]
      exact (test s hs).2
  by_cases eq : ∀ x∈K,p x=m x
  · left
    rw [←sum]; exact Finset.sum_congr rfl eq
  · push Not at eq
    obtain ⟨x,hx,ne⟩ := eq
    have atX := (fits x hx).resolve_left ne
    have elsewhere : ∑ y∈K.erase x,p y ≤ ∑ y∈K.erase x,m y := Finset.sum_le_sum
      (fun y hy => by rcases fits y (Finset.mem_of_mem_erase hy) with h|h <;> omega)
    right
    change k+g ≤ ∑ y∈K,m y
    rw [←sum,←Finset.add_sum_erase _ _ hx,←Finset.add_sum_erase K m hx]
    omega
end Rather.FiniteVerifier
namespace Rather.FiniteVerifier
open Finset ZeroDivisors

private theorem ratioBox_top (A k : ℕ) (hk : k≤A) : ratioBox A A k=(1,1) := by
  simp [ratioBox,coarseRatioBox,hk,ratioFast,Nat.not_lt_of_ge hk]

private theorem budget_single {A cut start : ℕ} {c : ℤ} {e : ℚ}
    (hc : cut<A) (hs : start≤A/2) (pos : 1≤c) (small : e≤1) :
    budgetTailAccept A cut start [(A,c)] e
      ⟨A/2,if start<A/2 then [A/2] else [],if A/2+1<A then [A] else []⟩ = true := by
  have hi : (degrees [(A,c)]).filter (fun l => cut<l) = {A} := by simp [degrees,hc]
  have endpoints (a b : ℕ) (ha : a≤A) (hb : b≤A) (hab : a≤b) :
      bounds A {A} (weight [(A,c)]) a b =
        ((c:ℚ)*slope A b,(c:ℚ)*slope A a) := by
    have ord : slope A b ≤ slope A a := by dsimp [slope]; exact_mod_cast (show (A:ℤ)-2*b-1≤(A:ℤ)-2*a-1 by omega)
    have q : (0:ℚ)≤c := by exact_mod_cast (show (0:ℤ)≤c by omega)
    have scaled := mul_le_mul_of_nonneg_left ord q
    simp [bounds,termBox,ratioBox_top A a ha,ratioBox_top A b hb,weight,lower,upper,min_eq_left scaled,max_eq_right scaled]
  have qpos : (1:ℚ)≤c := by exact_mod_cast pos
  simp only [budgetTailAccept,hi,Bool.and_eq_true,decide_eq_true_eq,Finset.mem_singleton]
  refine ⟨⟨⟨hc.le,hs,by omega,by simp⟩,?_⟩,?_⟩
  · split
    · rename_i h
      simp only [testRuns,Bool.and_eq_true,decide_eq_true_eq,if_true]
      have m := endpoints start (A/2-1) (by omega) (by omega) (by omega)
      have up : 1≤slope A (A/2-1) := by dsimp [slope]; exact_mod_cast (show (1:ℤ)≤(A:ℤ)-2*((A/2-1:ℕ):ℤ)-1 by omega)
      dsimp [budgetBounds]; rw [m]; dsimp
      exact ⟨⟨⟨h,le_rfl⟩,by nlinarith [mul_nonneg (sub_nonneg.mpr qpos) (sub_nonneg.mpr up)]⟩,trivial⟩
    · simp only [testRuns,decide_eq_true_eq]; omega
  · split
    · rename_i h
      have ms : min (A/2+1) A=A/2+1 := min_eq_left h.le
      simp only [testRuns,Bool.and_eq_true,decide_eq_true_eq,Bool.false_eq_true,if_false,ms]
      have m := endpoints (A/2+1) (A-1) (by omega) (by omega) (by omega)
      have down : slope A (A/2+1) ≤ -1 := by dsimp [slope]; exact_mod_cast (show (A:ℤ)-2*((A/2+1:ℕ):ℤ)-1≤ -1 by omega)
      dsimp [budgetBounds]; rw [m]; dsimp
      exact ⟨⟨⟨h,le_rfl⟩,by nlinarith [mul_nonneg (sub_nonneg.mpr qpos) (sub_nonneg.mpr down)]⟩,trivial⟩
    · simp only [testRuns,decide_eq_true_eq]; omega

end Rather.FiniteVerifier
namespace Rather.FiniteVerifier
open Finset ZeroDivisors

private theorem zero_weight {t : Terms} {l : ℕ} (h : l ∉ degrees t) : weight t l = 0 := by
  induction t with
  | nil => rfl
  | cons p t ih =>
    obtain ⟨a,c⟩ := p
    simp [degrees] at h
    simp [weight,Ne.symm h.1,ih (by simpa [degrees] using h.2)]

/-- The maximum degree is guaranteed to occur in the original graph by an
independent set realizing the oriented class bound. Thus its leading signed
coefficient is positive, without evaluating the recurrence. -/
theorem separated_table (n : ℕ) (hn : 0<n) (L : List ℕ) (w : ℕ → ℕ) (tab : OrderTableOK n L w)
    (A gap start : ℕ) (positive : 0<gap) (fits : gap≤A) (startBound : start≤A/2)
    (cap : pairUpper w n L=A) (occupied : A≤FiniteSieve.orientedWeight n L w)
    (center : 7*A≤16*start) (test : pairGapTest w n L gap=true)
    (small : directError w n L A (A-gap)≤1)
    (early : ∀ k<start, coefficient n k≤coefficient n (k+1)) :
    Unimodal (coefficients n) := by
  let t := peeledTerms w n L
  let cut := A-gap
  have hit : A≤graphAlpha n := occupied.trans
    (FiniteSieve.orientedWeight_le n hn L tab.nodup tab.valid w tab.weights)
  have bridge (k : ℕ) : (coefficient n k:ℤ)=(poly t).coeff k := by
    rw [← literal_coeff n k,full_on_orders n hn L tab.nodup tab.mem_iff,
      ← peeledTerms_sound w n L (fun s hs => (tab.weights s hs).1)]
  have outside (k : ℕ) (h : cut<k) (ne : k≠A) : weight t k=0 := by
    by_contra nz
    have separated := weight_gap tab hn test nz
    rw [cap] at separated
    dsimp [cut] at h; omega
  have top : (poly t).coeff A=weight t A := by
    rw [poly_coeff]; unfold Rather.coeff
    calc
      _ = weight t A * (A.choose A:ℤ) := by
        apply Finset.sum_eq_single A
        · intro b hb ne
          by_cases lt : b<A
          · simp [Nat.choose_eq_zero_of_lt lt]
          · simp [outside b (by dsimp [cut]; omega) ne]
        · intro no; simp [zero_weight no]
      _ = _ := by simp
  have plus : 1≤weight t A := by
    have low := alpha_choose_le n A
    rw [graphCount_eq_coefficient] at low
    have pos := lt_of_lt_of_le (Nat.choose_pos hit) low
    have eq := (bridge A).trans top
    rw [←eq]; exact_mod_cast pos
  let T : TailProvider w n L := {
    terms := fun h => if h=cut+1 then [(A,weight t A)] else t
    exactAbove := by
      intro c k ck
      split
      · rename_i eq; dsimp [weight]
        by_cases same : A=k
        · simp [same,t]
        · have z := outside k (by omega) (Ne.symm same)
          simpa [same,t] using z.symm
      · rfl }
  let error := directError w n L A cut
  let r := RunCertificate.mk (A/2) (if start<A/2 then [A/2] else [])
    (if A/2+1<A then [A] else [])
  have cert : budgetTailAccept A cut start (T.terms (cut+1)) error r=true := by
    change budgetTailAccept A cut start (if cut+1=cut+1 then [(A,weight t A)] else t) error r=true
    rw [if_pos rfl]
    exact budget_single (by dsimp [cut]; omega) startBound plus small
  apply unimodal_of_steps
  apply budgetTail_steps T A cut start error r cert _ _ bridge early
  intro k lower upper
  dsimp only [error]
  rw [directError_eq tab hn A cut]
  exact weightedError_sound w n L hn.ne' tab.nodup (fun s hs => (tab.valid s hs).1) cap
    (by omega) (Nat.sub_le ..) upper (by omega)
end Rather.FiniteVerifier
namespace Rather.FiniteVerifier
open ZeroDivisors

def structuralGap (w : ℕ → ℕ) (n : ℕ) (L : List ℕ) (A : ℕ) : ℕ :=
  L.foldl (fun gap s =>
    let b := blockSize w n s
    let m := max b (blockSize w n (n/s))
    min gap (if b=m then m else m-b)) A

def separatedCheck (F : List FastOrders.Factor) (n : ℕ) : Bool :=
  let L := FastOrders.orderList n F
  withWeights F fun w =>
  let A := FiniteSieve.orientedWeight n L w
  let H := L.length+3*FiniteCover.ceilBits n+4
  let g := proposeGrowth n L w A H
  let start := min (A/2) (max (g.first+1) (A/2-H+1))
  let gap := structuralGap w n L A
  decide (0<gap ∧ gap≤A ∧ start≤A/2 ∧ 7*A≤16*start ∧ pairUpper w n L=A) &&
  pairGapTest w n L gap && growthTest n L w start g &&
  decide (directError w n L A (A-gap)≤1)
theorem separatedCheck_sound (F : List FastOrders.Factor) (n : ℕ) (hn : 0<n)
    (eq : FastOrders.value F=n) (pr : ∀ t∈F,t.1.Prime) (sort : (F.map Prod.fst).Pairwise (· < ·))
    (pass : separatedCheck F n=true) : Unimodal (coefficients n) := by
  simp only [separatedCheck,withWeights,Bool.and_eq_true,decide_eq_true_eq] at pass
  obtain ⟨⟨⟨⟨pos,fits,st,ctr,cap⟩,gap⟩,early⟩,err⟩ := pass
  have tab := factoredTable F eq pr sort
  exact separated_table n hn _ _ tab _ _ _ pos fits st cap le_rfl ctr gap err (growthTest_sound tab hn _ early)
end Rather.FiniteVerifier
