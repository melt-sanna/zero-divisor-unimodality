import PairUpper

namespace Rather.FiniteVerifier
open Finset

/-- Total variation of the sparse terms after weighting each degree by z^l. -/
def tiltedMass (z : ℚ) : Terms → ℚ
  | [] => 0
  | (l,c)::t => |(c:ℚ)| *z^l + tiltedMass z t

private theorem tiltedMass_add (z : ℚ) (hz : 0≤z) (a : ℕ) (c : ℤ) (t : Terms) :
    tiltedMass z (addTerm a c t) ≤ |(c:ℚ)| *z^a + tiltedMass z t := by
  induction t with
  | nil => by_cases h : c=0 <;> simp [tiltedMass,addTerm,h]
  | cons p t ih =>
    obtain ⟨b,q⟩ := p
    by_cases h : a=b
    · subst b
      by_cases zero : c+q=0
      · simp [addTerm,tiltedMass,zero]; have h₁ := mul_nonneg (abs_nonneg (c:ℚ)) (pow_nonneg hz a); have h₂ := mul_nonneg (abs_nonneg (q:ℚ)) (pow_nonneg hz a); linarith
      · simp [addTerm,zero,tiltedMass]
        have h := mul_le_mul_of_nonneg_right (abs_add_le (c:ℚ) q) (pow_nonneg hz a)
        linarith
    · simp only [addTerm,if_neg h,tiltedMass]; linarith

private theorem tiltedMass_collect (z : ℚ) (hz : 0≤z) (t : Terms) :
    tiltedMass z (collect t) ≤ tiltedMass z t := by
  induction t with
  | nil => rfl
  | cons p t ih =>
    obtain ⟨a,c⟩ := p
    exact (tiltedMass_add z hz a c _).trans (add_le_add_right ih _)

private theorem tiltedMass_append (z : ℚ) (t u : Terms) :
    tiltedMass z (t++u) = tiltedMass z t + tiltedMass z u := by
  induction t with
  | nil => simp [tiltedMass]
  | cons p t ih => obtain ⟨a,c⟩ := p; simp [tiltedMass,ih,add_assoc]

private theorem tiltedMass_shift (z : ℚ) (t : Terms) (a : ℕ) (c : ℤ) :
    tiltedMass z (shift t a c) = |(c:ℚ)| *z^a*tiltedMass z t := by
  induction t with
  | nil => simp [shift,tiltedMass]
  | cons p t ih =>
    obtain ⟨b,q⟩ := p
    change |((c*q:ℤ):ℚ)| *z^(b+a) + tiltedMass z (shift t a c) = _
    rw [ih,Int.cast_mul,abs_mul,pow_add]; simp only [tiltedMass]; ring

def classCost (z : ℚ) (w : ℕ → ℕ) (n s : ℕ) : ℚ :=
  ((if s*s∣n then w s else 1:ℕ):ℚ)*(1+z^blockSize w n s)

def fiberCost (z : ℚ) (w : ℕ → ℕ) (n : ℕ) (L : List ℕ) (x : ℕ) : ℚ :=
  1+(L.map (fun s => if pairKey n s=x then classCost z w n s else 0)).sum

def envelope (z : ℚ) (w : ℕ → ℕ) (n : ℕ) (keys : Finset ℕ) (L : List ℕ) : ℚ :=
  ∏ x ∈ keys, fiberCost z w n L x

private theorem classCost_nn (z : ℚ) (hz : 0≤z) (w : ℕ → ℕ) (n s : ℕ) :
    0≤classCost z w n s := by unfold classCost; positivity

private theorem fiberCost_cons (z : ℚ) (w : ℕ → ℕ) (n s : ℕ) (L : List ℕ) (x : ℕ) :
    fiberCost z w n (s::L) x = fiberCost z w n L x +
      (if pairKey n s=x then classCost z w n s else 0) := by simp [fiberCost,add_left_comm,add_comm]

private theorem fiberCost_ge_one (z : ℚ) (hz : 0≤z) (w : ℕ → ℕ) (n : ℕ) (L : List ℕ) (x : ℕ) :
    1≤fiberCost z w n L x := by
  induction L with
  | nil => simp [fiberCost]
  | cons s t ih =>
    rw [fiberCost_cons]; split <;> linarith [classCost_nn z hz w n s]

