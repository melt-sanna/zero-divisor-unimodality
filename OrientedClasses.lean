import RatherCutoff

namespace ZeroDivisors
open Finset

/-- Select the larger class in each complementary pair of distinct orders.
Break equal weights in favor of the larger order. -/
def chooseOrder (n s : ℕ) : Bool :=
  decide ((n/s).totient < s.totient ∨ ((n/s).totient = s.totient ∧ n/s < s))

theorem oriented_nonedge (n s t : ℕ) (hn : 0<n) (hs : validOrder n s) (ht : validOrder n t)
    (selS : chooseOrder n s) (selT : chooseOrder n t) : ¬s*t ∣ n := by
  intro edge
  have dv₁ : s ∣ n/t := (Nat.dvd_div_iff_mul_dvd ht.1).mpr (by simpa [Nat.mul_comm] using edge)
  have dv₂ : t ∣ n/s := (Nat.dvd_div_iff_mul_dvd hs.1).mpr edge
  have ps : 0<n/s := Nat.div_pos (Nat.le_of_dvd hn hs.1) (by have := hs.2.1; omega)
  have pt : 0<n/t := Nat.div_pos (Nat.le_of_dvd hn ht.1) (by have := ht.2.1; omega)
  have comp₁ := Nat.le_of_dvd (Nat.totient_pos.mpr pt) (Nat.totient_dvd_of_dvd dv₁)
  have comp₂ := Nat.le_of_dvd (Nat.totient_pos.mpr ps) (Nat.totient_dvd_of_dvd dv₂)
  have le₁ := Nat.le_of_dvd pt dv₁
  have le₂ := Nat.le_of_dvd ps dv₂
  simp only [chooseOrder,decide_eq_true_eq] at selS selT
  omega

theorem classUnion_card (n : ℕ) (hn : 0<n) (L : List ℕ) (nd : L.Nodup)
    (valid : ∀ s∈L, validOrder n s) :
    (classUnion n L).card = (L.map Nat.totient).sum := by
  induction L with
  | nil => simp [classUnion]
  | cons s L ih =>
    have u : classUnion n (s::L) = classUnion n [s] ∪ classUnion n L := by
      ext a; simp [classUnion,and_or_left]
    have dis : Disjoint (classUnion n [s]) (classUnion n L) := by
      rw [Finset.disjoint_left]; intro a h₁ h₂
      simp [classUnion] at h₁ h₂
      exact (List.nodup_cons.mp nd).1 (h₁.2 ▸ h₂.2)
    rw [u,Finset.card_union_of_disjoint dis,order_size n s hn (valid s (by simp)),
      ih (List.nodup_cons.mp nd).2 (fun t h => valid t (by simp [h]))]
    simp

theorem classUnion_in_all (n : ℕ) (hn : 0<n) (L : List ℕ)
    (compatible : ∀ s ∈ L, ∀ t ∈ L, ¬s*t ∣ n) :
    classUnion n L ∈ allGraphSets n (vertices n).toFinset := by
  apply Finset.mem_filter.mpr
  refine ⟨Finset.mem_powerset.mpr (Finset.filter_subset _ _),?_⟩
  intro a ha b hb _ modzero
  have prod := (product_dvd_iff_class_product n a b hn).mp (Nat.dvd_of_mod_eq_zero modzero)
  exact compatible _ (Finset.mem_filter.mp ha).2 _ (Finset.mem_filter.mp hb).2 prod

theorem oriented_independent (n : ℕ) (hn : 0<n) (L : List ℕ)
    (valid : ∀ s∈L, validOrder n s) :
    classUnion n (L.filter (chooseOrder n)) ∈ allGraphSets n (vertices n).toFinset := by
  apply classUnion_in_all n hn
  intro s hs t ht
  have h := List.mem_filter.mp hs
  have u := List.mem_filter.mp ht
  exact oriented_nonedge n s t hn (valid _ h.1) (valid _ u.1) h.2 u.2

theorem root_incompatible_with_selected (n s t : ℕ) (hn : 0<n) (hs : validOrder n s)
    (ht : validOrder n t) (self : n/s=s) (choice : chooseOrder n t) : ¬s*t ∣ n := by
  intro edge
  have d₁ : s ∣ n/t := (Nat.dvd_div_iff_mul_dvd ht.1).mpr (by simpa [Nat.mul_comm] using edge)
  have d₂ : t ∣ n/s := (Nat.dvd_div_iff_mul_dvd hs.1).mpr edge
  rw [self] at d₂
  have ps : 0<s := by have := hs.2.1; omega
  have pt : 0<n/t := Nat.div_pos (Nat.le_of_dvd hn ht.1) (by have := ht.2.1; omega)
  have comp₁ := Nat.le_of_dvd (Nat.totient_pos.mpr pt) (Nat.totient_dvd_of_dvd d₁)
  have comp₂ := Nat.le_of_dvd (Nat.totient_pos.mpr ps) (Nat.totient_dvd_of_dvd d₂)
  have le₁ := Nat.le_of_dvd pt d₁
  have le₂ := Nat.le_of_dvd ps d₂
  simp only [chooseOrder,decide_eq_true_eq] at choice
  omega

