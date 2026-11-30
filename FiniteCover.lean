import FiniteCoverCore
import RatherCutoff
import SmoothingArithmetic
import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Data.Finset.Sort
import Mathlib.Data.Nat.Sqrt
import Mathlib.Data.Nat.Log
import Mathlib.Tactic

namespace FiniteCover

def factors (n : ℕ) : List Factor :=
  (n.primeFactors.sort).map (fun p => (p,n.factorization p))

theorem factors_value (n : ℕ) (hn : n ≠ 0) : value (factors n) = n := by
  unfold value factors
  simp only [List.map_map]
  rw [← List.prod_toFinset _ (Finset.sort_nodup _ _)]
  simpa [Function.comp_def] using (Nat.prod_primeFactors_pow_factorization hn).symm

theorem factors_sorted (n : ℕ) : ((factors n).map Prod.fst).Pairwise (· < ·) := by
  simpa [factors,List.map_map,Function.comp_def] using n.primeFactors.sortedLT_sort.pairwise

theorem factors_valid (n : ℕ) (t : Factor) (ht : t ∈ factors n) : t.1.Prime ∧ 0<t.2 := by
  obtain ⟨p,hp,rfl⟩ := List.mem_map.mp ht
  have h := Nat.mem_primeFactors.mp (show p ∈ n.primeFactors by simpa using hp)
  exact ⟨h.1,h.1.factorization_pos_of_dvd h.2.2 h.2.1⟩

theorem nextLower_le {b q : ℕ} (lt : b<q) (pq : q.Prime) : nextLower b ≤ q := by
  by_cases small : b<32
  · have tab : ∀ b : Fin 32, nextLower b ≤ 37 ∧ ∀ q : Fin 38, b.val < q.val → q.val.Prime → nextLower b ≤ q.val := by decide
    obtain ⟨le,h⟩ := tab ⟨b,small⟩
    change nextLower b ≤ 37 at le
    by_cases qq : q<38
    · exact h ⟨q,qq⟩ lt pq
    · omega
  · simp [nextLower,small]; omega

theorem nextLower_pos (b : ℕ) (_pos : 0<b) : 0<nextLower b := by
  by_cases small : b<32
  · exact (show ∀ b : Fin 32, 0<nextLower b by decide) ⟨b,small⟩
  · simp [nextLower,small]

theorem shapes_complete (F : List Factor) (E fuel base budget : ℕ)
    (len : F.length ≤ fuel) (lb : ∀ t ∈ F, base ≤ t.1)
    (good : ∀ t ∈ F, 0<t.2 ∧ t.2 ≤ E) (prime : ∀ t ∈ F, t.1.Prime)
    (sorted : (F.map Prod.fst).Pairwise (· < ·))
    (pos : 0 < base) (bound : value F ≤ budget) :
    shape F ∈ shapes E fuel base budget := by
  induction fuel generalizing F base budget with
  | zero => have : F=[] := List.length_eq_zero_iff.mp (by omega); subst F; simp [shape,shapes]
  | succ fuel ih =>
    cases F with
    | nil => simp [shape,shapes]
    | cons t F =>
      have ib := lb t (by simp)
      have eg := good t (by simp)
      have sort := List.pairwise_cons.mp sorted
      have gt (a : Factor) (ha : a ∈ F) : t.1 < a.1 := sort.1 _ (List.mem_map_of_mem ha)
      have pv : 0 < value F := by
        unfold value
        apply List.prod_pos
        intro v hv
        obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hv
        exact pow_pos (by have := gt a ha; omega) _
      have b : base^t.2 * value F ≤ budget :=
        (Nat.mul_le_mul_right _ (Nat.pow_le_pow_left ib _)).trans bound
      have cap : base^t.2 ≤ budget := (Nat.le_mul_of_pos_right _ pv).trans b
      apply List.mem_cons_of_mem
      apply List.mem_flatMap.mpr
      refine ⟨t.2-1,List.mem_range.mpr (by omega),?_⟩
      have eq : t.2-1+1=t.2 := by omega
      simp only [eq,if_pos cap]
      apply List.mem_map.mpr
      refine ⟨shape F,ih F (nextLower base) (budget/base^t.2) (by simpa using len)
        (fun a ha => nextLower_le (by have := gt a ha; omega) (prime a (by simp [ha])))
        (fun a ha => good a (by simp [ha])) (fun a ha => prime a (by simp [ha])) sort.2
        (nextLower_pos _ pos) ((Nat.le_div_iff_mul_le (pow_pos pos _)).mpr (by rwa [Nat.mul_comm])),rfl⟩
end FiniteCover