private theorem fiberCost_filter (z : ℚ) (hz : 0≤z) (w : ℕ → ℕ) (n : ℕ) (p : ℕ → Bool)
    (L : List ℕ) (x : ℕ) :
    fiberCost z w n (L.filter p) x ≤ fiberCost z w n L x := by
  induction L with
  | nil => rfl
  | cons s t ih =>
    cases hp : p s <;> simp only [List.filter_cons,hp,if_true,Bool.false_eq_true,if_false,fiberCost_cons]
    · split <;> linarith [classCost_nn z hz w n s]
    · linarith

theorem envelope_step (z : ℚ) (hz : 0≤z) (w : ℕ → ℕ) (n s : ℕ) (K : Finset ℕ) (L : List ℕ)
    (key : pairKey n s ∈ K) (F : List ℕ) (gone : fiberCost z w n F (pairKey n s)=1)
    (smaller : ∀ x,fiberCost z w n F x ≤ fiberCost z w n L x) :
    envelope z w n K L + classCost z w n s * envelope z w n K F ≤ envelope z w n K (s::L) := by
  let a := pairKey n s
  have splitP (M : List ℕ) : envelope z w n K M =
      fiberCost z w n M a * envelope z w n (K.erase a) M :=
    (Finset.mul_prod_erase _ _ key).symm
  have rest : envelope z w n (K.erase a) (s::L) = envelope z w n (K.erase a) L := by
    apply Finset.prod_congr rfl
    intro x hx
    rw [fiberCost_cons,if_neg (Finset.ne_of_mem_erase hx).symm,add_zero]
  have le : envelope z w n (K.erase a) F ≤ envelope z w n (K.erase a) L :=
    Finset.prod_le_prod (fun x _ => (by norm_num : (0:ℚ)≤1).trans (fiberCost_ge_one z hz w n F x))
      (fun x _ => smaller x)
  rw [splitP L,splitP F,splitP (s::L),gone,one_mul,rest,fiberCost_cons,if_pos rfl]
  have := mul_le_mul_of_nonneg_left le (classCost_nn z hz w n s)
  linarith
end Rather.FiniteVerifier
namespace Rather.FiniteVerifier
open Finset

private theorem pair_edge {n s t : ℕ} (hn : n≠0) (hs : s∣n) (ht : t∣n)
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

private theorem mass_nonnegative (z : ℚ) (hz : 0≤z) (L : Terms) : 0≤tiltedMass z L := by
  induction L with
  | nil => rfl
  | cons p t ih =>
    obtain ⟨a,c⟩ := p
    exact add_nonneg (mul_nonneg (abs_nonneg _) (pow_nonneg hz _)) ih

