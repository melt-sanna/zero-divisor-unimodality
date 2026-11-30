import GraphCount
import Mathlib.Data.Nat.Choose.Vandermonde
import Mathlib.Tactic

namespace Smoothing

/-- A Pascal row on integer ranks, extended by zero on both sides. -/
def row (n : ℕ) (k : ℤ) : ℤ := if 0 ≤ k then n.choose k.toNat else 0
def diff (n : ℕ) (k : ℤ) : ℤ := row n k - row n (k-1)

theorem convolution (d r k N : ℕ) (hN : k ≤ N) :
    row (d+r) k = ∑ i ∈ Finset.range (N+1), (d.choose i : ℤ) * row r ((k:ℤ)-i) := by
  have v := Nat.add_choose_eq d r k
  rw [Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk] at v
  have v' : row (d+r) k = ∑ i ∈ Finset.range (k+1), (d.choose i : ℤ)*row r ((k:ℤ)-i) := by
    simp only [row, Int.natCast_nonneg, ↓reduceIte, Int.toNat_natCast]
    rw [v, Nat.cast_sum]
    apply Finset.sum_congr rfl
    intro i hi
    have ik : i ≤ k := by simpa using hi
    simp [ik]
  rw [v']
  apply Finset.sum_subset (Finset.range_mono (by omega))
  intro i _ hi
  have neg : (k:ℤ)-i < 0 := by simp at hi; omega
  have hnot : ¬i ≤ k := by omega
  simp [row,hnot]

theorem diff_convolution (d r k N : ℕ) (hk : 0 < k) (hN : k ≤ N) :
    diff (d+r) k = ∑ i ∈ Finset.range (N+1), (d.choose i : ℤ)*diff r ((k:ℤ)-i) := by
  obtain ⟨k,rfl⟩ := Nat.exists_eq_succ_of_ne_zero hk.ne'
  unfold diff
  have e : ((k+1:ℕ):ℤ)-1 = k := by omega
  rw [e,convolution _ _ _ N hN,convolution _ _ _ N (by omega),← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  have eq : ((k+1:ℕ):ℤ)-i-1 = k-i := by omega
  rw [eq,mul_sub]



theorem row_mirror (n : ℕ) (k : ℤ) : row n (n-k) = row n k := by
  by_cases neg : k<0
  · have pos : 0 ≤ (n:ℤ)-k := by omega
    have out : n < ((n:ℤ)-k).toNat := by omega
    simp [row, pos, not_le.mpr neg,Nat.choose_eq_zero_of_lt out]
  · lift k to ℕ using le_of_not_gt neg
    by_cases inside : k ≤ n
    · simpa [row,inside] using congrArg (fun z : ℕ => (z:ℤ)) (Nat.choose_symm inside)
    · simp [row,inside,Nat.choose_eq_zero_of_lt (Nat.lt_of_not_ge inside)]

theorem diff_mirror (n : ℕ) (k : ℤ) : diff n (n+1-k) = -diff n k := by
  unfold diff
  rw [show (n:ℤ)+1-k-1=n-k by ring, show (n:ℤ)+1-k=n-(k-1) by ring,
    row_mirror,row_mirror]
  ring

theorem diff_nonneg (n : ℕ) (k : ℤ) (left : 2*k ≤ n+1) : 0 ≤ diff n k := by
  by_cases nonpos : k ≤ 0
  · have neg : k-1<0 := by omega
    unfold diff row
    rw [if_neg (not_le.mpr neg)]
    split <;> simp
  · lift k to ℕ using (by omega : 0 ≤ k)
    obtain ⟨t,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : k ≠ 0)
    have e : ((t+1:ℕ):ℤ)-1=t := by omega
    simp only [diff,e,row,Int.natCast_nonneg,↓reduceIte,Int.toNat_natCast, sub_nonneg, Nat.cast_le]
    by_cases h : t < n/2
    · exact Nat.choose_le_succ_of_lt_half_left h
    · have eq : n-(t+1)=t := by omega
      have sym := Nat.choose_symm (show t+1≤n by omega)
      rw [eq] at sym
      exact sym.le

theorem diff_nonpos (n : ℕ) (k : ℤ) (right : n+1 ≤ 2*k) : diff n k ≤ 0 := by
  have h := diff_nonneg n (n+1-k) (by omega)
  rw [diff_mirror] at h
  omega



private theorem choose_between (d i j : ℕ) (ij : i ≤ j) (endpt : i+j ≤ d) :
    d.choose i ≤ d.choose j := by
  have up (a b : ℕ) (ab : a ≤ b) (mid : b ≤ d/2) : d.choose a ≤ d.choose b := by
    induction b with
    | zero => simp [Nat.eq_zero_of_le_zero ab]
    | succ b ih =>
      by_cases e : a=b+1
      · simp [e]
      · exact (ih (by omega) (by omega)).trans (Nat.choose_le_succ_of_lt_half_left (by omega))
  by_cases left : j ≤ d/2
  · exact up _ _ ij left
  · rw [← Nat.choose_symm (show j≤d by omega)]
    exact up _ _ (by omega) (by omega)

private theorem twice_choose (d s : ℕ) (hd : 3*s+2 ≤ d) :
    2*d.choose s ≤ d.choose (s+1) := by
  apply Nat.le_of_mul_le_mul_right (c := s+1) _ (by omega)
  rw [Nat.choose_succ_right_eq]
  have h : 2*(s+1) ≤ d-s := by omega
  nlinarith [Nat.mul_le_mul_left (d.choose s) h]

/-- A row difference dominates the loss from one shifted smaller row. -/
theorem covers_deficit (d r k s : ℕ) (left : 2*k ≤ d+r) (hk : 0<k)
    (hd : 3*s+2 ≤ d) :
    0 ≤ diff (d+r) k + (d.choose s : ℤ)*diff r ((k:ℤ)-s) := by
  by_cases good : 0 ≤ diff r ((k:ℤ)-s)
  · exact add_nonneg (diff_nonneg _ _ (by omega)) (mul_nonneg (by positivity) good)
  have upper : (r:ℤ)+1 < 2*((k:ℤ)-s) := by
    by_contra! h
    exact good (diff_nonneg _ _ h)
  let t := 2*k-r-1
  have tid : (t:ℤ)=2*(k:ℤ)-r-1 := by dsimp [t]; omega
  have td : t < d := by omega
  let N := max k t
  let w (i : ℕ) : ℤ := (d.choose i : ℤ)+(if i=s then (d.choose s:ℤ) else 0)
  let f (i : ℕ) : ℤ := w i * diff r ((k:ℤ)-i)
  have pair (i j : ℕ) (eq : i+j=t) (le : i ≤ j) : 0 ≤ f i+f j := by
    have mirror : diff r ((k:ℤ)-j) = -diff r ((k:ℤ)-i) := by
      rw [← diff_mirror]; congr 1; omega
    by_cases same : i=j
    · subst j
      have zero : diff r ((k:ℤ)-i)=0 := by omega
      simp [f,zero]
    have weights : w i ≤ w j := by
      unfold w
      by_cases special : i=s
      · subst i
        simp [Ne.symm same]
        have inc := (twice_choose d s hd).trans (choose_between d (s+1) j (by omega) (by omega))
        exact_mod_cast (by omega : d.choose s+d.choose s ≤ d.choose j)
      · have inc := choose_between d i j le (by omega)
        simp [special]
        split <;> omega
    have sign := diff_nonpos r ((k:ℤ)-i) (by omega)
    unfold f
    rw [mirror]
    nlinarith [mul_nonneg (sub_nonneg.mpr weights) (neg_nonneg.mpr sign)]
  have both : 0 ≤ ∑ i ∈ Finset.range (t+1), (f i+f (t-i)) := by
    apply Finset.sum_nonneg
    intro i hi
    have hi' := Finset.mem_range.mp hi
    by_cases h : i ≤ t-i
    · exact pair _ _ (by omega) h
    · rw [add_comm]; exact pair _ _ (by omega) (by omega)
  rw [Finset.sum_add_distrib] at both
  have flip := Finset.sum_range_reflect f (t+1)
  simp only [Nat.add_sub_cancel] at flip
  rw [flip] at both
  have initialSum : 0 ≤ ∑ i ∈ Finset.range (t+1), f i := by omega
  have all : 0 ≤ ∑ i ∈ Finset.range (N+1), f i := initialSum.trans (Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono
      (show t+1 ≤ N+1 by dsimp [N]; omega)) (by
        intro i _ out
        have gt : t < i := by simp at out; omega
        apply mul_nonneg _ (diff_nonneg _ _ (by omega))
        unfold w; split <;> positivity))
  rw [diff_convolution d r k N hk (le_max_left _ _)]
  unfold f w at all
  simp only [add_mul,ite_mul,zero_mul,Finset.sum_add_distrib] at all
  simpa [Finset.mem_range,show s < N+1 by dsimp [N]; omega] using all




