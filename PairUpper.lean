import FiniteVerifier
import Mathlib.Tactic

namespace Rather.FiniteVerifier
open Finset

def pairKey (n s : ℕ) := min s (n/s)
def blockSize (φ : ℕ → ℕ) (n s : ℕ) := if s*s ∣ n then 1 else φ s
def pairClasses (n : ℕ) (L : List ℕ) := L.toFinset.image (pairKey n)
def keyCap (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) (x : ℕ) :=
  L.toFinset.sup (fun s => if pairKey n s=x then blockSize φ n s else 0)
def pairUpper (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) :=
  (pairClasses n L).sum (keyCap φ n L)

private theorem key_dvd (n s t : ℕ) (hn : n≠0) (hs : s∣n) (ht : t∣n)
    (neq : s≠t) (eq : pairKey n s=pairKey n t) : s*t ∣ n := by
  have ds := Nat.div_div_self hs hn
  have dt := Nat.div_div_self ht hn
  have ps := Nat.mul_div_cancel' hs
  have pt := Nat.mul_div_cancel' ht
  unfold pairKey at eq
  rcases min_choice s (n/s) with h|h <;> rcases min_choice t (n/t) with j|j
  all_goals rw [h,j] at eq
  · contradiction
  · rw [eq,mul_comm,pt]
  · rw [←eq,ps]
  · rw [eq] at ds; omega

private theorem cap_mono (φ : ℕ → ℕ) (n : ℕ) (L M : List ℕ) (h : L ⊆ M) (x : ℕ) :
    keyCap φ n L x ≤ keyCap φ n M x := by
  apply Finset.sup_mono
  exact fun t ht => List.mem_toFinset.mpr (h (List.mem_toFinset.mp ht))

theorem pairUpper_mono (φ : ℕ → ℕ) (n : ℕ) (L M : List ℕ) (h : L ⊆ M) :
    pairUpper φ n L ≤ pairUpper φ n M := by
  apply (Finset.sum_le_sum (fun x _ => cap_mono φ n L M h x)).trans
  apply Finset.sum_le_sum_of_subset_of_nonneg
  · apply Finset.image_subset_image; exact fun t ht => List.mem_toFinset.mpr (h (List.mem_toFinset.mp ht))
  · intros; omega

theorem pairUpper_take (φ : ℕ → ℕ) (n s : ℕ) (L : List ℕ) (hn : n≠0)
    (nd : (s::L).Nodup) (valid : ∀ t∈s::L, t∣n) :
    blockSize φ n s + pairUpper φ n (L.filter (fun t => decide (¬s*t∣n))) ≤ pairUpper φ n (s::L) := by
  let F := L.filter (fun t => decide (¬s*t∣n))
  let x := pairKey n s
  let M := s::L
  have subset : F ⊆ M := fun t ht => List.mem_cons_of_mem _ (List.mem_filter.mp ht).1
  have fresh : x ∉ pairClasses n F := by
    intro bad
    obtain ⟨t,ht,eq⟩ := Finset.mem_image.mp bad
    have hit := List.mem_filter.mp (List.mem_toFinset.mp ht)
    have ne : s≠t := by intro e; exact (List.nodup_cons.mp nd).1 (e ▸ hit.1)
    have dvd := key_dvd n s t hn (valid s (by simp)) (valid t (by simp [hit.1])) ne eq.symm
    simpa [dvd] using hit.2
  have inc : insert x (pairClasses n F) ⊆ pairClasses n M := by
    apply Finset.insert_subset
    · exact Finset.mem_image.mpr ⟨s,by simp [M],rfl⟩
    · apply Finset.image_subset_image; exact fun t ht => List.mem_toFinset.mpr (subset (List.mem_toFinset.mp ht))
  have one : blockSize φ n s ≤ keyCap φ n M x := by
    have h := Finset.le_sup (f:=fun t => if pairKey n t=x then blockSize φ n t else 0)
      (show s ∈ M.toFinset by simp [M])
    simpa [x,keyCap] using h
  have rest := Finset.sum_le_sum (s:=pairClasses n F) (fun t _ => cap_mono φ n F M subset t)
  have total := Finset.sum_le_sum_of_subset_of_nonneg (f:=keyCap φ n M) inc (by intros; omega)
  rw [Finset.sum_insert fresh] at total
  exact (Nat.add_le_add one rest).trans total