namespace FiniteCover
private theorem value_bounds (F : List Factor) (hf : ∀ t ∈ F, 2≤t.1 ∧ 0<t.2) :
    2^F.length ≤ value F ∧ ∀ t ∈ F, 2^t.2 ≤ value F := by
  induction F with
  | nil => simp [value]
  | cons a F ih =>
    have h := hf a (by simp)
    obtain ⟨il,ie⟩ := ih (fun t ht => hf t (by simp [ht]))
    have base : 2^a.2 ≤ a.1^a.2 := Nat.pow_le_pow_left h.1 _
    have two : 2 ≤ a.1^a.2 := by
      apply le_trans _ base
      simpa using Nat.pow_le_pow_right (by decide : 0<2) (show 1 ≤ a.2 by omega)
    have vp : 0<value F := (pow_pos (by decide : 0<2) _).trans_le il
    constructor
    · simpa [value,pow_succ',Nat.mul_comm] using Nat.mul_le_mul two il
    · intro t ht
      rcases List.mem_cons.mp ht with rfl | ht
      · exact base.trans (Nat.le_mul_of_pos_right _ vp)
      · exact (ie t ht).trans (Nat.le_mul_of_pos_left _ (show 0<a.1^a.2 by omega))

theorem canonical_shape_covered {n : ℕ} (hn : 0<n) (upper : n<2^34) :
    shape (factors n) ∈ shapes 33 33 2 (2^34-1) := by
  have valid t (ht : t ∈ factors n) := factors_valid n t ht
  have b := value_bounds (factors n) (fun t ht => ⟨(valid t ht).1.two_le,(valid t ht).2⟩)
  rw [factors_value n hn.ne'] at b
  have exp {i : ℕ} (hi : 2^i ≤ n) : i≤33 := by
    by_contra! high
    have pw := Nat.pow_le_pow_right (by decide : 0<2) (show 34 ≤ i by omega)
    omega
  exact shapes_complete _ _ _ _ _ (exp b.1) (fun t ht => (valid t ht).1.two_le)
    (fun t ht => ⟨(valid t ht).2,exp (b.2 t ht)⟩) (fun t ht => (valid t ht).1) (factors_sorted n) (by decide)
    (by rw [factors_value n hn.ne']; omega)

def largePrimeCase (n : ℕ) : Prop :=
  ∃ m p : ℕ, n=m*p ∧ p.Prime ∧ (m=1 ∨ (2≤m ∧ 3*m≤p))

theorem large_prime_cover {n p K U : ℕ} (hn : 0<n) (bound : n≤U) (cut : 3*U≤K^2)
    (prime : p.Prime) (dvd : p ∣ n) (large : K<p) : largePrimeCase n := by
  obtain ⟨m,eq⟩ := dvd
  have ht : 3*n < p*p := by
    have sq := Nat.pow_lt_pow_left large (by decide : 2 ≠ 0)
    nlinarith
  have pos : 0<m := by by_contra! z; simp [Nat.eq_zero_of_le_zero z] at eq; omega
  refine ⟨m,p,by simpa [Nat.mul_comm] using eq,prime,?_⟩
  by_cases one : m=1
  · exact Or.inl one
  · refine Or.inr ⟨by omega,?_⟩
    apply Nat.le_of_mul_le_mul_right (c := p) _ prime.pos
    rw [eq] at ht
    nlinarith

/-- An explicit partial prime assignment. All tests depend on the current acc. -/
def assign (pool : List ℕ) : List ℕ → ℕ → ℕ → List ℕ
  | [], _, budget => if 0<budget then [1] else []
  | e :: es, low, budget =>
    (pool.filter (fun p => low ≤ p ∧ p^e ≤ budget)).flatMap (fun p =>
      (assign pool es (p+1) (budget/p^e)).map (p^e * ·))

theorem assign_complete (pool : List ℕ) (F : List Factor) (lo cap : ℕ)
    (poolmem : ∀ t ∈ F, t.1 ∈ pool) (low : ∀ t ∈ F, lo≤t.1)
    (sorted : (F.map Prod.fst).Pairwise (· < ·))
    (pos : ∀ t ∈ F, 0<t.1) (bound : value F≤cap) :
    value F ∈ assign pool (shape F) lo cap := by
  induction F generalizing lo cap with
  | nil => simp [shape,assign,value,show 0<cap by change 1 ≤ cap at bound; omega]
  | cons t F ih =>
    have rest := List.pairwise_cons.mp sorted
    have gt a (ha : a ∈ F) : t.1<a.1 := rest.1 _ (List.mem_map_of_mem ha)
    have pv : 0 < value F := by
      apply List.prod_pos
      intro x hx
      obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hx
      exact pow_pos (pos a (by simp [ha])) _
    have power := pow_pos (pos t (by simp)) t.2
    have b : t.1^t.2*value F ≤ cap := bound
    have c := (Nat.le_mul_of_pos_right _ pv).trans b
    apply List.mem_flatMap.mpr
    refine ⟨t.1,List.mem_filter.mpr ⟨poolmem t (by simp), by simp [low t (by simp),c]⟩,?_⟩
    apply List.mem_map.mpr
    refine ⟨value F,ih (t.1+1) (cap/t.1^t.2) (fun a ha => poolmem a (by simp [ha]))
      (fun a ha => gt a ha) rest.2 (fun a ha => pos a (by simp [ha]))
      ((Nat.le_div_iff_mul_le power).mpr (by rwa [Nat.mul_comm])),rfl⟩
end FiniteCover

namespace FiniteCover

theorem ceilBits_mono {a b : ℕ} (h : a≤b) : ceilBits a ≤ ceilBits b := by
  unfold ceilBits
  split
  · omega
  · have hb : ¬ b≤1 := by omega
    rw [if_neg hb]
    have mono := Nat.log_mono_right (b:=2) (Nat.sub_le_sub_right h 1)
    simpa only [Nat.log2_eq_log_two,Nat.add_le_add_iff_right] using mono

theorem ceilBits_bound (n : ℕ) : n ≤ 2^(ceilBits n) := by
  unfold ceilBits
  split
  · simpa
  · have h := Nat.lt_log2_self (n:=n-1)
    omega

def CapCovered (p d n : ℕ) :=
  8192 ≤ n ∧ 288*p*(d+3*(ceilBits n)+12)^2 ≤ n ∧ 2304*p^2 ≤ n

theorem capStep_safe {p d n upper : ℕ} (bound : n≤upper) :
    n≤capStep p d upper ∨ CapCovered p d n := by
  by_cases h : n≤capStep p d upper
  · exact Or.inl h
  · right
    have lg := ceilBits_mono bound
    have step : max 8192 (max (288*p*(d+3*(ceilBits upper)+12)^2) (2304*p^2)) < n := by
      unfold capStep at h; omega
    have mono := Nat.mul_le_mul_left (288*p) (Nat.pow_le_pow_left
      (show d+3*(ceilBits n)+12 ≤ d+3*(ceilBits upper)+12 by omega) 2)
    unfold CapCovered
    omega

theorem shapeCap_safe (p d n upper : ℕ) (bound : n≤upper) :
    n≤shapeCap p d upper ∨ CapCovered p d n := by
  suffices ∀ fuel upper, n≤upper → n≤capLoop p d fuel upper ∨ CapCovered p d n from this 64 upper bound
  intro fuel
  induction fuel with
  | zero => intro u b; exact Or.inl b
  | succ fuel ih =>
    intro u b
    rw [capLoop]
    split
    · rcases capStep_safe (p:=p) (d:=d) b with small | cap
      · exact ih _ small
      · exact Or.inr cap
    · exact Or.inl b

def primePool (K : ℕ) := (List.range (K+1)).filter (fun p => decide p.Prime)

theorem canonical_assign_covered {n : ℕ} (hn : 0<n) (upper : n<2^34) :
    largePrimeCase n ∨ n ∈ assign (primePool 227024) (shape (factors n)) 2 (2^34-1) := by
  by_cases bad : ∃ t ∈ factors n, 227024<t.1
  · obtain ⟨t,ht,hp⟩ := bad
    obtain ⟨p,hm,rfl⟩ := List.mem_map.mp ht
    have hd := Nat.mem_primeFactors.mp (show p ∈ n.primeFactors by simpa using hm)
    exact Or.inl (large_prime_cover (U:=2^34-1) hn (by omega) (by decide) hd.1 hd.2.1 hp)
  · right
    suffices h : value (factors n) ∈ assign (primePool 227024) (shape (factors n)) 2 (2^34-1) by simpa [factors_value n hn.ne'] using h
    apply assign_complete
    · intro t ht; simp [primePool,(factors_valid n t ht).1]; by_contra! high; exact bad ⟨t,ht,by omega⟩
    · exact fun t ht => (factors_valid n t ht).1.two_le
    · exact factors_sorted n
    · exact fun t ht => (factors_valid n t ht).1.pos
    · rw [factors_value n hn.ne']; omega
end FiniteCover

namespace FiniteCover

def subtree (pool : List ℕ) : List ℕ → ℕ → ℕ → ℕ → List ℕ
  | [], acc, _, upper => if acc≤upper then [acc] else []
  | e::es, acc, low, upper =>
    (pool.filter (fun p => low≤p ∧ acc*p^e ≤ upper ∧
      ¬ (es=[] ∧ e=1 ∧ 2≤acc ∧ 3*acc≤p))).flatMap
      (fun p => subtree pool es (acc*p^e) (p+1) upper)

private theorem subtree_complete (pool : List ℕ) (F : List Factor) (acc low upper : ℕ)
    (prepos : 0<acc) (mem : ∀ t ∈ F, t.1 ∈ pool)
    (lb : ∀ t ∈ F, low≤t.1) (sort : (F.map Prod.fst).Pairwise (· < ·))
    (prime : ∀ t ∈ F, t.1.Prime) (bound : acc*value F≤upper)
    (ncrt : ¬ largePrimeCase (acc*value F)) :
    acc*value F ∈ subtree pool (shape F) acc low upper := by
  induction F generalizing acc low with
  | nil => simpa [shape,value,subtree] using (show acc≤upper by simpa [value] using bound)
  | cons t F ih =>
    have tailpos : 0<value F := by
      apply List.prod_pos; intro x hx
      obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hx
      exact pow_pos (prime a (by simp [ha])).pos _
    have eq : acc*value (t::F)=acc*t.1^t.2*value F := by simp [value,Nat.mul_assoc]
    have limit := (Nat.le_mul_of_pos_right (acc*t.1^t.2) tailpos).trans (eq ▸ bound)
    have non : ¬ (shape F=[] ∧ t.2=1 ∧ 2≤acc ∧ 3*acc≤t.1) := by
      rintro ⟨h,e,pr,large⟩
      have empty : F=[] := by simpa [shape] using h
      apply ncrt
      exact ⟨acc,t.1,by simp [empty,value,e],prime t (by simp),Or.inr ⟨pr,large⟩⟩
    have s := List.pairwise_cons.mp sort
    apply List.mem_flatMap.mpr
    refine ⟨t.1,List.mem_filter.mpr ⟨mem t (by simp),decide_eq_true ⟨lb t (by simp),limit,non⟩⟩,?_⟩
    rw [eq]
    apply ih (acc*t.1^t.2) (t.1+1) (Nat.mul_pos prepos (pow_pos (prime t (by simp)).pos _))
      (fun a ha => mem a (by simp [ha])) (fun a ha => s.1 _ (List.mem_map_of_mem ha)) s.2
      (fun a ha => prime a (by simp [ha])) (eq ▸ bound) (eq ▸ ncrt)

def shapeBlock (pool : List ℕ) (upper : ℕ) (es : List ℕ) :=
  match es with
  | [] => [1]
  | e::tail => pool.flatMap (fun p =>
      subtree pool tail (p^e) (p+1) (shapeCap p (tauShape es) upper))

def CanonicalCap (n : ℕ) := ∃ t ∈ (factors n).head?, CapCovered t.1 (tauShape (shape (factors n))) n

theorem finite_shape_block_cover {n : ℕ} (hn : 0<n) (upper : n<2^34) :
    largePrimeCase n ∨ CanonicalCap n ∨
    ∃ es ∈ shapes 33 33 2 (2^34-1), n ∈ shapeBlock (primePool 227024) (2^34-1) es := by
  by_cases crt : largePrimeCase n
  · exact Or.inl crt
  right
  have pool t (ht : t ∈ factors n) : t.1 ∈ primePool 227024 := by
    obtain ⟨p,hm,rfl⟩ := List.mem_map.mp ht
    have hd := Nat.mem_primeFactors.mp (show p ∈ n.primeFactors by simpa using hm)
    have small : p≤227024 := by
      by_contra! high
      exact crt (large_prime_cover (U:=2^34-1) hn (by omega) (by decide) hd.1 hd.2.1 high)
    simp [primePool,hd.1,show p<227024+1 by omega]
  have mem := canonical_shape_covered hn upper
  have val := factors_value n hn.ne'
  cases hf : factors n with
  | nil =>
    right; refine ⟨_,mem,?_⟩; rw [hf] at val ⊢; simp [shape,shapeBlock,← val,value]
  | cons t F =>
    have sorted := factors_sorted n
    rw [hf] at sorted val
    have s := List.pairwise_cons.mp sorted
    have prime a (ha : a ∈ t::F) := (factors_valid n a (hf ▸ ha)).1
    rcases shapeCap_safe t.1 (tauShape (shape (t::F))) n (2^34-1) (by omega) with b | cap
    · right; refine ⟨_,mem,?_⟩
      rw [hf]
      apply List.mem_flatMap.mpr
      refine ⟨t.1,pool t (by rw [hf]; simp),?_⟩
      have e : t.1^t.2*value F = n := val
      have ht := subtree_complete (primePool 227024) F (t.1^t.2) (t.1+1) _ (pow_pos (prime t (by simp)).pos _)
        (fun a ha => pool a (by rw [hf]; simp [ha])) (fun a ha => s.1 _ (List.mem_map_of_mem ha))
        s.2 (fun a ha => prime a (by simp [ha])) (e ▸ b) (e ▸ crt)
      rwa [e] at ht
    · left
      unfold CanonicalCap
      rw [hf]
      exact ⟨t,by simp,cap⟩
end FiniteCover

namespace FiniteCover
open ZeroDivisors
theorem canonical_tau (n : ℕ) (hn : n≠0) :
    tauShape (shape (factors n)) = n.divisors.card := by
  simp only [tauShape,shape,factors,List.map_map]
  rw [← List.prod_toFinset _ (Finset.sort_nodup _ _), Nat.card_divisors hn]
  simp [Function.comp_def]

theorem canonical_cap_unimodal (n : ℕ) (hn : 2≤n) (cap : CanonicalCap n) :
    Unimodal (coefficients n) := by
  by_cases small : n.primeFactorsList.length ≤ 2
  · exact at_most_two_unimodal n hn small
  have hp := Nat.minFac_prime (by omega : n≠1)
  have cube := minFac_cube_of_three_factors n (by omega) (by omega)
  obtain ⟨S,hS,hα⟩ := prime_independent_witness n n.minFac hp (Nat.minFac_dvd _) cube
  have actual : S ∈ allGraphSets n (vertices n).toFinset := by
    obtain ⟨sub,ok⟩ := Finset.mem_filter.mp hS
    exact Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr (Finset.mem_powersetCard.mp sub).1,ok⟩
  have card : S.card ≤ graphAlpha n := Finset.le_sup (f := Finset.card) actual
  obtain ⟨t,ht,big,height,square⟩ := cap
  have mem : t ∈ factors n := List.mem_of_mem_head? ht
  obtain ⟨p,hm,rfl⟩ := List.mem_map.mp mem
  have hd := Nat.mem_primeFactors.mp (show p ∈ n.primeFactors by simpa using hm)
  have le := Nat.minFac_le_of_dvd hd.1.two_le hd.2.1
  rw [canonical_tau n (by omega)] at height
  let H := n.divisors.card+3*(ceilBits n)+12
  have hsq : 2304*n.minFac^2 ≤ n := (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left le 2)).trans square
  have lo : 48*n.minFac ≤ n.sqrt := Nat.le_sqrt.mpr (by nlinarith)
  have root : 24*n.sqrt ≤ S.card := by
    apply Nat.le_of_mul_le_mul_left (c:=2*n.minFac) _ (Nat.mul_pos (by decide) hp.pos)
    nlinarith only [Nat.mul_le_mul_right n.sqrt lo, Nat.sqrt_le n,hα]
  have hsmall : 144*H^2 ≤ S.card := by
    apply Nat.le_of_mul_le_mul_left (c:=2*n.minFac) _ (Nat.mul_pos (by decide) hp.pos)
    calc
      _ = 288*n.minFac*H^2 := by ring
      _ ≤ 288*p*H^2 := Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ le)
      _ ≤ n := height
      _ ≤ _ := hα
  apply sufficient n (ceilBits n) H (by omega) (ceilBits_bound n) _ _ (hsmall.trans card) (root.trans card)
  · have h := orders_le_divisors n (by omega)
    unfold H
    omega
  · have log := ceilBits_mono big
    have ev : ceilBits 8192 = 13 := by decide
    rw [ev] at log
    unfold H
    omega
end FiniteCover

namespace FiniteCover
open ZeroDivisors
theorem largePrime_unimodal {n : ℕ} (h : largePrimeCase n) : Unimodal (coefficients n) := by
  obtain ⟨m,p,rfl,prime,one | ⟨small,big⟩⟩ := h
  · simpa [one] using prime_unimodal p prime
  · exact large_prime_unimodal m p small prime big

theorem finite_cover_of_shape_blocks
    (blocks : ∀ es ∈ shapes 33 33 2 (2^34-1), ∀ n ∈ shapeBlock (primePool 227024) (2^34-1) es,
      2≤n → Unimodal (coefficients n)) : Conjecture := by
  intro n hn
  by_cases big : 2^34≤n
  · exact large_modulus_unimodal n big
  rcases finite_shape_block_cover (by omega : 0<n) (by omega) with crt | cap | ⟨es,he,hm⟩
  · exact largePrime_unimodal crt
  · exact canonical_cap_unimodal n hn cap
  · exact blocks es he n hm hn
end FiniteCover

namespace FiniteCover

private theorem scan_complete {α : Type} {x : α} (ok : ℕ → Bool) (emit : ℕ → List ℕ → List α)
    (pool : List ℕ) (ord : pool.Pairwise (·<·)) (p : ℕ) (hp : p ∈ pool)
    (prefixOK : ∀ q ∈ pool, q≤p → ok q=true)
    (found : ∀ ps : List ℕ, ps.Pairwise (·<·) → (∀ q ∈ pool, p<q → q ∈ ps) → x ∈ emit p ps) :
    x ∈ scan ok emit pool := by
  induction pool with
  | nil => simp at hp
  | cons a ps ih =>
    have sort := List.pairwise_cons.mp ord
    rcases List.mem_cons.mp hp with rfl | h
    · rw [scan,if_pos (prefixOK p (by simp) le_rfl)]
      exact List.mem_append_left _ (found ps sort.2 (by intro q hq lt; exact (List.mem_cons.mp hq).resolve_left (by omega)))
    · have lt := sort.1 p h
      rw [scan,if_pos (prefixOK a (by simp) lt.le)]
      apply List.mem_append_right
      apply ih sort.2 h (fun q hq => prefixOK q (by simp [hq]))
      intro qs ss hh
      apply found qs ss
      intro q hq pq
      exact hh q ((List.mem_cons.mp hq).resolve_left (by omega)) pq

private theorem value_floor (F : List Factor) (p : ℕ) (bound : ∀ t ∈ F, p≤t.1) :
    p^(shape F).sum ≤ value F := by
  induction F with
  | nil => simp [value,shape]
  | cons t F ih =>
    simpa [value,shape,pow_add] using Nat.mul_le_mul (Nat.pow_le_pow_left (bound t (by simp)) t.2)
      (ih (fun a ha => bound a (by simp [ha])))

private theorem fastTree_complete {α : Type} (emit : List Factor → ℕ → List α) {x : α} (F rev : List Factor) (pool : List ℕ) (acc upper : ℕ)
    (sortedPool : pool.Pairwise (·<·)) (mem : ∀ t ∈ F, t.1 ∈ pool)
    (sort : (F.map Prod.fst).Pairwise (· < ·)) (prime : ∀ t ∈ F, t.1.Prime)
    (bound : acc*value F≤upper) (ncrt : ¬ largePrimeCase (acc*value F))
    (hx : x ∈ emit (rev.reverse++F) (acc*value F)) :
    x ∈ fastTree emit (shape F) pool rev acc upper := by
  induction F generalizing acc pool rev with
  | nil => simpa [shape,value,fastTree,show acc≤upper by simpa [value] using bound] using hx
  | cons t F ih =>
    have s := List.pairwise_cons.mp sort
    have gt a (h : a ∈ F) := s.1 a.1 (List.mem_map_of_mem h)
    have eq : acc*value (t::F)=acc*t.1^t.2*value F := by simp [value,Nat.mul_assoc]
    have good (q : ℕ) (le : q≤t.1) : acc*q^(t.2+(shape F).sum)≤upper ∧
        ¬ (shape F=[] ∧ t.2=1 ∧ 2≤acc ∧ 3*acc≤q) := by
      constructor
      · have lb := value_floor (t::F) q (fun a ha => by
          rcases List.mem_cons.mp ha with rfl | h
          · exact le
          · exact le.trans (gt a h).le)
        exact (Nat.mul_le_mul_left acc lb).trans bound
      · rintro ⟨h,e,pr,large⟩
        have empty : F=[] := by simpa [shape] using h
        exact ncrt ⟨acc,t.1,by simp [empty,value,e],prime t (by simp),Or.inr ⟨pr,large.trans le⟩⟩
    unfold shape fastTree
    simp only [List.map_cons]
    apply scan_complete _ _ pool sortedPool t.1 (mem t (by simp)) (fun q _ le => decide_eq_true (good q le))
    intro ps ss hh
    exact ih (t::rev) ps (acc*t.1^t.2) ss (fun a ha => hh a.1 (mem a (by simp [ha])) (gt a ha)) s.2
      (fun a ha => prime a (by simp [ha])) (eq ▸ bound) (eq ▸ ncrt)
      (by simpa [List.append_assoc,← eq] using hx)
end FiniteCover

namespace FiniteCover
open ZeroDivisors
theorem canonical_omega (n : ℕ) : (shape (factors n)).sum = n.primeFactorsList.length := by
  simp only [shape,factors,List.map_map]
  rw [← List.sum_toFinset _ (Finset.sort_nodup _ _)]
  simpa [Function.comp_def,ArithmeticFunction.cardFactors_apply,Finsupp.sum] using
    (ArithmeticFunction.cardFactors_eq_sum_factorization (n:=n)).symm

private theorem mark_prime (b j p : ℕ) (a : Array Bool) (hb : 2≤b) (hp : p.Prime) :
    (markRow b j a)[p]? = a[p]? := by
  induction j generalizing a with
  | zero => rfl
  | succ j ih =>
    have ne : b*(j+2) ≠ p := by
      rintro eq
      have dvd : b ∣ p := eq ▸ dvd_mul_right b (j+2)
      rcases (Nat.dvd_prime hp).mp dvd with one | same
      · omega
      · nlinarith
    rw [markRow,ih,Array.getElem?_setIfInBounds_ne ne]

private theorem sieve_prime (K fuel b p : ℕ) (a : Array Bool) (hb : 2≤b) (hp : p.Prime) :
    (sieveRows K fuel b a)[p]? = a[p]? := by
  induction fuel generalizing b a with
  | zero => rfl
  | succ fuel ih =>
    rw [sieveRows]
    split
    · rfl
    · rw [ih (b+1) _ (by omega)]
      split
      · exact mark_prime _ _ _ _ hb hp
      · rfl

theorem mem_sievePool_of_prime {K p : ℕ} (hp : p.Prime) (le : p≤K) : p ∈ sievePool K := by
  simp [sievePool,sieve_prime _ _ 2 p _ (by decide) hp,hp.two_le,show p<K+1 by omega]

private theorem trial_prime (p fuel d : ℕ) (hp : p.Prime) (hd : 2≤d) : trial p fuel d = true := by
  induction fuel generalizing d with
  | zero => rfl
  | succ fuel ih =>
    rw [trial]
    split
    · rfl
    · next h =>
        have ne : p%d≠0 := by
          intro eq
          rcases (Nat.dvd_prime hp).mp (Nat.dvd_of_mod_eq_zero eq) with one | same
          · omega
          · nlinarith
        rw [if_neg ne]
        exact ih _ (by omega)

theorem lazyPrime_mem {p start fuel : ℕ} (hp : p.Prime) (lo : start≤p) (hi : p<start+fuel) :
    p ∈ lazyPrimes fuel start := by
  induction fuel generalizing start with
  | zero => omega
  | succ fuel ih =>
    rw [lazyPrimes]
    split
    · by_cases eq : p=start
      · simp [eq]
      · exact List.mem_cons_of_mem _ (ih (by omega) (by omega))
    · next no =>
        have ne : p≠start := by intro e; subst start; exact no (trial_prime p p 2 hp le_rfl)
        exact ih (by omega) (by omega)

theorem lazyPrime_sorted (fuel start : ℕ) :
    (lazyPrimes fuel start).Pairwise (·<·) ∧ ∀ p ∈ lazyPrimes fuel start, start≤p := by
  induction fuel generalizing start with
  | zero => simp [lazyPrimes]
  | succ fuel ih =>
    have i := ih (start+1)
    rw [lazyPrimes]
    split
    · exact ⟨List.pairwise_cons.mpr ⟨i.2,i.1⟩,fun p h => (List.mem_cons.mp h).elim
        (fun e => e ▸ le_rfl) (fun h => (Nat.le_succ _).trans (i.2 p h))⟩
    · exact ⟨i.1,fun p h => (Nat.le_succ _).trans (i.2 p h)⟩

theorem fast_block_cover_with (primes : List ℕ) (ordered : primes.Pairwise (·<·))
    (includes : ∀ p, p.Prime → p≤227024 → p ∈ primes) (check : List Factor → ℕ → Bool) {n : ℕ} (hn : 2≤n) (below : n<2^34) :
    Unimodal (coefficients n) ∨ check (factors n) n = true ∨
      n ∈ fastBlock (missed check) primes (2^34-1) (shape (factors n)) := by
  by_cases small : n.primeFactorsList.length ≤ 2
  · exact Or.inl (at_most_two_unimodal n hn small)
  by_cases crt : largePrimeCase n
  · exact Or.inl (largePrime_unimodal crt)
  by_cases cap : CanonicalCap n
  · exact Or.inl (canonical_cap_unimodal n hn cap)
  by_cases test : check (factors n) n = true
  · exact Or.inr (Or.inl test)
  right; right
  have pos : 0<n := by omega
  have pool t (ht : t ∈ factors n) : t.1 ∈ primes := by
    obtain ⟨p,hm,rfl⟩ := List.mem_map.mp ht
    have hd := Nat.mem_primeFactors.mp (show p ∈ n.primeFactors by simpa using hm)
    have b : p≤227024 := by
      by_contra! large
      exact crt (large_prime_cover (U:=2^34-1) pos (by omega) (by decide) hd.1 hd.2.1 large)
    exact includes p hd.1 b
  have sorted := factors_sorted n
  have val := factors_value n pos.ne'
  have high : ¬(shape (factors n)).sum ≤ 2 := by rwa [canonical_omega]
  unfold fastBlock
  rw [if_neg high]
  cases hf : factors n with
  | nil => simp [hf,value] at val; omega
  | cons t F =>
    rw [hf] at sorted val test
    have s := List.pairwise_cons.mp sorted
    have gt a (h : a ∈ F) := s.1 a.1 (List.mem_map_of_mem h)
    have ev : t.1^t.2*value F=n := val
    have proper a (ha : a ∈ t::F) := (factors_valid n a (hf ▸ ha)).1
    have ord : primes.Pairwise (·<·) := ordered
    apply scan_complete _ _ _ ord t.1 (pool t (by rw [hf]; simp))
    · intro q _ le
      have lb := value_floor (t::F) q (fun a ha => by
        rcases List.mem_cons.mp ha with rfl | h
        · exact le
        · exact le.trans (gt a h).le)
      exact decide_eq_true (lb.trans (by rw [val]; omega))
    · intro ps ss hh
      have b := shapeCap_safe t.1 (tauShape (shape (t::F))) n (2^34-1) (by omega)
      have nc : ¬CapCovered t.1 (tauShape (shape (t::F))) n := by
        intro c; apply cap; unfold CanonicalCap; rw [hf]; exact ⟨t,by simp,c⟩
      exact fastTree_complete (missed check) F [t] ps _ _ ss
        (fun a ha => hh _ (pool a (by rw [hf]; simp [ha])) (gt a ha)) s.2
        (fun a ha => proper a (by simp [ha])) (ev ▸ b.resolve_right nc) (ev ▸ crt)
        (by simp [missed,ev,test])
end FiniteCover

namespace FiniteCover
open ZeroDivisors
/-- One shape can be bisected or handled by a separate kernel certificate. -/
def checkShape (check : List Factor → ℕ → Bool) (es : List ℕ) :=
  (fastBlock (missed check) (sievePool 227024) (2^34-1) es).isEmpty

theorem conjecture_of_fast_blocks (check : List Factor → ℕ → Bool)
    (sound : ∀ n, 2≤n → check (factors n) n = true → Unimodal (coefficients n))
    (covered : ∀ es ∈ shapes 33 33 2 (2^34-1), checkShape check es = true) : Conjecture := by
  intro n hn
  by_cases large : 2^34≤n
  · exact large_modulus_unimodal n large
  obtain u | ok | fail := fast_block_cover_with (sievePool 227024) (List.pairwise_lt_range.filter _)
    (fun _ hp le => mem_sievePool_of_prime hp le) check hn (by omega)
  · exact u
  · exact sound n hn ok
  · have all := covered _ (canonical_shape_covered (by omega : 0<n) (by omega))
    change List.isEmpty _ = true at all
    simp only [List.isEmpty_iff] at all
    rw [all] at fail
    exact False.elim (List.not_mem_nil fail)
end FiniteCover

namespace FiniteCover
open ZeroDivisors
def kernelCheckShape (check : List Factor → ℕ → Bool) (es : List ℕ) :=
  (fastBlock (missed check) (lazyPrimes 227023 2) (2^34-1) es).isEmpty

theorem conjecture_of_kernel_blocks (check : List Factor → ℕ → Bool)
    (sound : ∀ n, 2≤n → check (factors n) n = true → Unimodal (coefficients n))
    (covered : ∀ es ∈ shapes 33 33 2 (2^34-1), kernelCheckShape check es = true) : Conjecture := by
  intro n hn
  by_cases large : 2^34≤n
  · exact large_modulus_unimodal n large
  obtain u | ok | fail := fast_block_cover_with (lazyPrimes 227023 2) (lazyPrime_sorted _ _).1
    (fun _ hp le => lazyPrime_mem hp hp.two_le (by omega)) check hn (by omega)
  · exact u
  · exact sound n hn ok
  · have all := covered _ (canonical_shape_covered (by omega : 0<n) (by omega))
    change List.isEmpty _ = true at all
    simp only [List.isEmpty_iff] at all
    rw [all] at fail
    exact False.elim (List.not_mem_nil fail)
end FiniteCover

namespace FiniteCover
private theorem scan_empty {α : Type} (ok : ℕ → Bool) (emit : ℕ → List ℕ → List α)
    (pool : List ℕ) (none : ∀ p ps, emit p ps=[]) : scan ok emit pool = [] := by
  induction pool with
  | nil => rfl
  | cons p ps ih => simp [scan,none,ih]

theorem fastTree_empty_of_sound {α : Type} (emit : List Factor → ℕ → List α)
    (es : List ℕ) (rev : List Factor) (pool : List ℕ) (upper acc : ℕ)
    (val : value rev.reverse = acc)
    (empty : ∀ F, shape F = shape rev.reverse ++ es → emit F (value F) = []) :
    fastTree emit es pool rev acc upper = [] := by
  induction es generalizing rev pool acc with
  | nil =>
    rw [fastTree]
    split
    · rw [← val]; exact empty _ (by simp)
    · rfl
  | cons e es ih =>
    rw [fastTree]
    apply scan_empty
    intro p ps
    apply ih
    · simp [value,List.reverse_cons,List.map_append,List.prod_append] at val ⊢
      simp [val]
    · intro F H
      apply empty
      simpa [shape,List.reverse_cons,List.append_assoc] using H

/-- Product and exponent diagnostics hold simultaneously for all native enumeration leaves. -/
theorem fastBlock_empty_of_sound {α : Type} (emit : List Factor → ℕ → List α)
    (es pool : List ℕ) (upper : ℕ)
    (empty : ∀ F, shape F = es → emit F (value F) = []) :
    fastBlock emit pool upper es = [] := by
  unfold fastBlock
  split
  · rfl
  · cases es with
    | nil => rfl
    | cons e es =>
      apply scan_empty
      intro p ps
      apply fastTree_empty_of_sound
      · simp [value]
      · intro F h; exact empty F (by simpa [shape] using h)

theorem all_factor_diagnostics (es pool : List ℕ) (upper : ℕ) :
    fastBlock (missed (fun F n => value F == n && shape F == es)) pool upper es = [] := by
  apply fastBlock_empty_of_sound
  intro F h
  simp [missed,h]
end FiniteCover

namespace FiniteCover
private theorem trial_detect (p t fuel d : ℕ) (lo : d≤t) (hi : t<d+fuel)
    (sq : t*t≤p) (dvd : t ∣ p) : trial p fuel d = false := by
  induction fuel generalizing d with
  | zero => omega
  | succ fuel ih =>
    have le := (Nat.mul_le_mul lo lo).trans sq
    rw [trial,if_neg (by omega)]
    split
    · rfl
    · next non =>
      have ne : d≠t := by intro e; subst t; exact non (Nat.mod_eq_zero_of_dvd dvd)
      exact ih _ (by omega) (by omega)

theorem trial_exact {p : ℕ} (h : 2≤p) : trial p p 2 = true ↔ p.Prime := by
  refine ⟨?_,fun hp => trial_prime p p 2 hp le_rfl⟩
  intro accept
  by_contra composite
  have prime := Nat.minFac_prime (by omega : p≠1)
  have small := Nat.minFac_le (by omega : 0<p)
  have bad := trial_detect p p.minFac p 2 prime.two_le (by omega)
    (by simpa [pow_two] using Nat.minFac_sq_le_self (by omega) composite) (Nat.minFac_dvd _)
  simp [accept] at bad

theorem lazyPrime_exact {p start fuel : ℕ} (floor : 2≤start) :
    p ∈ lazyPrimes fuel start ↔ start≤p ∧ p<start+fuel ∧ p.Prime := by
  refine ⟨?_,fun ⟨lo,hi,prime⟩ => lazyPrime_mem prime lo hi⟩
  induction fuel generalizing start with
  | zero => simp [lazyPrimes]
  | succ fuel ih =>
    rw [lazyPrimes]
    split
    · next ok =>
      intro h
      rcases List.mem_cons.mp h with rfl | h
      · exact ⟨le_rfl,by omega,(trial_exact floor).mp ok⟩
      · obtain ⟨lo,hi,pr⟩ := ih (by omega : 2≤start+1) h
        exact ⟨by omega,by omega,pr⟩
    · intro h; obtain ⟨lo,hi,pr⟩ := ih (by omega : 2≤start+1) h
      exact ⟨by omega,by omega,pr⟩
end FiniteCover
namespace FiniteCover
theorem lazyPrime_eq_primePool (K : ℕ) :
    lazyPrimes (K-1) 2 = primePool K := by
  apply (lazyPrime_sorted (K-1) 2).1.sortedLT.eq_of_mem_iff
    (show (primePool K).SortedLT from (List.pairwise_lt_range.filter _).sortedLT)
  intro p
  rw [lazyPrime_exact (by decide)]
  simp only [primePool,List.mem_filter,List.mem_range,decide_eq_true_eq]
  constructor
  · rintro ⟨lo,hi,pr⟩; exact ⟨by omega,pr⟩
  · rintro ⟨hi,pr⟩; exact ⟨pr.two_le,by have := pr.two_le; omega,pr⟩
end FiniteCover
namespace FiniteCover
open ZeroDivisors
/-- Residual coverage and individual residual certificates can be replayed independently. -/
theorem conjecture_of_residual_blocks (pass : List Factor → ℕ → Bool) (residual : ℕ → Bool)
    (analytic : ∀ n, 2≤n → pass (factors n) n = true → Unimodal (coefficients n))
    (individual : ∀ n, 2≤n → residual n = true → Unimodal (coefficients n))
    (coverage : ∀ es ∈ shapes 33 33 2 (2^34-1),
      kernelCheckShape (fun F n => residual n || pass F n) es = true) : Conjecture := by
  apply conjecture_of_kernel_blocks _ _ coverage
  intro n hn accepted
  change (residual n || pass (factors n) n) = true at accepted
  simp only [Bool.or_eq_true] at accepted
  rcases accepted with separate | direct
  · exact individual n hn separate
  · exact analytic n hn direct
end FiniteCover