private theorem choose_budget (b d : ℕ) (hd : 2*b ≤ d) (s : ℕ) (hs : s ≤ b) :
    2^s*b.choose s ≤ d.choose s := by
  induction s with
  | zero => simp
  | succ s ih =>
    have prev := ih (by omega)
    apply Nat.le_of_mul_le_mul_right (c:=s+1) _ (by omega)
    calc
      _ = 2*(2^s*b.choose s)*(b-s) := by
        rw [pow_succ]; have := Nat.choose_succ_right_eq b s
        nlinarith only [congrArg (2*2^s * ·) this]
      _ ≤ d.choose s*(d-s) := by
        have bd : 2*(b-s) ≤ d-s := by omega
        simpa [mul_assoc,mul_left_comm,mul_comm] using Nat.mul_le_mul prev bd
      _ = _ := (Nat.choose_succ_right_eq d s).symm

private theorem geometric (b : ℕ) :
    (∑ i ∈ Finset.range b, (1:ℚ)/2^(i+1)) = 1-1/2^b := by
  induction b with
  | zero => simp
  | succ b ih => rw [Finset.sum_range_succ,ih,pow_succ]; ring

/-- A decomposition is given by families indexed by outside size s>0;
r counts the available inside vertices in each summand. -/
def mixture {ι : Type*} (L b : ℕ) (A : ℕ → Finset ι) (r : ℕ → ι → ℕ) (k : ℤ) : ℤ :=
  row L k + ∑ i ∈ Finset.range b, ∑ z ∈ A (i+1),row (r (i+1) z) (k-(i+1:ℕ))