theorem oriented_size_le (n : ℕ) (hn : 0<n) (L : List ℕ) (nd : L.Nodup)
    (valid : ∀ s∈L, validOrder n s) :
    (((L.filter (chooseOrder n)).map Nat.totient).sum +
      (if ∃ s ∈ L, n/s=s then 1 else 0)) ≤ graphAlpha n := by
  let J := L.filter (chooseOrder n)
  let U := classUnion n J
  have hU : U ∈ allGraphSets n (vertices n).toFinset := oriented_independent n hn L valid
  have weight : U.card = (J.map Nat.totient).sum := classUnion_card n hn J (nd.filter _)
    (fun s hs => valid s (List.mem_filter.mp hs).1)
  change (J.map Nat.totient).sum+_ ≤ _
  rw [← weight]
  split
  · rename_i has
    obtain ⟨s,hs,self⟩ := has
    have good := valid s hs
    have pos := Nat.totient_pos.mpr (show 0<s from lt_trans Nat.zero_lt_one good.2.1)
    have alive : (classUnion n [s]).Nonempty := by
      apply Finset.card_pos.mp; rw [order_size n s hn good]; exact pos
    obtain ⟨a,ha⟩ := alive
    have order : orderClass n a = s := by simpa [classUnion] using (Finset.mem_filter.mp ha).2
    have fresh : a ∉ U := by
      intro h
      have sel := (List.mem_filter.mp (Finset.mem_filter.mp h).2).2
      simp [order,chooseOrder,self] at sel
    have enlarged : insert a U ∈ allGraphSets n (vertices n).toFinset := by
      have old := Finset.mem_filter.mp hU
      apply Finset.mem_filter.mpr
      refine ⟨Finset.mem_powerset.mpr (Finset.insert_subset (Finset.mem_filter.mp ha).1
        (Finset.mem_powerset.mp old.1)),?_⟩
      have sep (b : ℕ) (hb : b∈U) : (a*b)%n ≠ 0 := by
        obtain ⟨hbL,sel⟩ := List.mem_filter.mp (Finset.mem_filter.mp hb).2
        intro h
        have bad := (product_dvd_iff_class_product n a b hn).mp (Nat.dvd_of_mod_eq_zero h)
        rw [order] at bad
        exact root_incompatible_with_selected n s _ hn good (valid _ hbL) self sel bad
      intro x hx y hy diff
      rcases Finset.mem_insert.mp hx with ex|hxU
      · subst x
        rcases Finset.mem_insert.mp hy with eq|hyU
        · exact (diff eq.symm).elim
        · exact sep y hyU
      · rcases Finset.mem_insert.mp hy with eq|hyU
        · subst y; simpa [Nat.mul_comm] using sep x hxU
        · exact old.2 x hxU y hyU diff
    have h := Finset.le_sup (f:=Finset.card) enlarged
    simpa [graphAlpha,Finset.card_insert_of_notMem fresh] using h
  · simpa [graphAlpha] using Finset.le_sup (f:=Finset.card) hU

def highOmega (n s : ℕ) := decide (n.primeFactorsList.length < 2*s.primeFactorsList.length)

theorem highOmega_independent (n : ℕ) (hn : 0<n) (L : List ℕ)
    (valid : ∀ s∈L, validOrder n s) :
    classUnion n (L.filter (highOmega n)) ∈ allGraphSets n (vertices n).toFinset := by
  apply classUnion_in_all n hn
  intro s hs t ht edge
  have h := List.mem_filter.mp hs
  have u := List.mem_filter.mp ht
  have ps := (valid s h.1).2.1
  have pt := (valid t u.1).2.1
  obtain ⟨v,ev⟩ := edge
  have w : v≠0 := by rintro rfl; simp at ev; omega
  have two := (Nat.perm_primeFactorsList_mul (by omega : s≠0) (by omega : t≠0)).length_eq
  have three := (Nat.perm_primeFactorsList_mul (by positivity : s*t≠0) w).length_eq
  simp only [List.length_append] at two three
  have h₁ : n.primeFactorsList.length < 2*s.primeFactorsList.length := of_decide_eq_true h.2
  have h₂ : n.primeFactorsList.length < 2*t.primeFactorsList.length := of_decide_eq_true u.2
  rw [← ev] at three
  omega

end ZeroDivisors