theorem tiltedMass_le_envelope (z : ℚ) (hz : 0≤z) (w : ℕ → ℕ) (n : ℕ) (K : Finset ℕ)
    (L : List ℕ) (hn : n≠0) (nd : L.Nodup) (valid : ∀ s∈L,s∣n)
    (keys : ∀ s∈L,pairKey n s∈K) :
    tiltedMass z (peeledTerms w n L) ≤ envelope z w n K L := by
  cases hl : L with
  | nil => simp [peeledTerms,tiltedMass,envelope,fiberCost]
  | cons s rest =>
    subst L
    let F := rest.filter (fun t => decide (¬s*t ∣ n))
    have vr : ∀ t∈rest,t∣n := fun t ht => valid t (by simp [ht])
    have kr : ∀ t∈rest,pairKey n t∈K := fun t ht => keys t (by simp [ht])
    have vf : ∀ t∈F,t∣n := fun t ht => vr t (List.mem_filter.mp ht).1
    have kf : ∀ t∈F,pairKey n t∈K := fun t ht => kr t (List.mem_filter.mp ht).1
    have r := tiltedMass_le_envelope z hz w n K rest hn (List.nodup_cons.mp nd).2 vr kr
    have f := tiltedMass_le_envelope z hz w n K F hn ((List.nodup_cons.mp nd).2.filter _) vf kf
    have gone : fiberCost z w n F (pairKey n s)=1 := by
      unfold fiberCost
      suffices h : (F.map fun t => if pairKey n t=pairKey n s then classCost z w n t else 0).sum=0 by simp [h]
      apply List.sum_eq_zero
      intro y hy
      obtain ⟨t,ht,rfl⟩ := List.mem_map.mp hy
      have j := List.mem_filter.mp ht
      apply if_neg
      intro e
      have edge := pair_edge hn (valid s (by simp)) (vr t j.1)
        (fun eq => (List.nodup_cons.mp nd).1 (eq ▸ j.1)) e.symm
      simpa [edge] using j.2
    have step := envelope_step z hz w n s K rest (keys _ (by simp)) F gone
      (fun x => fiberCost_filter z hz w n _ rest x)
    apply le_trans _ step
    rw [peeledTerms.eq_2]
    dsimp only
    split
    · rename_i h
      have same : F=rest := h.1
      rw [tiltedMass_shift,same] at *
      simp only [classCost,blockSize,if_neg h.2,Nat.cast_one,one_mul,Int.cast_one,abs_one] at *
      have nonnegative := mass_nonnegative z hz (peeledTerms w n rest)
      have scales := mul_le_mul_of_nonneg_left r (pow_nonneg hz (w s))
      nlinarith
    · apply (tiltedMass_collect z hz _).trans
      rw [tiltedMass_append,tiltedMass_append,tiltedMass_shift,tiltedMass_shift]
      let q : ℤ := if s*s∣n then w s else 1
      have qq : |(q:ℚ)| = ((if s*s∣n then w s else 1:ℕ):ℚ) := by
        dsimp [q]; split <;> simp
      change tiltedMass z (peeledTerms w n rest) + |(q:ℚ)| * z^(blockSize w n s)*tiltedMass z (peeledTerms w n F) +
        |((-q:ℤ):ℚ)| * z^0*tiltedMass z (peeledTerms w n F) ≤ _
      rw [Int.cast_neg,abs_neg,qq,pow_zero,mul_one]
      have scaled := mul_le_mul_of_nonneg_left f (classCost_nn z hz w n s)
      unfold classCost at *
      nlinarith only [r,scaled]
termination_by L.length
decreasing_by all_goals subst_vars; all_goals simp_wf <;> exact List.length_filter_le _ _
end Rather.FiniteVerifier
namespace Rather.FiniteVerifier
open Finset

/-- Evalutes an upper bound for (3/4)^d with at most 128 fractional bits. -/
def decay (d : ℕ) : ℚ := (1/2:ℚ)^min 128 (d/3)

theorem decay_sound (d : ℕ) : (3/4:ℚ)^d ≤ decay d := by
  let e := min 128 (d/3)
  have h : 3*e≤d := by dsimp [e]; omega
  calc
    _ ≤ (3/4:ℚ)^(3*e) := pow_le_pow_of_le_one (by norm_num) (by norm_num) h
    _ ≤ decay d := by rw [pow_mul]; exact pow_le_pow_left₀ (by norm_num) (by norm_num) _

private theorem normalized_power {a m : ℕ} (small : a≤m) :
    (4/3:ℚ)^a ≤ decay (m-a)*(4/3:ℚ)^m := by
  have mono := mul_le_mul_of_nonneg_right (decay_sound (m-a)) (show (0:ℚ)≤(4/3:ℚ)^m by positivity)
  have split : (4/3:ℚ)^m = (4/3:ℚ)^(m-a)*(4/3:ℚ)^a := by rw [←pow_add,Nat.sub_add_cancel small]
  apply le_trans _ mono
  rw [split,←mul_assoc,←mul_pow]; norm_num

def normalizedFiber (w : ℕ → ℕ) (n : ℕ) (L : List ℕ) (x : ℕ) : ℚ :=
  let m := keyCap w n L x
  decay m + (L.map fun s => if pairKey n s=x then
    ((if s*s∣n then w s else 1:ℕ):ℚ)*(decay m+decay (m-blockSize w n s)) else 0).sum