theorem mixture_step {ι : Type*} (L b : ℕ) (A : ℕ → Finset ι) (r : ℕ → ι → ℕ)
    (card : ∀ s, (A s).card ≤ b.choose s)
    (neighbors : ∀ s, 1 ≤ s → ∀ z ∈ A s, r s z + (3*b+2) ≤ L)
    (k : ℕ) (hk : 0 < k) :
    (2*k ≤ L → mixture L b A r (k-1:ℤ) ≤ mixture L b A r k) ∧
    (L+1 ≤ 2*k → mixture L b A r k ≤ mixture L b A r (k-1:ℤ)) := by
  have delta : mixture L b A r k - mixture L b A r (k-1:ℤ) =
      diff L k + ∑ i ∈ Finset.range b, ∑ z ∈ A (i+1),diff (r (i+1) z) ((k:ℤ)-(i+1:ℕ)) := by
    unfold mixture diff
    rw [add_sub_add_comm,← Finset.sum_sub_distrib]
    congr 1
    apply Finset.sum_congr rfl
    intro i _
    rw [← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro z _
    congr 2 <;> omega
  constructor
  · intro left
    have base := diff_nonneg L k (by omega)
    have localBound (s : ℕ) (hs : 0<s) (sb : s≤b) (z : ι) (hz : z ∈ A s) :
        -(diff L k : ℚ)/(2^s*(b.choose s :ℚ)) ≤ (diff (r s z) ((k:ℤ)-s):ℚ) := by
      let d := L-r s z
      have neigh := neighbors s hs z hz
      have ld : d+r s z=L := by dsimp [d]; omega
      have budget := choose_budget b d (by omega) s sb
      have covered := covers_deficit d (r s z) k s (by omega) hk (by omega)
      rw [ld] at covered
      have positive := Nat.choose_pos sb
      apply (div_le_iff₀ (by positivity)).mpr
      by_cases sign : 0 ≤ diff (r s z) ((k:ℤ)-s)
      · have posQ : (0:ℚ) ≤ diff (r s z) ((k:ℤ)-s) := by exact_mod_cast sign
        have baseQ : (0:ℚ) ≤ diff L k := by exact_mod_cast base
        exact (neg_nonpos.mpr baseQ).trans (mul_nonneg posQ (by positivity))
      · have ineq : -(diff L k) ≤ diff (r s z) ((k:ℤ)-s)*(2^s*(b.choose s :ℤ)) := by
          have budgetZ : (2:ℤ)^s*b.choose s ≤ d.choose s := by exact_mod_cast budget
          nlinarith [mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr budgetZ) (le_of_lt (lt_of_not_ge sign))]
        exact_mod_cast ineq
    have per (i : ℕ) (hi : i ∈ Finset.range b) :
        -(diff L k : ℚ)/2^(i+1) ≤ ∑ z ∈ A (i+1), (diff (r (i+1) z) ((k:ℤ)-(i+1:ℕ)):ℚ) := by
      have sb := Finset.mem_range.mp hi
      have pos := Nat.choose_pos (show i+1≤b by omega)
      have count : ((A (i+1)).card:ℚ) ≤ b.choose (i+1) := by exact_mod_cast card (i+1)
      have neg : -(diff L k : ℚ)/(2^(i+1)*(b.choose (i+1):ℚ)) ≤ 0 := by
        apply div_nonpos_of_nonpos_of_nonneg _ (by positivity)
        exact neg_nonpos.mpr (by exact_mod_cast base)
      have sumBd := Finset.sum_le_sum (fun z hz => localBound (i+1) (by omega) (by omega) z hz)
      simp only [Finset.sum_const,nsmul_eq_mul] at sumBd
      apply LE.le.trans _ sumBd
      apply LE.le.trans _ (mul_le_mul_of_nonpos_right count neg)
      have nz : (b.choose (i+1):ℚ) ≠ 0 := by positivity
      field_simp <;> rfl
    have allBd := Finset.sum_le_sum per
    have geomBound : (∑ i ∈ Finset.range b, -(diff L k:ℚ)/2^(i+1)) ≥ -(diff L k:ℚ) := by
      simp_rw [div_eq_mul_inv]
      rw [← Finset.mul_sum]
      have g := geometric b
      simp only [one_div] at g
      rw [g]
      have B : (0:ℚ) ≤ diff L k := by exact_mod_cast base
      nlinarith [mul_nonneg B (show 0 ≤ ((2:ℚ)^b)⁻¹ by positivity)]
    have final := geomBound.trans allBd
    push_cast at final
    have integral : -(diff L k) ≤ ∑ i ∈ Finset.range b, ∑ z ∈ A (i+1),
      diff (r (i+1) z) ((k:ℤ)-(i+1:ℕ)) := by exact_mod_cast final
    omega
  · intro right
    have base := diff_nonpos L k (by omega)
    have neg : ∑ i ∈ Finset.range b, ∑ z ∈ A (i+1),diff (r (i+1) z) ((k:ℤ)-(i+1:ℕ)) ≤ 0 := by
      apply Finset.sum_nonpos
      intro i hi
      apply Finset.sum_nonpos
      intro z hz
      have := neighbors (i+1) (by omega) z hz
      have := Finset.mem_range.mp hi
      apply diff_nonpos; omega
    omega