theorem peeledTerms_zero_above_pairs (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) (k : ℕ)
    (hn : n≠0) (nd : L.Nodup) (valid : ∀ s∈L,s∣n) (above : pairUpper φ n L < k) :
    weight (peeledTerms φ n L) k = 0 := by
  cases hl : L with
  | nil => subst L; simp [pairUpper,pairClasses] at above; simp [peeledTerms,weight,show 0≠k by omega]
  | cons s rest =>
    subst L
    let F := rest.filter (fun t => decide (¬s*t∣n))
    let w := blockSize φ n s
    have vr : ∀ t∈rest,t∣n := fun t ht => valid t (by simp [ht])
    have vf : ∀ t∈F,t∣n := fun t ht => vr t (List.mem_filter.mp ht).1
    have nd' := (List.nodup_cons.mp nd).2
    have cf : w + pairUpper φ n F ≤ pairUpper φ n (s::rest) := pairUpper_take φ n s rest hn nd valid
    have cr := pairUpper_mono φ n rest (s::rest) (fun t ht => List.mem_cons_of_mem _ ht)
    have r := peeledTerms_zero_above_pairs φ n rest k hn nd' vr (by omega)
    have f := peeledTerms_zero_above_pairs φ n F (k-w) hn (nd'.filter _) vf (by omega)
    have g := peeledTerms_zero_above_pairs φ n F k hn (nd'.filter _) vf (by omega)
    rw [peeledTerms.eq_2]
    dsimp only
    split
    · rename_i h
      have hw : w = φ s := if_neg h.2
      have he : F=rest := h.1
      rw [he] at f
      rw [←hw,weight_shift,if_pos (by omega),f,mul_zero]
    · simp only [weight_collect,weight_append,weight_shift]
      change weight (peeledTerms φ n rest) k + (if w≤k then _ * weight (peeledTerms φ n F) (k-w) else 0) +
        (if 0≤k then _ * weight (peeledTerms φ n F) (k-0) else 0) = 0
      simp only [f,g,r,Nat.sub_zero,Nat.zero_le,if_true,mul_zero,ite_self,add_zero]
termination_by L.length
decreasing_by all_goals subst_vars; all_goals simp_wf <;> exact List.length_filter_le _ _


private abbrev Caps := Std.HashMap ℕ ℕ
private def capAt (m : Caps) (x : ℕ) := (m[x]?).getD 0

private def capScan (φ : ℕ → ℕ) (n : ℕ) : List ℕ → Caps → ℕ
  | [], _ => 0
  | s::L, m =>
    let x := pairKey n s
    let a := capAt m x
    let b := max a (blockSize φ n s)
    b-a + capScan φ n L (m.insert x b)

private theorem capScan_correct (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) (U : Finset ℕ)
    (cover : ∀ s∈L, pairKey n s ∈ U) (m : Caps) :
    capScan φ n L m = ∑ x∈U, (keyCap φ n L x - capAt m x) := by
  induction L generalizing m with
  | nil => simp [capScan,keyCap]
  | cons s L ih =>
    let z := pairKey n s
    let w := blockSize φ n s
    let b := max (capAt m z) w
    have hz : z∈U := cover s (by simp)
    have pt (x : ℕ) :
        keyCap φ n (s::L) x - capAt m x =
        (if z=x then b-capAt m z else 0) + (keyCap φ n L x-capAt (m.insert z b) x) := by
      have eq : keyCap φ n (s::L) x = max (if z=x then w else 0) (keyCap φ n L x) := by
        simp [keyCap,List.toFinset_cons,Finset.sup_insert,z,w]
      rw [eq]
      by_cases h : z=x
      · subst x
        simp only [if_true,capAt,Std.HashMap.getElem?_insert_self,Option.getD_some]
        dsimp [b,capAt]
        omega
      · have ne : (z==x)=false := beq_eq_false_iff_ne.mpr h
        simp [h,capAt,Std.HashMap.getElem?_insert,ne]
    simp_rw [pt]
    rw [sum_add_distrib]
    simp only [Finset.sum_ite_eq,hz,if_true]
    exact congrArg _ (ih (fun t ht => cover t (by simp [ht])) (m.insert z b))

def linearPairUpper (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) := capScan φ n L ∅

@[csimp] theorem pairUpper_eq_linear : @pairUpper = @linearPairUpper := by
  funext φ n L
  unfold pairUpper linearPairUpper
  rw [capScan_correct φ n L (pairClasses n L) (fun s hs =>
    Finset.mem_image.mpr ⟨s,List.mem_toFinset.mpr hs,rfl⟩)]
  simp [capAt]

/-- Kernel-reducible variant; native code uses the proved equivalent hash scan. -/
private def assocScan (φ : ℕ → ℕ) (n : ℕ) : List ℕ → List (ℕ × ℕ) → ℕ
  | [], _ => 0
  | s::L, m =>
    let x := pairKey n s
    let a := (m.lookup x).getD 0
    let b := max a (blockSize φ n s)
    b-a + assocScan φ n L ((x,b)::m)

private theorem assocScan_eq (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ)
    (m : List (ℕ × ℕ)) (M : Caps) (eq : ∀ k, m.lookup k = M[k]?) :
    assocScan φ n L m = capScan φ n L M := by
  induction L generalizing m M with
  | nil => rfl
  | cons s L ih =>
    simp only [assocScan,capScan,capAt,eq]
    congr 1
    apply ih
    intro k
    by_cases h : k=pairKey n s
    · subst k; simp [List.lookup]
    · simp [List.lookup,Std.HashMap.getElem?_insert,Ne.symm h,beq_eq_false_iff_ne.mpr h,eq]

def structuralPairUpper (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) := assocScan φ n L []

@[csimp] theorem structuralPairUpper_eq : @structuralPairUpper = @linearPairUpper := by
  funext φ n L
  exact assocScan_eq φ n L [] ∅ (by simp)

def pairTailTerms (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) (cut : ℕ) : Terms :=
  if structuralPairUpper φ n L < cut then []
  else match L with
  | [] => [(0,1)]
  | s::rest =>
    let F := rest.filter (fun t => decide (¬s*t ∣ n))
    let w := if s*s ∣ n then 1 else φ s
    let q : ℤ := if s*s ∣ n then φ s else 1
    let taken := pairTailTerms φ n F (cut-w)
    if F=rest ∧ ¬s*s ∣ n then shift taken w 1
    else
      collect (pairTailTerms φ n rest cut ++ shift taken w q ++
        shift (taken.filter (fun p => decide (cut ≤ p.1))) 0 (-q))
termination_by L.length
decreasing_by all_goals simp_wf; all_goals first | omega | simpa using List.length_filter_le (fun t => !decide (s*t.val ∣ n)) rest.attach

private theorem pair_weight_filter_cut (t : Terms) (k cut : ℕ) (h : cut≤k) :
    weight (t.filter (fun p => decide (cut≤p.1))) k = weight t k := by
  induction t with
  | nil => rfl
  | cons p t ih =>
    obtain ⟨a,c⟩ := p
    by_cases ha : cut≤a
    · simp [ha,weight,ih]
    · simp [ha,weight,ih,show a≠k from by omega]
theorem pairTailTerms_exact (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) (cut k : ℕ) (keep : cut≤k)
    (hn : n≠0) (nd : L.Nodup) (valid : ∀ t∈L,t∣n) :
    weight (pairTailTerms φ n L cut) k = weight (peeledTerms φ n L) k := by
  rw [pairTailTerms.eq_def]
  dsimp only
  split
  · rename_i h
    rw [structuralPairUpper_eq,← pairUpper_eq_linear] at h
    simp [weight,peeledTerms_zero_above_pairs φ n L k hn nd valid (by omega)]
  · cases hl : L with
    | nil => simp [peeledTerms]
    | cons s rest =>
      let F := rest.filter (fun t => decide (¬s*t ∣ n))
      let w := if s*s ∣ n then 1 else φ s
      subst L
      have hr := (List.nodup_cons.mp nd).2
      have vr : ∀ t∈rest,t∣n := fun t ht => valid t (by simp [ht])
      have vf : ∀ t∈F,t∣n := fun t ht => vr t (List.mem_filter.mp ht).1
      have r := pairTailTerms_exact φ n rest cut k keep hn hr vr
      have f := pairTailTerms_exact φ n F (cut-w) (k-w) (by omega) hn (hr.filter _) vf
      have g := pairTailTerms_exact φ n F (cut-w) k (by omega) hn (hr.filter _) vf
      rw [peeledTerms.eq_2]
      dsimp only
      split
      · rename_i h
        have he : F=rest := h.1
        have hw : w = φ s := if_neg h.2
        rw [weight_shift,weight_shift]
        change (if w≤k then 1 * weight (pairTailTerms φ n F (cut-w)) (k-w) else 0) = _
        rw [f,he,hw]
      · rename_i h
        simp only [weight_collect,weight_append,weight_shift,Nat.sub_zero,pair_weight_filter_cut _ _ _ keep]
        dsimp [F,w] at f g
        rw [r,f,g]
termination_by L.length
decreasing_by all_goals subst_vars; all_goals simp_wf <;> exact List.length_filter_le _ _

def complementaryTail (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) (hn : n≠0) (nd : L.Nodup)
    (valid : ∀ t∈L, t∣n) : TailProvider φ n L :=
  ⟨pairTailTerms φ n L,fun c k h => pairTailTerms_exact φ n L c k h hn nd valid⟩

end Rather.FiniteVerifier