private theorem normalizedFiber_bound (w : ℕ → ℕ) (n : ℕ) (L : List ℕ) (x : ℕ) :
    fiberCost (4/3) w n L x ≤ normalizedFiber w n L x*(4/3:ℚ)^(keyCap w n L x) := by
  let m := keyCap w n L x
  let un := fun s => if pairKey n s=x then classCost (4/3) w n s else 0
  let norm := fun s => if pairKey n s=x then ((if s*s∣n then w s else 1:ℕ):ℚ)*
    (decay m+decay (m-blockSize w n s)) else 0
  have one : (1:ℚ)≤decay m*(4/3:ℚ)^m := by simpa using (normalized_power (a:=0) (Nat.zero_le m))
  have each (s : ℕ) (hs : s∈L) : un s ≤ norm s*(4/3:ℚ)^m := by
    dsimp [un,norm]
    split
    · rename_i e
      have le : blockSize w n s ≤ m := by
        have h := Finset.le_sup (f:=fun t => if pairKey n t=x then blockSize w n t else 0)
          (List.mem_toFinset.mpr hs)
        simpa [m,keyCap,e] using h
      have both := add_le_add one (normalized_power le)
      let q : ℚ := ((if s*s∣n then w s else 1:ℕ):ℚ)
      have mult := mul_le_mul_of_nonneg_left both (show 0≤q by dsimp [q]; positivity)
      unfold classCost
      dsimp [q] at mult
      linarith only [mult]
    · simp
  have allSum (S : List ℕ) (sub : S⊆L) :
      (S.map un).sum ≤ (S.map norm).sum*(4/3:ℚ)^m := by
    induction S with
    | nil => simp
    | cons a s ih =>
      have u := each a (sub (by simp))
      have other := ih (fun t ht => sub (by simp [ht]))
      simp only [List.map_cons,List.sum_cons,add_mul]
      exact add_le_add u other
  change 1+(L.map un).sum ≤ (decay m+(L.map norm).sum)*(4/3:ℚ)^m
  rw [add_mul]
  exact add_le_add one (allSum L (by simp))

def tiltedBound (w : ℕ → ℕ) (n : ℕ) (L : List ℕ) : ℚ :=
  ∏ x ∈ pairClasses n L,normalizedFiber w n L x

theorem tiltedBound_sound (w : ℕ → ℕ) (n : ℕ) (L : List ℕ)
    (hn : n≠0) (nd : L.Nodup) (valid : ∀ s∈L,s∣n) :
    tiltedMass (4/3) (peeledTerms w n L) ≤ tiltedBound w n L*(4/3:ℚ)^(pairUpper w n L) := by
  have bound := tiltedMass_le_envelope (4/3) (by norm_num) w n (pairClasses n L) L hn nd valid
    (fun s hs => Finset.mem_image.mpr ⟨s,List.mem_toFinset.mpr hs,rfl⟩)
  apply bound.trans
  have prod := Finset.prod_le_prod (s:=pairClasses n L)
    (fun x _ => (by norm_num : (0:ℚ)≤1).trans (fiberCost_ge_one (4/3) (by norm_num) w n L x))
    (fun x _ => normalizedFiber_bound w n L x)
  simpa [envelope,tiltedBound,pairUpper,Finset.prod_mul_distrib,Finset.prod_pow_eq_pow_sum] using prod
end Rather.FiniteVerifier
namespace Rather.FiniteVerifier
open Finset

theorem sum_tilted_weight (z : ℚ) (hz : 0≤z) (t : Terms) (S : Finset ℕ) :
    ∑ l ∈ S, |(weight t l:ℚ)| * z^l ≤ tiltedMass z t := by
  induction t with
  | nil => simp [weight,tiltedMass]
  | cons p t ih =>
    obtain ⟨a,c⟩ := p
    let v := fun l => if a=l then c else 0
    change (∑ l ∈ S, |((v l + weight t l:ℤ):ℚ)| * z^l) ≤ |(c:ℚ)| * z^a + tiltedMass z t
    calc
      _ ≤ ∑ l ∈ S, (|(v l:ℚ)| * z^l + |(weight t l:ℚ)| * z^l) := by
        apply Finset.sum_le_sum
        intro l _
        rw [Int.cast_add,←add_mul]
        exact mul_le_mul_of_nonneg_right (abs_add_le ..) (pow_nonneg hz _)
      _ = (∑ l ∈ S, if a=l then |(c:ℚ)| * z^l else 0) + _ := by
        rw [Finset.sum_add_distrib]; congr 1
        apply Finset.sum_congr rfl; intro l _
        dsimp [v]; split <;> simp
      _ ≤ _ := by rw [Finset.sum_ite_eq]; split <;> linarith [mul_nonneg (abs_nonneg (c:ℚ)) (pow_nonneg hz a)]