section Graph
variable {α : Type*} [DecidableEq α] (R : α → α → Prop) [DecidableRel R]

/-- R is the compatibility relation, including self-compatibility. -/
def safe (S : Finset α) : Prop := ∀ x ∈ S, ∀ y ∈ S, R x y
instance (S : Finset α) : Decidable (safe R S) := by unfold safe; infer_instance
def sets (V : Finset α) (k : ℕ) := (V.powersetCard k).filter (safe R)
def available (U T : Finset α) := U.filter fun x => ∀ y ∈ T, R x y

private theorem mem_sets (V S : Finset α) (k : ℕ) :
    S ∈ sets R V k ↔ (S ⊆ V ∧ S.card=k) ∧ safe R S := by
  simp [sets,Finset.mem_powersetCard]

private theorem safe_sub {X Y : Finset α} (sub : X ⊆ Y) (ok : safe R Y) : safe R X :=
  fun a ha b hb => ok a (sub ha) b (sub hb)

private theorem fiber_count (symm : ∀ x y, R x y → R y x) (U W T : Finset α)
    (disj : Disjoint U W) (ok : safe R U) (tW : T ⊆ W) (tOk : safe R T) (k : ℕ) :
    (((sets R (U∪W) k).filter (fun X => X ∩ W = T)).card : ℤ) =
      row (available R U T).card ((k:ℤ)-T.card) := by
  classical
  let F := (sets R (U∪W) k).filter (fun X => X ∩ W = T)
  have data (X : Finset α) (hx : X ∈ F) :
      (X ⊆ U∪W ∧ X.card=k) ∧ safe R X ∧ X ∩ W = T := by
    obtain ⟨h,e⟩ := Finset.mem_filter.mp hx
    obtain ⟨sub,ind⟩ := (mem_sets _ _ _ _).mp h
    exact ⟨sub,ind,e⟩
  by_cases small : k < T.card
  · have empty : F = ∅ := by
      apply Finset.eq_empty_iff_forall_notMem.mpr
      intro X hx
      obtain ⟨⟨_,len⟩,_,e⟩ := data X hx
      have cc := Finset.card_le_card (Finset.inter_subset_left (s₁:=X) (s₂:=W))
      rw [e,len] at cc
      omega
    change (F.card:ℤ) = _
    simp [empty,row,not_le.mpr small]
  · have sk : T.card ≤ k := by omega
    simp only [row,sub_nonneg, Nat.cast_le,sk,↓reduceIte,Int.toNat_sub,Int.toNat_natCast]
    rw [← Finset.card_powersetCard]
    apply congrArg (fun x : ℕ => (x:ℤ))
    apply Finset.card_bij' (fun X _ => X \ W) (fun A _ => A ∪ T)
    · intro X hx
      obtain ⟨⟨sub,len⟩,ind,e⟩ := data X hx
      apply Finset.mem_powersetCard.mpr
      constructor
      · intro x h
        obtain ⟨xin,xout⟩ := Finset.mem_sdiff.mp h
        apply Finset.mem_filter.mpr
        refine ⟨(Finset.mem_union.mp (sub xin)).resolve_right xout,?_⟩
        intro y hy
        rw [← e] at hy
        exact ind x xin y (Finset.mem_inter.mp hy).1
      · have h := Finset.card_sdiff_add_card_inter X W
        rw [e,len] at h
        omega
    · intro A hA
      obtain ⟨sub,len⟩ := Finset.mem_powersetCard.mp hA
      have sU : A ⊆ U := sub.trans (Finset.filter_subset _ _)
      have sep := disj.mono sU tW
      apply Finset.mem_filter.mpr
      constructor
      · apply (mem_sets _ _ _ _).mpr
        refine ⟨⟨Finset.union_subset_union sU tW,?_⟩,?_⟩
        · rw [Finset.card_union_of_disjoint sep,len]; omega
        · intro x hx y hy
          rcases Finset.mem_union.mp hx with hx|hx <;> rcases Finset.mem_union.mp hy with hy|hy
          · exact ok x (sU hx) y (sU hy)
          · exact (Finset.mem_filter.mp (sub hx)).2 y hy
          · exact symm _ _ ((Finset.mem_filter.mp (sub hy)).2 x hx)
          · exact tOk x hx y hy
      · ext x
        simp only [Finset.mem_inter,Finset.mem_union]
        have ex : x ∈ U → x ∉ W := fun hx => Finset.disjoint_left.mp disj hx
        grind
    · intro X hx
      obtain ⟨_,_,e⟩ := data X hx
      rw [←e]; ext; simp; tauto
    · intro A hA
      have sU := (Finset.mem_powersetCard.mp hA).1.trans (Finset.filter_subset _ _)
      ext x
      simp only [Finset.mem_sdiff,Finset.mem_union]
      have ex : x ∈ U → x ∉ W := fun hx => Finset.disjoint_left.mp disj hx
      grind