theorem weightedRatio {A cut l k : ℕ} (hA : 0<A) (hl : l≤cut) (hc : cut≤A)
    (hk : k≤A) (center : 7*A≤16*k) :
    ratio A l k * (4/3:ℚ)^A ≤ (4/3:ℚ)^l * decay (A-cut) := by
  by_cases beyond : l<k
  · simp [ratio,Nat.choose_eq_zero_of_lt beyond,decay]; positivity
  have hla := hl.trans hc
  have bound := (factorProduct_bounds (Nat.sub_le A k) (show A-l≤A-k by omega)).2
  rw [factorProduct_eq,desc_ratio,←ratio_eq A l k hla hk] at bound
  have q : ((A-k:ℕ):ℚ)/A ≤ 9/16 := by
    apply (div_le_iff₀ (by exact_mod_cast hA)).mpr
    have : (16:ℚ)*((A-k:ℕ):ℚ) ≤ 9*(A:ℚ) := by exact_mod_cast (show 16*(A-k)≤9*A by omega)
    linarith
  have g := bound.trans (pow_le_pow_left₀
    (div_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)) q _)
  apply (mul_le_mul_of_nonneg_right g (by positivity)).trans
  have split : (4/3:ℚ)^A=(4/3:ℚ)^(A-l)*(4/3:ℚ)^l := by rw [←pow_add,Nat.sub_add_cancel hla]
  rw [split,←mul_assoc,←mul_pow]
  have p : (9/16:ℚ)*(4/3)=3/4 := by norm_num
  rw [p,mul_comm]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  exact (pow_le_pow_of_le_one (by norm_num) (by norm_num) (show A-cut≤A-l by omega)).trans (decay_sound _)

def weightedError (w : ℕ → ℕ) (n : ℕ) (L : List ℕ) (A cut : ℕ) : ℚ :=
  tiltedBound w n L * ((2*A+1:ℕ):ℚ) * decay (A-cut)

theorem weightedError_sound (w : ℕ → ℕ) (n : ℕ) (L : List ℕ)
    (hn : n≠0) (nd : L.Nodup) (valid : ∀ s∈L,s∣n) {A cut k : ℕ} (cap : pairUpper w n L=A)
    (hA : 0<A) (hc : cut≤A) (hk : k≤A) (center : 7*A≤16*k) :
    |∑ l ∈ omitted w n L cut,(weight (peeledTerms w n L) l:ℚ)*(slope l k*ratio A l k)| ≤
      weightedError w n L A cut := by
  let t := peeledTerms w n L
  let lo := omitted w n L cut
  let M : ℚ := ((2*A+1:ℕ):ℚ)
  let z : ℚ := 4/3
  have positive : 0 < z^A := by dsimp [z]; positivity
  have hM : 0≤M := Nat.cast_nonneg _
  have hdec : 0≤decay (A-cut) := by unfold decay; positivity
  have mass := (sum_tilted_weight z (by norm_num [z]) t lo).trans (tiltedBound_sound w n L hn nd valid)
  rw [cap] at mass
  have scaled (l : ℕ) (mem : l∈lo) :
      |(weight t l:ℚ)*(slope l k*ratio A l k)| * z^A ≤
        (|(weight t l:ℚ)| * z^l) * (M*decay (A-cut)) := by
    have lcut := (Finset.mem_filter.mp mem).2
    have low := weightedRatio hA lcut hc hk center
    have smax : |slope l k| ≤ M := by
      rw [abs_le]; dsimp [slope,M]; push_cast
      constructor <;> linarith only [show (l:ℚ)≤A by exact_mod_cast lcut.trans hc,
        show (k:ℚ)≤A by exact_mod_cast hk,Nat.cast_nonneg (α:=ℚ) l,Nat.cast_nonneg (α:=ℚ) k]
    rw [abs_mul,abs_mul,abs_of_nonneg (ratio_nonnegative ..)]
    have scale := mul_le_mul smax low (mul_nonneg (ratio_nonnegative ..) positive.le) hM
    have fin := mul_le_mul_of_nonneg_left scale (abs_nonneg (weight t l:ℚ))
    dsimp [z] at *
    linarith only [fin]
  apply le_of_mul_le_mul_right (a:=z^A) _ positive
  calc
    _ ≤ (∑ l ∈ lo, |(weight t l:ℚ)*(slope l k*ratio A l k)|)*z^A :=
      mul_le_mul_of_nonneg_right (Finset.abs_sum_le_sum_abs ..) positive.le
    _ ≤ (∑ l ∈ lo, |(weight t l:ℚ)| * z^l)*(M*decay (A-cut)) := by
      rw [Finset.sum_mul,Finset.sum_mul]; exact Finset.sum_le_sum scaled
    _ ≤ _ := by
      have h := mul_le_mul_of_nonneg_right mass (mul_nonneg hM hdec)
      dsimp only [weightedError,z,M] at *
      linarith only [h]