theorem graph_decomposition (symm : ∀ x y, R x y → R y x) (U W : Finset α)
    (disj : Disjoint U W) (ok : safe R U) (k : ℕ) :
    ((sets R (U∪W) k).card : ℤ) =
      mixture U.card W.card (sets R W) (fun _ T => (available R U T).card) k := by
  classical
  let family := W.powerset.filter (safe R)
  have projection : ((sets R (U∪W) k : Finset _) : Set _).MapsTo
      (fun X : Finset α => X ∩ W) (family : Set (Finset α)) := by
    intro X hx
    exact Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr Finset.inter_subset_right,
      safe_sub R Finset.inter_subset_left ((mem_sets _ _ _ _).mp hx).2⟩
  have rankMap : (family : Set (Finset α)).MapsTo Finset.card (Finset.range (W.card+1) : Set ℕ) := by
    intro T hT
    exact Finset.mem_range_succ_iff.mpr (Finset.card_le_card
      (Finset.mem_powerset.mp (Finset.mem_filter.mp hT).1))
  have rankFiber (s : ℕ) : family.filter (fun T => T.card=s) = sets R W s := by
    ext T
    simp [family,sets,Finset.mem_powersetCard,and_assoc,and_left_comm,and_comm]
  let val := fun T : Finset α => row (available R U T).card ((k:ℤ)-T.card)
  calc
    _ = ∑ T ∈ family, val T := by
      rw [Finset.card_eq_sum_card_fiberwise projection, Nat.cast_sum]
      apply Finset.sum_congr rfl
      intro T hT
      exact fiber_count R symm U W T disj ok (Finset.mem_powerset.mp
        (Finset.mem_filter.mp hT).1) (Finset.mem_filter.mp hT).2 k
    _ = ∑ s ∈ Finset.range (W.card+1), ∑ T ∈ sets R W s,
        row (available R U T).card ((k:ℤ)-s) := by
      rw [← Finset.sum_fiberwise_of_maps_to rankMap val]
      apply Finset.sum_congr rfl
      intro s _
      rw [rankFiber]
      apply Finset.sum_congr rfl
      intro T hT
      simp only [val,((mem_sets _ _ _ _).mp hT).1.2]
    _ = _ := by
      rw [Finset.sum_range_succ']
      have empty : sets R W 0 = {∅} := by
        ext T
        simp only [sets,Finset.powersetCard_zero,Finset.mem_filter,Finset.mem_singleton]
        constructor
        · exact And.left
        · rintro rfl; simp [safe]
      simp [empty,available,mixture,add_comm]




/-- For the independence counts, floor(|U|/2) is a mode. -/
theorem graph_peak (symm : ∀ x y, R x y → R y x) (U W : Finset α)
    (disj : Disjoint U W) (ok : safe R U)
    (degree : ∀ y ∈ W, 3*W.card+2 ≤ (U.filter fun x => ¬ R x y).card)
    (k : ℕ) :
    (k < U.card/2 → (sets R (U∪W) k).card ≤ (sets R (U∪W) (k+1)).card) ∧
    (U.card/2 ≤ k → (sets R (U∪W) (k+1)).card ≤ (sets R (U∪W) k).card) := by
  classical
  have card (s : ℕ) : (sets R W s).card ≤ W.card.choose s := by
    rw [← Finset.card_powersetCard]
    exact Finset.card_le_card (Finset.filter_subset _ _)
  have neighbors (s : ℕ) (hs : 1≤s) (T : Finset α) (hT : T ∈ sets R W s) :
      (available R U T).card+(3*W.card+2) ≤ U.card := by
    obtain ⟨⟨sub,len⟩,_⟩ := (mem_sets _ _ _ _).mp hT
    obtain ⟨y,hy⟩ := Finset.card_pos.mp (show 0<T.card by omega)
    have avail : available R U T ⊆ U.filter (fun x => R x y) := by
      intro x hx
      obtain ⟨hu,all⟩ := Finset.mem_filter.mp hx
      exact Finset.mem_filter.mpr ⟨hu,all y hy⟩
    have count := Finset.card_filter_add_card_filter_not (s:=U) (fun x => R x y)
    have deg := degree y (sub hy)
    have := Finset.card_le_card avail
    omega
  have h := mixture_step U.card W.card (sets R W) (fun _ T => (available R U T).card)
    card neighbors (k+1) (by omega)
  rw [show ((k+1:ℕ):ℤ)-1=k by omega,← graph_decomposition R symm U W disj ok,
    ← graph_decomposition R symm U W disj ok] at h
  exact ⟨fun hk => by exact_mod_cast h.1 (by omega),fun hk => by exact_mod_cast h.2 (by omega)⟩

end Graph

/-- The graph theorem for the literal zero-divisor coefficients. -/
theorem zero_divisor_peak (n : ℕ) (U W : Finset ℕ)
    (partition : U ∪ W = (ZeroDivisors.vertices n).toFinset) (disj : Disjoint U W)
    (ok : ∀ x ∈ U, ∀ y ∈ U, x ≠ y → (x*y)%n ≠ 0)
    (degree : ∀ y ∈ W, 3*W.card+2 ≤ (U.filter (fun x => x ≠ y ∧ (x*y)%n=0)).card)
    (k : ℕ) :
    (k < U.card/2 → ZeroDivisors.coefficient n k ≤ ZeroDivisors.coefficient n (k+1)) ∧
    (U.card/2 ≤ k → ZeroDivisors.coefficient n (k+1) ≤ ZeroDivisors.coefficient n k) := by
  let R := fun x y : ℕ => x ≠ y → (x*y)%n ≠ 0
  have symm (x y : ℕ) : R x y → R y x := fun h ne => by simpa [Nat.mul_comm] using h ne.symm
  have h := graph_peak R symm U W disj ok (by simpa [R] using degree) k
  have bridge (j : ℕ) : (sets R (U∪W) j).card = ZeroDivisors.coefficient n j := by
    rw [partition,← ZeroDivisors.graphCount_eq_coefficient]
    rfl
  simpa only [bridge] using h

end Smoothing