end Rather.FiniteVerifier
namespace Rather.FiniteVerifier
open Finset

/-- Rounding the cumulative product holds denominators at 64 bits even for
hundreds of complementary pairs. The exact dyadic factors are nonnegative. -/
def upperProduct : List ℚ → ℚ
  | [] => 1
  | x::xs => roundUp (x*upperProduct xs)

theorem upperProduct_sound (xs : List ℚ) (nn : ∀ x∈xs,0≤x) : xs.prod ≤ upperProduct xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    have xnn := nn x (by simp)
    have tail : ∀ v∈xs,0≤v := fun v hv => nn v (by simp [hv])
    have lower := mul_le_mul_of_nonneg_left (ih tail) xnn
    have pos : 0<dyadicScale := by norm_num [dyadicScale]
    apply lower.trans
    change x*upperProduct xs ≤ roundUp (x*upperProduct xs)
    unfold roundUp
    apply (le_div_iff₀ pos).mpr
    simpa only [mul_comm _ dyadicScale] using Int.le_ceil (dyadicScale*(x*upperProduct xs))

private theorem normalizedFiber_nn (w : ℕ → ℕ) (n : ℕ) (L : List ℕ) (x : ℕ) :
    0≤normalizedFiber w n L x := by
  have h := normalizedFiber_bound w n L x
  have nonneg := (by norm_num : (0:ℚ) ≤ 1).trans (fiberCost_ge_one (4/3) (by norm_num) w n L x)
  exact nonneg_of_mul_nonneg_left (nonneg.trans h) (by positivity)

def roundedTiltedBound (w : ℕ → ℕ) (n : ℕ) (L : List ℕ) : ℚ :=
  upperProduct (((L.map (pairKey n)).dedup).map (normalizedFiber w n L))

theorem roundedTiltedBound_sound (w : ℕ → ℕ) (n : ℕ) (L : List ℕ) :
    tiltedBound w n L ≤ roundedTiltedBound w n L := by
  let K := (L.map (pairKey n)).dedup
  have eq : K.toFinset = pairClasses n L := by ext s; simp [K,pairClasses]
  rw [tiltedBound,←eq,List.prod_toFinset _ (List.nodup_dedup _)]
  apply upperProduct_sound
  intro x hx
  obtain ⟨k,_,rfl⟩ := List.mem_map.mp hx
  exact normalizedFiber_nn ..

def roundedWeightedError (w : ℕ → ℕ) (n : ℕ) (L : List ℕ) (A cut : ℕ) : ℚ :=
  roundedTiltedBound w n L * ((2*A+1:ℕ):ℚ) * decay (A-cut)

theorem weightedError_le_rounded (w : ℕ → ℕ) (n : ℕ) (L : List ℕ) (A cut : ℕ) :
    weightedError w n L A cut ≤ roundedWeightedError w n L A cut :=
  mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_right (roundedTiltedBound_sound w n L) (Nat.cast_nonneg _))
    (by unfold decay; positivity)

end Rather.FiniteVerifier
