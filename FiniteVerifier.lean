import BinomialCertificate
import CompressedPolynomial
import Mathlib.Tactic.NormNum
import Mathlib.Data.Rat.Floor

namespace Rather.FiniteVerifier
open Finset

/-- Ratio of a single binomial basis coefficient to the maximal row. -/
def ratio (A l k : ℕ) : ℚ := (l.choose k : ℚ) / A.choose k

theorem ratio_eq (A l k : ℕ) (hl : l ≤ A) (hk : k ≤ A) :
    ratio A l k = ((A-k).choose (A-l) : ℚ) / A.choose (A-l) := by
  by_cases h : k ≤ l
  · apply (div_eq_div_iff (by exact_mod_cast (Nat.choose_pos hk).ne')
      (by exact_mod_cast (Nat.choose_pos (Nat.sub_le A l)).ne')).mpr
    exact_mod_cast Rather.ratioCross A l k hl h
  · have z := Nat.choose_eq_zero_of_lt (show l < k by omega)
    have z' := Nat.choose_eq_zero_of_lt (show A-k < A-l by omega)
    simp [ratio,z,z']

theorem ratio_antitone {A l a b : ℕ} (hl : l ≤ A) (hab : a ≤ b) (hb : b ≤ A) :
    ratio A l b ≤ ratio A l a := by
  rw [ratio_eq A l b hl hb, ratio_eq A l a hl (hab.trans hb)]
  apply div_le_div_of_nonneg_right _ (by positivity)
  exact_mod_cast Nat.choose_le_choose (A-l) (show A-b ≤ A-a by omega)

theorem ratio_nonnegative (A l k : ℕ) : 0 ≤ ratio A l k := by exact div_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)

/-- Compute the exact ratio with only min(k,A-l) factors rather than forming
both complete binomial rows. This identity is used by kernel reduction too. -/
def ratioFast (A l k : ℕ) : ℚ :=
  if l ≤ A ∧ k ≤ A then
    if l < k then 0
    else if k ≤ A-l then (l.descFactorial k : ℚ) / A.descFactorial k
    else ((A-k).descFactorial (A-l) : ℚ) / A.descFactorial (A-l)
  else ratio A l k

theorem desc_ratio (u v k : ℕ) :
    (u.descFactorial k : ℚ)/v.descFactorial k = (u.choose k : ℚ)/v.choose k := by
  rw [Nat.descFactorial_eq_factorial_mul_choose, Nat.descFactorial_eq_factorial_mul_choose]
  push_cast
  exact mul_div_mul_left _ _ (by exact_mod_cast k.factorial_ne_zero)

theorem ratioFast_eq (A l k : ℕ) : ratioFast A l k = ratio A l k := by
  unfold ratioFast
  split
  next h =>
    split
    next h' => simp [ratio,Nat.choose_eq_zero_of_lt h']
    next _ =>
      split
      next _ => exact desc_ratio _ _ _
      next _ => rw [desc_ratio, ratio_eq A l k h.1 h.2]
  next _ => rfl

/-- Product of the short ratio of descending factorials. -/
def factorProduct (u v : ℕ) : ℕ → ℚ
  | 0 => 1
  | t+1 => factorProduct u v t * (((u-t:ℕ):ℚ)/(v-t:ℕ))

theorem factorProduct_eq (u v k : ℕ) : factorProduct u v k =
    (u.descFactorial k : ℚ) / v.descFactorial k := by
  induction k with
  | zero => simp [factorProduct]
  | succ k ih =>
    rw [factorProduct,ih,Nat.descFactorial_succ,Nat.descFactorial_succ]
    push_cast; ring

private theorem factor_antitone {u v i j : ℕ} (hu : u≤v) (hij : i≤j) (hj : j < u) :
    (((u-j:ℕ):ℚ)/(v-j:ℕ)) ≤ (((u-i:ℕ):ℚ)/(v-i:ℕ)) := by
  have hp : (0:ℚ) < (v-j:ℕ) := by exact_mod_cast (show 0 < v-j by omega)
  have hp' : (0:ℚ) < (v-i:ℕ) := by exact_mod_cast (show 0 < v-i by omega)
  apply (div_le_div_iff₀ hp hp').mpr
  simp only [Nat.cast_sub (show j≤u by omega),Nat.cast_sub (show i≤v by omega),
    Nat.cast_sub (show i≤u by omega),Nat.cast_sub (show j≤v by omega)]
  have h1 : (0:ℚ) ≤ (j:ℚ)-i := by exact_mod_cast (show (0:ℤ)≤(j:ℤ)-i by omega)
  have h2 : (0:ℚ) ≤ (v:ℚ)-u := by exact_mod_cast (show (0:ℤ)≤(v:ℤ)-u by omega)
  nlinarith [mul_nonneg h1 h2]

theorem factorProduct_bounds {u v t : ℕ} (hu : u≤v) (ht : t≤u) :
    ((((u-(t-1):ℕ):ℚ)/(v-(t-1):ℕ))^t ≤ factorProduct u v t) ∧
    factorProduct u v t ≤ ((u:ℚ)/v)^t := by
  have aux (k : ℕ) (hk : k≤t) :
      ((((u-(t-1):ℕ):ℚ)/(v-(t-1):ℕ))^k ≤ factorProduct u v k) ∧
      factorProduct u v k ≤ ((u:ℚ)/v)^k := by
    induction k with
    | zero => simp [factorProduct]
    | succ k ih =>
      have low := factor_antitone hu (show k≤t-1 by omega) (show t-1<u by omega)
      have high := factor_antitone hu (Nat.zero_le k) (show k<u by omega)
      simp only [Nat.sub_zero] at high
      rw [pow_succ,pow_succ,factorProduct]
      obtain ⟨lo,hi⟩ := ih (by omega)
      have nn : (0:ℚ) ≤ (((u-(t-1):ℕ):ℚ)/(v-(t-1):ℕ))^k :=
        pow_nonneg (div_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)) _
      constructor
      · exact mul_le_mul lo low (div_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _))
          (nn.trans lo)
      · exact mul_le_mul hi high (div_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _))
          (pow_nonneg (div_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)) _)
  exact aux t le_rfl


def dyadicScale : ℚ := 2^64

def roundDown (x : ℚ) : ℚ := (⌊dyadicScale*x⌋ : ℚ)/dyadicScale
def roundUp (x : ℚ) : ℚ := (⌈dyadicScale*x⌉ : ℚ)/dyadicScale

private theorem scale_pos : 0 < dyadicScale := by norm_num [dyadicScale]

private theorem roundSound (x : ℚ) (hx : 0 ≤ x) :
    0 ≤ roundDown x ∧ roundDown x ≤ x ∧ x ≤ roundUp x := by
  refine ⟨div_nonneg ?_ scale_pos.le, (div_le_iff₀ scale_pos).mpr ?_,
     (le_div_iff₀ scale_pos).mpr ?_⟩
  · exact_mod_cast Int.floor_nonneg.mpr (mul_nonneg scale_pos.le hx)
  · simpa only [mul_comm x dyadicScale] using Int.floor_le (dyadicScale*x)
  · simpa only [mul_comm x dyadicScale] using Int.le_ceil (dyadicScale*x)

/-- Enclose a nonnegative rational power with outward rounding at every
binary step. Intermediate rational sizes do not grow with the exponent. -/
def powerBox (x : ℚ) (e : ℕ) : ℚ × ℚ :=
  if e=0 then (1,1)
  else
    let p := powerBox x (e/2)
    let factor := x^(e%2)
    (roundDown (p.1*p.1*factor),roundUp (p.2*p.2*factor))
termination_by e
decreasing_by omega

theorem powerBox_sound (x : ℚ) (hx : 0 ≤ x) (e : ℕ) :
    0 ≤ (powerBox x e).1 ∧ (powerBox x e).1 ≤ x^e ∧ x^e ≤ (powerBox x e).2 := by
  rw [powerBox]
  split
  next h => simp [h]
  next h =>
    obtain ⟨nn,lo,hi⟩ := powerBox_sound x hx (e/2)
    have pos := pow_nonneg hx (e/2)
    have mulLo := mul_le_mul lo lo nn pos
    have mulHi := mul_le_mul hi hi pos (pos.trans hi)
    have f := pow_nonneg hx (e%2)
    have eq : x^e = x^(e/2)*x^(e/2)*x^(e%2) := by
      rw [← pow_add,← pow_add]
      congr 1; omega
    rw [eq]
    have l := roundSound _ (mul_nonneg (mul_nonneg nn nn) f)
    have u := roundSound _ (mul_nonneg (mul_nonneg (pos.trans hi) (pos.trans hi)) f)
    exact ⟨l.1,l.2.1.trans (mul_le_mul_of_nonneg_right mulLo f),
      (mul_le_mul_of_nonneg_right mulHi f).trans u.2.2⟩
termination_by e
decreasing_by omega

def productBox (u v t : ℕ) : ℚ × ℚ :=
  ((powerBox ((((u-(t-1):ℕ):ℚ)/(v-(t-1):ℕ))) t).1,
   (powerBox ((u:ℚ)/v) t).2)

theorem productBox_sound {u v t : ℕ} (hu : u≤v) (ht : t≤u) :
    (productBox u v t).1 ≤ factorProduct u v t ∧ factorProduct u v t ≤ (productBox u v t).2 := by
  obtain ⟨lo,hi⟩ := factorProduct_bounds hu ht
  exact ⟨(powerBox_sound _ (div_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)) t).2.1.trans lo,
    hi.trans (powerBox_sound _ (div_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)) t).2.2⟩

def coarseRatioBox (A l k : ℕ) : ℚ × ℚ :=
  if l ≤ A ∧ k ≤ l ∧ 128 < min k (A-l) then
    if k ≤ A-l then productBox l A k
    else productBox (A-k) A (A-l)
  else (ratioFast A l k, ratioFast A l k)

theorem coarseRatioBox_sound (A l k : ℕ) :
    (coarseRatioBox A l k).1 ≤ ratio A l k ∧ ratio A l k ≤ (coarseRatioBox A l k).2 := by
  unfold coarseRatioBox
  split
  next h =>
    split
    next _ =>
      have e := productBox_sound h.1 h.2.1
      rw [factorProduct_eq,desc_ratio] at e
      exact e
    next _ =>
      have e := productBox_sound (Nat.sub_le A k) (show A-l ≤ A-k by omega)
      rw [factorProduct_eq,desc_ratio] at e
      rw [ratio_eq A l k h.1 (h.2.1.trans h.1)]
      exact e
  next _ => simp [ratioFast_eq]


theorem ratio_geometric {A l k t : ℕ} (hA : 0<A) (hl : l≤A) (hk : k≤l)
    (center : A≤4*k) (blocks : 3*t≤A-l) : ratio A l k ≤ (1/2:ℚ)^t := by
  have bound := (factorProduct_bounds (Nat.sub_le A k) (show A-l≤A-k by omega)).2
  rw [factorProduct_eq,desc_ratio] at bound
  rw [ratio_eq A l k hl (hk.trans hl)]
  apply bound.trans
  have q : ((A-k:ℕ):ℚ)/A ≤ 3/4 := by
    apply (div_le_iff₀ (by exact_mod_cast hA)).mpr
    have h : 4*(A-k)≤3*A := by omega
    have hh : (4:ℚ)*((A-k:ℕ):ℚ) ≤ 3*(A:ℚ) := by exact_mod_cast h
    linarith
  have q0 : (0:ℚ) ≤ ((A-k:ℕ):ℚ)/A := div_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)
  calc
    _ ≤ (3/4:ℚ)^(A-l) := pow_le_pow_left₀ q0 q _
    _ ≤ (3/4:ℚ)^(3*t) := pow_le_pow_of_le_one (by norm_num) (by norm_num) blocks
    _ ≤ _ := by rw [pow_mul]; exact pow_le_pow_left₀ (by norm_num) (by norm_num) _

/-- Large discarded tails can require more accuracy than the 64-bit endpoint
arithmetic. At ranks at least A/4, three missing vertices give one binary digit. -/
def ratioBox (A l k : ℕ) : ℚ × ℚ :=
  if 0<A ∧ k≤l ∧ l≤A ∧ A≤4*k ∧ 384≤A-l then (0,(1/2:ℚ)^min 4096 ((A-l)/3))
  else coarseRatioBox A l k

theorem ratioBox_sound (A l k : ℕ) :
    (ratioBox A l k).1 ≤ ratio A l k ∧ ratio A l k ≤ (ratioBox A l k).2 := by
  unfold ratioBox
  split
  · rename_i h
    exact ⟨ratio_nonnegative ..,ratio_geometric h.1 h.2.2.1 h.2.1 h.2.2.2.1 (by omega)⟩
  · exact coarseRatioBox_sound ..

def lower (c x y : ℚ) := min (c*x) (c*y)
def upper (c x y : ℚ) := max (c*x) (c*y)

theorem scale_box {x y z c : ℚ} (h : x ≤ z) (h' : z ≤ y) :
    lower c x y ≤ c*z ∧ c*z ≤ upper c x y := by
  rcases le_total 0 c with hc|hc
  · exact ⟨(min_le_left ..).trans (mul_le_mul_of_nonneg_left h hc),
           (mul_le_mul_of_nonneg_left h' hc).trans (le_max_right ..)⟩
  · exact ⟨(min_le_right ..).trans (mul_le_mul_of_nonpos_left h' hc),
           (mul_le_mul_of_nonpos_left h hc).trans (le_max_left ..)⟩

def slope (l k : ℕ) : ℚ := (l:ℚ) - 2*k - 1

def termBox (A l a b : ℕ) (c : ℤ) : ℚ × ℚ :=
  let lo := lower (slope l b) (ratioBox A l b).1 (ratioBox A l a).2
  let hi := upper (slope l a) (ratioBox A l b).1 (ratioBox A l a).2
  (lower c lo hi, upper c lo hi)

theorem termBox_sound {A l a b k : ℕ} (c : ℤ) (hl : l ≤ A)
    (ha : a ≤ k) (hk : k ≤ b) (hb : b ≤ A) :
    (termBox A l a b c).1 ≤ c * (slope l k * ratio A l k) ∧
    c * (slope l k * ratio A l k) ≤ (termBox A l a b c).2 := by
  have bot := (ratioBox_sound A l b).1.trans (ratio_antitone hl hk hb)
  have top := (ratio_antitone hl ha (hk.trans hb)).trans (ratioBox_sound A l a).2
  have left := (scale_box (c:=slope l b) bot top).1
  have right := (scale_box (c:=slope l a) bot top).2
  have s1 : slope l b ≤ slope l k := by unfold slope; gcongr
  have s2 : slope l k ≤ slope l a := by unfold slope; gcongr
  simp only [termBox]
  exact scale_box (left.trans (mul_le_mul_of_nonneg_right s1 (ratio_nonnegative ..)))
    ((mul_le_mul_of_nonneg_right s2 (ratio_nonnegative ..)).trans right)

def bounds (A : ℕ) (s : Finset ℕ) (c : ℕ → ℤ) (a b : ℕ) : ℚ × ℚ :=
  (∑ l ∈ s, (termBox A l a b (c l)).1,
   ∑ l ∈ s, (termBox A l a b (c l)).2)

theorem normSlope (A k : ℕ) (s : Finset ℕ) (c : ℕ → ℤ) :
    (∑ l ∈ s, (c l : ℚ) * (slope l k * ratio A l k)) =
    ((k:ℚ)+1) * ((Rather.coeff s c (k+1) : ℚ) - Rather.coeff s c k) / A.choose k := by
  have h : (((k:ℚ)+1) * ((Rather.coeff s c (k+1):ℚ)-Rather.coeff s c k)) =
      ∑ l ∈ s, (c l : ℚ) * (((l:ℚ)-2*k-1)*l.choose k) := by
    exact_mod_cast Rather.coeffSlope s c k
  rw [h, div_eq_mul_inv, Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro l _
  unfold slope ratio
  ring

theorem bounds_sound {A a b k : ℕ} (s : Finset ℕ) (c : ℕ → ℤ)
    (degrees : ∀ l ∈ s, l ≤ A) (ha : a ≤ k) (hk : k ≤ b) (hb : b < A) :
    (0 ≤ (bounds A s c a b).1 → Rather.coeff s c k ≤ Rather.coeff s c (k+1)) ∧
    ((bounds A s c a b).2 ≤ 0 → Rather.coeff s c (k+1) ≤ Rather.coeff s c k) := by
  have lo := Finset.sum_le_sum (s:=s) (fun l hl =>
    (termBox_sound (c l) (degrees l hl) ha hk hb.le).1)
  have hi := Finset.sum_le_sum (s:=s) (fun l hl =>
    (termBox_sound (c l) (degrees l hl) ha hk hb.le).2)
  rw [normSlope] at lo hi
  have den : (0:ℚ) < A.choose k := by exact_mod_cast Nat.choose_pos (hk.trans hb.le)
  have pos : (0:ℚ) < k+1 := by positivity
  constructor
  · intro h
    have h' := (le_div_iff₀ den).mp (h.trans lo)
    rw [zero_mul] at h'
    have := (mul_nonneg_iff_of_pos_left pos).mp h'
    exact_mod_cast sub_nonneg.mp this
  · intro h
    have h' := (div_le_iff₀ den).mp (hi.trans h)
    rw [zero_mul] at h'
    have : ((Rather.coeff s c (k+1) : ℚ) - Rather.coeff s c k) ≤ 0 := by nlinarith [mul_pos pos (show 0 < (1:ℚ) by decide)]
    exact_mod_cast sub_nonpos.mp this





/-- A run list gives successive exclusive right endpoints. The last endpoint
must equal the prescribed end; overlapping or missing intervals are rejected. -/
def cover (up : Bool) (A : ℕ) (s : Finset ℕ) (c : ℕ → ℤ) (stop : ℕ) :
    ℕ → List ℕ → Bool
  | start, [] => decide (start = stop)
  | start, endpt::tail =>
    decide (start < endpt ∧ endpt ≤ stop) &&
      (if up then decide (0 ≤ (bounds A s c start (endpt-1)).1)
       else decide ((bounds A s c start (endpt-1)).2 ≤ 0)) &&
      cover up A s c stop endpt tail

theorem cover_sound (up : Bool) {A start stop : ℕ} (s : Finset ℕ) (c : ℕ → ℤ)
    (degrees : ∀ l ∈ s, l ≤ A) (hst : stop ≤ A) (runs : List ℕ)
    (h : cover up A s c stop start runs = true) {k : ℕ} (hs : start ≤ k) (hk : k < stop) :
    if up then Rather.coeff s c k ≤ Rather.coeff s c (k+1)
    else Rather.coeff s c (k+1) ≤ Rather.coeff s c k := by
  induction runs generalizing start with
  | nil => simp [cover] at h; omega
  | cons e es ih =>
    simp only [cover, Bool.and_eq_true, decide_eq_true_eq] at h
    by_cases he : k < e
    · have slopes := bounds_sound s c degrees hs (show k ≤ e-1 by omega)
        (show e-1<A by obtain ⟨⟨hh,_⟩,_⟩ := h; omega)
      cases up with
      | false => exact slopes.2 (of_decide_eq_true h.1.2)
      | true => exact slopes.1 (of_decide_eq_true h.1.2)
    · exact ih h.2 (by omega)

structure RunCertificate where
  /-- A single unconstrained step can lie between the increasing and decreasing parts. -/
  pivot : ℕ
  before : List ℕ
  after : List ℕ
deriving Repr

def accept (A : ℕ) (s : Finset ℕ) (c : ℕ → ℤ) (cert : RunCertificate) : Bool :=
  decide (cert.pivot ≤ A ∧ ∀ l ∈ s, l ≤ A) &&
    cover true A s c cert.pivot 0 cert.before &&
    cover false A s c A (min (cert.pivot+1) A) cert.after

theorem accept_sound {A : ℕ} (s : Finset ℕ) (c : ℕ → ℤ) (cert : RunCertificate)
    (h : accept A s c cert = true) {i j : ℕ} (ij : i < j) (hj : j < A)
    (drop : Rather.coeff s c (i+1) < Rather.coeff s c i) :
    Rather.coeff s c (j+1) ≤ Rather.coeff s c j := by
  simp only [accept, Bool.and_eq_true, decide_eq_true_eq] at h
  obtain ⟨⟨⟨hp,hd⟩,hup⟩,hdn⟩ := h
  have ip : cert.pivot ≤ i := by
    by_contra! bad
    have up := cover_sound true s c hd hp cert.before hup (Nat.zero_le i) bad
    simp at up
    omega
  exact cover_sound false s c hd le_rfl cert.after hdn (by omega) hj

/-- A polynomial identity plus an accepted interval certificate entails the
paper's literal zero-divisor graph predicate (including its trailing zeros). -/
theorem accept_graph (n A : ℕ) (s : Finset ℕ) (c : ℕ → ℤ) (cert : RunCertificate)
    (h : accept A s c cert = true)

    (bridge : ∀ k, (ZeroDivisors.coefficient n k : ℤ) = Rather.coeff s c k) :
    ZeroDivisors.Unimodal (ZeroDivisors.coefficients n) := by
  have zeroAbove {k : ℕ} (hk : A < k) : ZeroDivisors.coefficient n k = 0 := by
    have h' := h
    simp only [accept,Bool.and_eq_true,decide_eq_true_eq] at h'
    have eq : Rather.coeff s c k = 0 := Finset.sum_eq_zero (fun l hl => by
      rw [Nat.choose_eq_zero_of_lt (lt_of_le_of_lt (h'.1.1.2 l hl) hk)]; simp)
    exact_mod_cast (bridge k).trans eq
  have entry (k : ℕ) (hk : k ≤ (ZeroDivisors.vertices n).length) :
      (ZeroDivisors.coefficients n)[k]! = ZeroDivisors.coefficient n k := by
    simp [ZeroDivisors.coefficients, Nat.lt_succ_of_le hk]
  intro i j ij di
  have hi := i.isLt
  have hj := j.isLt
  simp [ZeroDivisors.coefficients] at hi hj
  rw [entry i (by omega), entry (i+1) (by omega)] at di
  rw [entry j (by omega), entry (j+1) (by omega)]
  by_cases hjA : j.val < A
  · have drop : Rather.coeff s c (i.val+1) < Rather.coeff s c i.val := by
      rw [← bridge,← bridge]; exact_mod_cast di
    have le := accept_sound s c cert h (show i.val<j.val from ij) hjA drop
    rw [← bridge,← bridge] at le
    exact_mod_cast le
  · rw [zeroAbove (k:=j.val+1) (by omega)]
    exact Nat.zero_le _




open Polynomial

abbrev Terms := List (ℕ × ℤ)

/-- Sparse terms in y=1+x, with repeated degrees allowed. -/
def shift (t : Terms) (w : ℕ) (scale : ℤ) : Terms :=
  t.map fun (l,c) => (l+w,scale*c)

def addTerm (l : ℕ) (c : ℤ) : Terms → Terms
  | [] => if c=0 then [] else [(l,c)]
  | (m,q)::rest =>
    if l=m then (if c+q=0 then rest else (m,c+q)::rest)
    else (m,q)::addTerm l c rest

def collect : Terms → Terms
  | [] => []
  | (l,c)::xs => addTerm l c (collect xs)

def signedTerms (n : ℕ) (L : List ℕ) : Terms :=
  match L with
  | [] => [(0,1)]
  | s::rest =>
    let neighborsDeleted := rest.filter (fun t => decide (¬s*t ∣ n))
    let taken := signedTerms n neighborsDeleted
    let w := if s*s ∣ n then 1 else s.totient
    let factor : ℤ := if s*s ∣ n then s.totient else 1
    collect (signedTerms n rest ++ shift taken w factor ++ shift taken 0 (-factor))
termination_by L.length
decreasing_by all_goals simp_wf; all_goals first | omega | simpa using List.length_filter_le (fun t => !decide (s*t.val ∣ n)) rest.attach

noncomputable def poly : Terms → Polynomial ℤ
  | [] => 0
  | (l,c)::tail => C c * (1+X)^l + poly tail

private theorem poly_addTerm (l : ℕ) (c : ℤ) (t : Terms) :
    poly (addTerm l c t) = C c*(1+X)^l + poly t := by
  induction t with
  | nil => by_cases h : c=0 <;> simp [addTerm,h,poly]
  | cons p t ih =>
    obtain ⟨m,q⟩ := p
    by_cases hm : l=m
    · subst m; by_cases hz : c+q=0
      · have hq : q= -c := by omega
        simp [addTerm,poly,hq]
      · simp [addTerm,poly,hz,add_mul,add_assoc]
    · simp only [addTerm,if_neg hm,poly,ih]; ring

private theorem poly_collect (t : Terms) : poly (collect t) = poly t := by
  induction t with
  | nil => rfl
  | cons p t ih => obtain ⟨l,c⟩ := p; simp [collect,poly_addTerm,poly,ih]

private theorem poly_append (t u : Terms) : poly (t++u) = poly t + poly u := by
  induction t with
  | nil => simp [poly]
  | cons p t ih => obtain ⟨l,c⟩ := p; simp [poly,ih,add_assoc]

private theorem poly_shift (t : Terms) (w : ℕ) (q : ℤ) :
    poly (shift t w q) = C q * (1+X)^w * poly t := by
  induction t with
  | nil => simp [poly,shift]
  | cons p t ih =>
    obtain ⟨l,c⟩ := p
    change C (q*c) * (1+X)^(l+w) + poly (shift t w q) = _
    rw [ih, pow_add, map_mul]; simp only [poly]; ring

theorem signedTerms_sound (n : ℕ) (L : List ℕ) :
    poly (signedTerms n L) = ZeroDivisors.orderRec n X L := by
  cases eq : L with
  | nil => simp [signedTerms,poly,ZeroDivisors.orderRec]
  | cons s rest =>
    subst L
    rw [signedTerms.eq_2, ZeroDivisors.orderRec.eq_2]
    simp only [poly_collect,poly_append,poly_shift,signedTerms_sound n rest,
      signedTerms_sound n (rest.filter (fun t => decide (¬s*t ∣ n)))]
    split_ifs <;> simp <;> ring
termination_by L.length
decreasing_by all_goals subst_vars; all_goals simp_wf <;> exact List.length_filter_le _ _

def degrees (t : Terms) : Finset ℕ := (t.map Prod.fst).toFinset

def weight : Terms → ℕ → ℤ
  | [], _ => 0
  | (l,c)::tail,k => (if l=k then c else 0) + weight tail k

private theorem weight_out {t : Terms} {l : ℕ} (h : l ∉ degrees t) : weight t l = 0 := by
  induction t with
  | nil => rfl
  | cons p t ih =>
    obtain ⟨a,c⟩ := p
    simp [degrees] at h
    simp [weight,Ne.symm h.1,ih (by simpa [degrees] using h.2)]

theorem poly_coeff (t : Terms) (k : ℕ) :
    (poly t).coeff k = Rather.coeff (degrees t) (weight t) k := by
  induction t with
  | nil => simp [poly,degrees,Rather.coeff]
  | cons p t ih =>
    obtain ⟨a,c⟩ := p
    have ins : degrees ((a,c)::t) = insert a (degrees t) := by simp [degrees]
    simp only [poly,coeff_add,coeff_C_mul,coeff_one_add_X_pow,ih]
    unfold Rather.coeff
    rw [ins]
    simp only [weight,add_mul,Finset.sum_add_distrib,ite_mul,zero_mul]
    rw [Finset.sum_ite_eq]
    simp only [Finset.mem_insert_self,if_true]
    by_cases ha : a ∈ degrees t
    · rw [Finset.insert_eq_of_mem ha]
    · rw [Finset.sum_insert ha,weight_out ha,zero_mul,zero_add]

def graphAccept (n A : ℕ) (cert : RunCertificate) : Bool :=
  let t := signedTerms n (ZeroDivisors.properOrders n)
  accept A (degrees t) (weight t) cert

theorem graphAccept_sound {n A : ℕ} (hn : 0 < n) (cert : RunCertificate)
    (h : graphAccept n A cert = true) : ZeroDivisors.Unimodal (ZeroDivisors.coefficients n) := by
  apply accept_graph n A _ _ cert h
  intro k
  rw [← ZeroDivisors.orderRec_coeff n k hn, ← signedTerms_sound, poly_coeff]

end Rather.FiniteVerifier
namespace Rather.FiniteVerifier

/-- Kernel replay of a sparse polynomial certificate for the actual graph. -/
theorem twelve_via_interval_certificate :
    ZeroDivisors.Unimodal (ZeroDivisors.coefficients 12) := by
  apply graphAccept_sound (A:=4) (by decide) ⟨2,[1,2],[4]⟩
  decide +kernel

/-- Construct singleton runs as a fallback when broader rational endpoints are
too coarse. The pivot itself needs no sign proof. -/
def singletonCertificate (A m : ℕ) : RunCertificate :=
  ⟨m,List.range' 1 m,List.range' (m+2) (A-(m+1))⟩

set_option maxHeartbeats 8000000 in
theorem thirty_via_interval_certificate :
    ZeroDivisors.Unimodal (ZeroDivisors.coefficients 30) := by
  apply graphAccept_sound (A:=16) (by decide) ⟨8,[3,7,8],[16]⟩
  decide +kernel


set_option maxHeartbeats 20000000 in
theorem sixty_via_interval_certificate :
    ZeroDivisors.Unimodal (ZeroDivisors.coefficients 60) := by
  apply graphAccept_sound (A:=32) (by decide) ⟨16,[2,6,13,16],[32]⟩
  decide +kernel


set_option maxHeartbeats 30000000 in
theorem twoHundredTen_via_interval_certificate :
    ZeroDivisors.Unimodal (ZeroDivisors.coefficients 210) := by
  apply graphAccept_sound (A:=136) (by decide) ⟨68,[2,6,25,64,68],[136]⟩
  decide +kernel



/-- A large endpoint comparison exercising the rounded binary-power branch.
This check avoids forming either binomial coefficient. -/
theorem million_endpoint :
    ratio 1000000 999000 400000 ≤ 1/(2^64 : ℚ) := by
  apply (ratioBox_sound ..).2.trans
  decide +kernel


/-- All omitted degrees <= cut share one binomial-ratio certificate at the
leftmost rank a. The bound uses their total absolute signed coefficients. -/
def discardedError (A cut a : ℕ) (discarded : Finset ℕ) (c : ℕ → ℤ) : ℚ :=
  (∑ l ∈ discarded, |(c l : ℚ)|) * ((2*A+1:ℕ) : ℚ) * (ratioBox A cut a).2

theorem discardedError_sound {A cut a k : ℕ} (discarded : Finset ℕ) (c : ℕ → ℤ)
    (degreeBound : ∀ l ∈ discarded, l ≤ cut) (cutBound : cut ≤ A)
    (ha : a ≤ k) (hk : k ≤ A) :
    |∑ l ∈ discarded, (c l : ℚ) * (slope l k * ratio A l k)| ≤
      discardedError A cut a discarded c := by
  apply (Finset.abs_sum_le_sum_abs ..).trans
  unfold discardedError
  rw [Finset.sum_mul,Finset.sum_mul]
  apply Finset.sum_le_sum
  intro l hl
  have hla := (degreeBound l hl).trans cutBound
  have dr : ratio A l k ≤ ratio A cut k := by
    unfold ratio
    apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg _)
    exact_mod_cast Nat.choose_le_choose k (degreeBound l hl)
  have upperR := dr.trans ((ratio_antitone cutBound ha hk).trans (ratioBox_sound A cut a).2)
  have upperS : |slope l k| ≤ ((2*A+1:ℕ):ℚ) := by
    rw [abs_le]; unfold slope
    push_cast
    constructor <;> linarith only [show (l:ℚ)≤A by exact_mod_cast hla,
      show (k:ℚ)≤A by exact_mod_cast hk,Nat.cast_nonneg (α:=ℚ) l,Nat.cast_nonneg (α:=ℚ) k]
  simp only [abs_mul,abs_of_nonneg (ratio_nonnegative A l k)]
  rw [mul_assoc]
  exact mul_le_mul_of_nonneg_left
    (mul_le_mul upperS upperR (ratio_nonnegative ..) (Nat.cast_nonneg _)) (abs_nonneg _)

/-- A proof rule for an interval after pruning low degrees. Here the input
polynomial itself decomposes into two disjoint support sets. -/
theorem truncated_interval_sound {A a b cut k : ℕ} (hi lo : Finset ℕ) (c : ℕ → ℤ)
    (dis : Disjoint hi lo) (hiDegrees : ∀ l ∈ hi, l ≤ A)
    (loDegrees : ∀ l ∈ lo, l ≤ cut) (cutBound : cut ≤ A)
    (ha : a ≤ k) (hk : k ≤ b) (hb : b < A) :
    (discardedError A cut a lo c ≤ (bounds A hi c a b).1 →
      Rather.coeff (hi ∪ lo) c k ≤ Rather.coeff (hi ∪ lo) c (k+1)) ∧
    ((bounds A hi c a b).2 + discardedError A cut a lo c ≤ 0 →
      Rather.coeff (hi ∪ lo) c (k+1) ≤ Rather.coeff (hi ∪ lo) c k) := by
  let t := fun l => (c l : ℚ)*(slope l k*ratio A l k)
  have lowerRet : (bounds A hi c a b).1 ≤ ∑ l ∈ hi,t l := Finset.sum_le_sum
    (fun l hl => (termBox_sound (c l) (hiDegrees l hl) ha hk hb.le).1)
  have upperRet : ∑ l ∈ hi,t l ≤ (bounds A hi c a b).2 := Finset.sum_le_sum
    (fun l hl => (termBox_sound (c l) (hiDegrees l hl) ha hk hb.le).2)
  have tail : |∑ l ∈ lo,t l| ≤ discardedError A cut a lo c :=
    discardedError_sound lo c loDegrees cutBound ha (hk.trans hb.le)
  have htail := abs_le.mp tail
  have whole : ∑ l ∈ hi ∪ lo, t l = (∑ l ∈ hi, t l) + ∑ l ∈ lo, t l :=
    Finset.sum_union dis
  have slopeEq := normSlope A k (hi∪lo) c
  change (∑ l ∈ hi∪lo,t l) = _ at slopeEq
  have den : (0:ℚ) < A.choose k := by exact_mod_cast Nat.choose_pos (hk.trans hb.le)
  have pos : (0:ℚ) < k+1 := by positivity
  constructor
  · intro h
    have nn : 0 ≤ ∑ l ∈ hi∪lo,t l := by rw [whole]; linarith [htail.1]
    rw [slopeEq] at nn
    have p := (le_div_iff₀ den).mp nn
    rw [zero_mul] at p
    exact_mod_cast sub_nonneg.mp ((mul_nonneg_iff_of_pos_left pos).mp p)
  · intro h
    have np : (∑ l ∈ hi∪lo,t l) ≤ 0 := by rw [whole]; linarith [htail.2]
    rw [slopeEq] at np
    have p := (div_le_iff₀ den).mp np
    rw [zero_mul] at p
    have nn : (Rather.coeff (hi ∪ lo) c (k+1) : ℚ) - Rather.coeff (hi ∪ lo) c k ≤ 0 := by
      nlinarith
    exact_mod_cast sub_nonpos.mp nn

end Rather.FiniteVerifier
namespace Rather.FiniteVerifier

/-- An isolated internally independent class multiplies by a single power of
1+x. Its branch needs one recursive call and no collection of degrees. -/
def peeledTerms (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) : Terms :=
  match L with
  | [] => [(0,1)]
  | s::rest =>
    let F := rest.filter (fun t => decide (¬s*t ∣ n))
    if F=rest ∧ ¬s*s ∣ n then shift (peeledTerms φ n rest) (φ s) 1
    else
      let taken := peeledTerms φ n F
      let w := if s*s ∣ n then 1 else (φ s)
      let q : ℤ := if s*s ∣ n then (φ s) else 1
      collect (peeledTerms φ n rest ++ shift taken w q ++ shift taken 0 (-q))
termination_by L.length
decreasing_by all_goals simp_wf; all_goals first | omega | simpa using List.length_filter_le (fun t => !decide (s*t.val ∣ n)) rest.attach

theorem peeledTerms_sound (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) (hw : ∀ s ∈ L, φ s = s.totient) :
    poly (peeledTerms φ n L) = ZeroDivisors.orderRec n Polynomial.X L := by
  cases hl : L with
  | nil => simp [peeledTerms,poly,ZeroDivisors.orderRec]
  | cons s rest =>
    subst L
    have hs := hw s (by simp)
    have hr : ∀ x ∈ rest, φ x = x.totient := fun x hx => hw x (by simp [hx])
    have hf : ∀ x ∈ rest.filter (fun t => decide (¬s*t ∣ n)), φ x = x.totient :=
      fun x hx => hr x (List.mem_filter.mp hx).1
    rw [peeledTerms.eq_2,ZeroDivisors.orderRec.eq_2]
    dsimp only
    split
    · rename_i h
      rw [h.1,if_neg h.2,poly_shift,peeledTerms_sound φ n rest hr]
      simp [hs]; ring
    · simp only [poly_collect,poly_append,poly_shift,peeledTerms_sound φ n rest hr,
        peeledTerms_sound φ n (rest.filter (fun t => decide (¬s*t ∣ n))) hf]
      split_ifs <;> simp [hs] <;> ring
termination_by L.length
decreasing_by all_goals subst_vars; all_goals simp_wf <;> exact List.length_filter_le _ _
end Rather.FiniteVerifier
namespace Rather.FiniteVerifier

/-- Omit entire recursion branches whose maximal possible degree lies below
the requested threshold. The bound is conservative and needs no optimization oracle. -/
def upperDegree (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) : ℕ :=
  (L.map fun s => if s*s ∣ n then 1 else φ s).sum

def tailTerms (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) (cut : ℕ) : Terms :=
  if upperDegree φ n L < cut then []
  else match L with
  | [] => [(0,1)]
  | s::rest =>
    let F := rest.filter (fun t => decide (¬s*t ∣ n))
    let w := if s*s ∣ n then 1 else φ s
    let q : ℤ := if s*s ∣ n then φ s else 1
    let taken := tailTerms φ n F (cut-w)
    if F=rest ∧ ¬s*s ∣ n then shift taken w 1
    else
      collect (tailTerms φ n rest cut ++ shift taken w q ++
        shift (taken.filter (fun p => decide (cut ≤ p.1))) 0 (-q))
termination_by L.length
decreasing_by all_goals simp_wf; all_goals first | omega | simpa using List.length_filter_le (fun t => !decide (s*t.val ∣ n)) rest.attach

end Rather.FiniteVerifier
namespace Rather.FiniteVerifier
private theorem weight_insert (a k : ℕ) (c : ℤ) (t : Terms) :
    weight (addTerm a c t) k = (if a=k then c else 0) + weight t k := by
  induction t with
  | nil => by_cases h : c=0 <;> simp [addTerm,weight,h]
  | cons p t ih =>
    obtain ⟨b,q⟩ := p
    by_cases h : a=b
    · subst b
      by_cases hz : c+q=0 <;> by_cases hk : a=k <;> simp [addTerm,weight,hz,hk] <;> omega
    · simp only [addTerm,if_neg h,weight,ih]; omega

theorem weight_collect (t : Terms) (k : ℕ) : weight (collect t) k = weight t k := by
  induction t with
  | nil => rfl
  | cons p t ih => obtain ⟨a,c⟩ := p; simp [collect,weight_insert,weight,ih]

theorem weight_append (t u : Terms) (k : ℕ) :
    weight (t++u) k = weight t k + weight u k := by
  induction t with
  | nil => simp [weight]
  | cons p t ih => obtain ⟨a,c⟩ := p; simp [weight,ih,add_assoc]

theorem weight_shift (t : Terms) (a k : ℕ) (c : ℤ) :
    weight (shift t a c) k = if a≤k then c*weight t (k-a) else 0 := by
  induction t with
  | nil => simp [shift,weight]
  | cons p t ih =>
    obtain ⟨b,q⟩ := p
    change (if b+a=k then c*q else 0) + weight (shift t a c) k = _
    rw [ih]; simp only [weight]
    by_cases ha : a≤k
    · by_cases he : b+a=k <;> simp [ha,he,show (b=k-a ↔ b+a=k) from by omega] <;> ring
    · simp [ha,show b+a≠k from by omega]

private theorem weight_filter_cut (t : Terms) (k cut : ℕ) (h : cut≤k) :
    weight (t.filter (fun p => decide (cut≤p.1))) k = weight t k := by
  induction t with
  | nil => rfl
  | cons p t ih =>
    obtain ⟨a,c⟩ := p
    by_cases ha : cut≤a
    · simp [ha,weight,ih]
    · simp [ha,weight,ih,show a≠k from by omega]
end Rather.FiniteVerifier
namespace Rather.FiniteVerifier
private theorem upperDegree_filter (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) (p : ℕ → Bool) :
    upperDegree φ n (L.filter p) ≤ upperDegree φ n L := by
  induction L with
  | nil => rfl
  | cons s t ih =>
    cases h : p s <;> simp [upperDegree] at * <;> simp [h] <;> omega

theorem peeledTerms_zero_above (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) (k : ℕ)
    (above : upperDegree φ n L < k) : weight (peeledTerms φ n L) k = 0 := by
  cases hl : L with
  | nil => simp [hl,upperDegree] at above; simp [peeledTerms,weight,show 0≠k by omega]
  | cons s rest =>
    subst L
    let F := rest.filter (fun t => decide (¬s*t ∣ n))
    let w := if s*s ∣ n then 1 else φ s
    have cap : upperDegree φ n F ≤ upperDegree φ n rest := upperDegree_filter .. 
    change w + upperDegree φ n rest < k at above
    have r := peeledTerms_zero_above φ n rest k (by omega)
    have f := peeledTerms_zero_above φ n F (k-w) (by omega)
    have g := peeledTerms_zero_above φ n F k (by omega)
    rw [peeledTerms.eq_2]
    dsimp only
    split
    · rename_i h
      have hw : w = φ s := if_neg h.2
      have he : F=rest := h.1
      rw [he] at f
      rw [←hw,weight_shift,if_pos (by omega),f,mul_zero]
    · simp only [weight_collect,weight_append,weight_shift]
      change _ + (if w≤k then _ * weight (peeledTerms φ n F) (k-w) else 0) + _ = _
      change weight (peeledTerms φ n rest) k + (if w≤k then _ * weight (peeledTerms φ n F) (k-w) else 0) + (if 0≤k then _ * weight (peeledTerms φ n F) (k-0) else 0) = 0
      simp only [f,g,r,Nat.sub_zero,Nat.zero_le,mul_zero,ite_self,add_zero]
termination_by L.length
decreasing_by all_goals subst_vars; all_goals simp_wf <;> exact List.length_filter_le _ _
end Rather.FiniteVerifier
namespace Rather.FiniteVerifier

/-- Every retained high coefficient is exactly the coefficient of the full
recursion. In particular safe branches can be skipped before their terms exist. -/
theorem tailTerms_exact (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) (cut k : ℕ) (keep : cut≤k) :
    weight (tailTerms φ n L cut) k = weight (peeledTerms φ n L) k := by
  rw [tailTerms.eq_def]
  dsimp only
  split
  · rename_i h
    simp [weight,peeledTerms_zero_above φ n L k (by omega)]
  · cases hl : L with
    | nil => simp [peeledTerms]
    | cons s rest =>
      let F := rest.filter (fun t => decide (¬s*t ∣ n))
      let w := if s*s ∣ n then 1 else φ s
      have r := tailTerms_exact φ n rest cut k keep
      have f := tailTerms_exact φ n F (cut-w) (k-w) (by omega)
      have g := tailTerms_exact φ n F (cut-w) k (by omega)
      rw [peeledTerms.eq_2]
      dsimp only
      split
      · rename_i h
        have he : F=rest := h.1
        have hw : w = φ s := if_neg h.2
        rw [weight_shift,weight_shift]
        change (if w≤k then 1 * weight (tailTerms φ n F (cut-w)) (k-w) else 0) = _
        rw [f,he,hw]
      · rename_i h
        simp only [weight_collect,weight_append,weight_shift,Nat.sub_zero,weight_filter_cut _ _ _ keep]
        dsimp [F,w] at f g
        rw [r,f,g]
termination_by L.length
decreasing_by all_goals subst_vars; all_goals simp_wf <;> exact List.length_filter_le _ _
end Rather.FiniteVerifier
namespace Rather.FiniteVerifier
def mass : Terms → ℕ
  | [] => 0
  | (_,c)::rest => c.natAbs + mass rest

private theorem mass_insert (a : ℕ) (c : ℤ) (t : Terms) :
    mass (addTerm a c t) ≤ c.natAbs + mass t := by
  induction t with
  | nil => by_cases h : c=0 <;> simp [addTerm,mass,h]
  | cons p t ih =>
    obtain ⟨b,q⟩ := p
    by_cases h : a=b
    · subst b; by_cases hz : c+q=0 <;> simp [addTerm,mass,hz] <;>
        have := Int.natAbs_add_le c q <;> omega
    · simp only [addTerm,if_neg h,mass]; omega

private theorem mass_collect (t : Terms) : mass (collect t) ≤ mass t := by
  induction t with
  | nil => rfl
  | cons p t ih =>
    obtain ⟨a,c⟩ := p
    exact (mass_insert a c _).trans (Nat.add_le_add_left ih _)

private theorem mass_append (t u : Terms) : mass (t++u) = mass t + mass u := by
  induction t with
  | nil => simp [mass]
  | cons p t ih => obtain ⟨a,c⟩ := p; simp [mass,ih,add_assoc]

private theorem mass_shift (t : Terms) (a : ℕ) (c : ℤ) :
    mass (shift t a c) = c.natAbs * mass t := by
  induction t with
  | nil => simp [mass,shift]
  | cons p t ih =>
    obtain ⟨b,q⟩ := p
    change (c*q).natAbs + mass (shift t a c) = _
    rw [ih,Int.natAbs_mul]; simp [mass,Nat.mul_add]

/-- Product upper bound for the absolute coefficients. This can be evaluated
without constructing any coefficient, using only the supplied class weights. -/
def massBound (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) : ℕ :=
  (L.map fun s => 1 + 2*(if s*s ∣ n then φ s else 1)).prod

private theorem massBound_filter (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) (p : ℕ → Bool) :
    massBound φ n (L.filter p) ≤ massBound φ n L := by
  induction L with
  | nil => rfl
  | cons s t ih =>
    cases hp : p s
    · simp only [List.filter_cons,hp,Bool.false_eq_true,if_false]
      change _ ≤ (1+2*_)*massBound φ n t
      rw [Nat.add_mul,one_mul]; omega
    · simp only [List.filter_cons,hp,if_true]
      exact Nat.mul_le_mul_left _ ih

theorem peeledTerms_mass (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) :
    mass (peeledTerms φ n L) ≤ massBound φ n L := by
  cases hl : L with
  | nil => simp [peeledTerms,mass,massBound]
  | cons s rest =>
    subst L
    let F := rest.filter (fun t => decide (¬s*t ∣ n))
    let q : ℕ := if s*s ∣ n then φ s else 1
    have r := peeledTerms_mass φ n rest
    have f := (peeledTerms_mass φ n F).trans (massBound_filter φ n rest _)
    change _ ≤ (1+2*q)*massBound φ n rest
    rw [peeledTerms.eq_2]; dsimp only
    split
    · rw [mass_shift]; simp only [Int.natAbs_one,one_mul]; nlinarith
    · apply (mass_collect _).trans
      rw [mass_append,mass_append,mass_shift,mass_shift,Int.natAbs_neg]
      change mass (peeledTerms φ n rest) + _ * mass (peeledTerms φ n F) + _ * mass (peeledTerms φ n F) ≤ _
      have eq : (if s*s ∣ n then (φ s : ℤ) else 1).natAbs = q := by dsimp [q]; split <;> simp
      rw [eq]; have := Nat.mul_le_mul_left q f; nlinarith
termination_by L.length
decreasing_by all_goals subst_vars; all_goals simp_wf <;> exact List.length_filter_le _ _
end Rather.FiniteVerifier
namespace Rather.FiniteVerifier
theorem sum_weight_le_mass (t : Terms) (s : Finset ℕ) :
    ∑ l ∈ s, (weight t l).natAbs ≤ mass t := by
  induction t with
  | nil => simp [weight,mass]
  | cons p t ih =>
    obtain ⟨a,c⟩ := p
    change ∑ l ∈ s, ((if a=l then c else 0) + weight t l).natAbs ≤ c.natAbs + mass t
    calc
      _ ≤ ∑ l ∈ s, ((if a=l then c else 0).natAbs + (weight t l).natAbs) :=
        Finset.sum_le_sum (fun l _ => Int.natAbs_add_le ..)
      _ = (∑ l ∈ s, if a=l then c.natAbs else 0) + ∑ l ∈ s,(weight t l).natAbs := by
        rw [Finset.sum_add_distrib]; congr 1
        apply Finset.sum_congr rfl; intro l _; split <;> simp_all
      _ ≤ _ := by
        rw [Finset.sum_ite_eq]; split <;> omega

theorem discardedError_le_product (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) (A cut a : ℕ)
    (lo : Finset ℕ) :
    discardedError A cut a lo (weight (peeledTerms φ n L)) ≤
      (massBound φ n L : ℚ) * ((2*A+1:ℕ):ℚ) * (ratioBox A cut a).2 := by
  have h := (sum_weight_le_mass (peeledTerms φ n L) lo).trans (peeledTerms_mass φ n L)
  have q : (∑ l ∈ lo, |(weight (peeledTerms φ n L) l : ℚ)|) ≤ (massBound φ n L : ℚ) := by
    have hz : (∑ l ∈ lo, |weight (peeledTerms φ n L) l|) ≤ (massBound φ n L : ℤ) := by
      simpa only [Nat.cast_sum,Int.natCast_natAbs] using (Int.ofNat_le.mpr h)
    exact_mod_cast hz
  unfold discardedError
  exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right q (Nat.cast_nonneg _))
    ((ratio_nonnegative A cut a).trans (ratioBox_sound A cut a).2)
end Rather.FiniteVerifier
namespace Rather.FiniteVerifier
structure TailProvider (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) where
  terms : ℕ → Terms
  exactAbove : ∀ c k, c≤k → weight (terms c) k = weight (peeledTerms φ n L) k

def ordinaryTail (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) : TailProvider φ n L :=
  ⟨tailTerms φ n L,tailTerms_exact φ n L⟩

def retained {φ : ℕ → ℕ} {n : ℕ} {L : List ℕ} (T : TailProvider φ n L) (cut : ℕ) :=
  (degrees (T.terms (cut+1))).filter (fun l => cut<l)
def omitted (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) (cut : ℕ) :=
  (degrees (peeledTerms φ n L)).filter (fun l => l≤cut)

theorem split_poly_coeff {φ : ℕ → ℕ} {n : ℕ} {L : List ℕ} (T : TailProvider φ n L) (cut k : ℕ) :
    (poly (peeledTerms φ n L)).coeff k =
      Rather.coeff (retained T cut ∪ omitted φ n L cut) (weight (peeledTerms φ n L)) k := by
  rw [poly_coeff]
  unfold Rather.coeff
  apply Finset.sum_congr_of_eq_on_inter
  · intro l hd ho
    have ht : cut < l := by
      by_contra! hl
      exact ho (Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨hd,hl⟩))
    have htail : l ∉ degrees (T.terms (cut+1)) := fun h =>
      ho (Finset.mem_union_left _ (Finset.mem_filter.mpr ⟨h,ht⟩))
    rw [← T.exactAbove (cut+1) l ht,weight_out htail,zero_mul]
  · intro l _ h; rw [weight_out h,zero_mul]
  · intros; rfl

/-- Runtime sign budget, using only a small retained list and factored class weights. -/
def tailBounds {φ : ℕ → ℕ} {n : ℕ} {L : List ℕ} (T : TailProvider φ n L) (A cut a b : ℕ) : ℚ × ℚ :=
  let t := T.terms (cut+1)
  let range := bounds A (retained T cut) (weight t) a b
  let error := (massBound φ n L : ℚ)*((2*A+1:ℕ):ℚ)*(ratioBox A cut a).2
  (range.1-error,range.2+error)

theorem tailBounds_sound {φ : ℕ → ℕ} {n : ℕ} {L : List ℕ} (T : TailProvider φ n L) {A cut a b k : ℕ}
    (high : ∀ l ∈ retained T cut, l≤A) (hc : cut≤A)
    (ha : a≤k) (hk : k≤b) (hb : b<A) :
    (0 ≤ (tailBounds T A cut a b).1 →
      (poly (peeledTerms φ n L)).coeff k ≤ (poly (peeledTerms φ n L)).coeff (k+1)) ∧
    ((tailBounds T A cut a b).2 ≤ 0 →
      (poly (peeledTerms φ n L)).coeff (k+1) ≤ (poly (peeledTerms φ n L)).coeff k) := by
  let hi := retained T cut
  let lo := omitted φ n L cut
  have dis : Disjoint hi lo := Finset.disjoint_left.mpr (fun l h j =>
    (Nat.not_lt_of_ge (Finset.mem_filter.mp j).2) (Finset.mem_filter.mp h).2)
  have obs := truncated_interval_sound hi lo (weight (peeledTerms φ n L)) dis high
    (fun _ hl => (Finset.mem_filter.mp hl).2) hc ha hk hb
  have err := discardedError_le_product φ n L A cut a lo
  have eq : bounds A hi (weight (T.terms (cut+1))) a b =
      bounds A hi (weight (peeledTerms φ n L)) a b := by
    unfold bounds
    congr 1 <;> apply Finset.sum_congr rfl <;> intro l hl <;>
      rw [T.exactAbove _ _ (Finset.mem_filter.mp hl).2]
  rw [split_poly_coeff T cut k,split_poly_coeff T cut (k+1)]
  unfold tailBounds
  dsimp only
  change bounds A (retained T cut) _ a b = _ at eq
  rw [eq]
  constructor
  · intro h; apply obs.1; linarith
  · intro h; apply obs.2; linarith
end Rather.FiniteVerifier
namespace Rather.FiniteVerifier

theorem peeled_coeff_zero_above {φ : ℕ → ℕ} {n : ℕ} {L : List ℕ} (T : TailProvider φ n L) {A cut k : ℕ}
    (high : ∀ l ∈ retained T cut, l≤A) (hc : cut≤A) (hk : A<k) :
    (poly (peeledTerms φ n L)).coeff k = 0 := by
  rw [split_poly_coeff T cut k]
  apply Finset.sum_eq_zero
  intro l hl
  have bound : l≤A := (Finset.mem_union.mp hl).elim (high l)
    (fun h => (Finset.mem_filter.mp h).2.trans hc)
  rw [Nat.choose_eq_zero_of_lt (bound.trans_lt hk)]; simp

def testRuns (up : Bool) (box : ℕ → ℕ → ℚ × ℚ) (stop : ℕ) : ℕ → List ℕ → Bool
  | start, [] => decide (start=stop)
  | start, e::rest => decide (start<e ∧ e≤stop) &&
    (if up then decide (0 ≤ (box start (e-1)).1) else decide ((box start (e-1)).2 ≤ 0)) &&
    testRuns up box stop e rest

theorem testRuns_sound (up : Bool) (box : ℕ → ℕ → ℚ × ℚ) (P : ℕ → Prop) (stop : ℕ)
    (sign : ∀ a b k, a≤k → k≤b → b<stop →
      (if up then 0≤(box a b).1 else (box a b).2≤0) → P k)
    {start : ℕ} (rs : List ℕ) (h : testRuns up box stop start rs = true)
    {k : ℕ} (low : start≤k) (high : k<stop) : P k := by
  induction rs generalizing start with
  | nil => simp [testRuns] at h; omega
  | cons e rs ih =>
    simp only [testRuns,Bool.and_eq_true,decide_eq_true_eq] at h
    obtain ⟨⟨⟨lt,le⟩,ok⟩,rest⟩ := h
    by_cases he : k<e
    · apply sign start (e-1) k low (by omega) (by omega)
      cases up <;> exact of_decide_eq_true ok
    · exact ih rest (by omega)

def tailAccept {φ : ℕ → ℕ} {n : ℕ} {L : List ℕ} (T : TailProvider φ n L) (A cut start : ℕ) (r : RunCertificate) : Bool :=
  decide (cut≤A ∧ start≤r.pivot ∧ r.pivot≤A ∧ ∀ l ∈ retained T cut,l≤A) &&
  testRuns true (tailBounds T A cut) r.pivot start r.before &&
  testRuns false (tailBounds T A cut) A (min (r.pivot+1) A) r.after

theorem tailAccept_steps {φ : ℕ → ℕ} {n : ℕ} {L : List ℕ} (T : TailProvider φ n L) (A cut start : ℕ) (r : RunCertificate)
    (pass : tailAccept T A cut start r = true)
    (P : ℕ → ℕ) (bridge : ∀ k,(P k : ℤ) = (poly (peeledTerms φ n L)).coeff k)
    (initial : ∀ k<start, P k ≤ P (k+1)) :
    ∀ i j : ℕ, i<j → P (i+1)<P i → P (j+1)≤P j := by
  simp only [tailAccept,Bool.and_eq_true,decide_eq_true_eq] at pass
  obtain ⟨⟨⟨hc,hstart,hA,high⟩,rise⟩,fall⟩ := pass
  intro i j ij drop
  by_cases hj : A≤j
  · have hz := (bridge (j+1)).trans (peeled_coeff_zero_above T high hc (by omega))
    have : P (j+1)=0 := by exact_mod_cast hz
    omega
  have early : start ≤ i := by by_contra! h; exact (Nat.not_lt_of_ge (initial i h)) drop
  by_cases hp : i<r.pivot
  · have z := testRuns_sound true _ (fun k => (poly (peeledTerms φ n L)).coeff k ≤
        (poly (peeledTerms φ n L)).coeff (k+1)) r.pivot
        (fun _ _ _ ha hk hb => (tailBounds_sound T high hc ha hk (hb.trans_le hA)).1)
        r.before rise early hp
    rw [←bridge,←bridge] at z
    exact False.elim ((Nat.not_lt_of_ge (by exact_mod_cast z)) drop)
  · have z := testRuns_sound false _ (fun k => (poly (peeledTerms φ n L)).coeff (k+1) ≤
        (poly (peeledTerms φ n L)).coeff k) A
        (fun _ _ _ ha hk hb => (tailBounds_sound T high hc ha hk hb).2)
        r.after fall (show min (r.pivot+1) A ≤ j by omega) (by omega)
    rw [←bridge,←bridge] at z
    exact_mod_cast z
end Rather.FiniteVerifier
namespace Rather.FiniteVerifier

/-- For a separated leading term, no interval endpoints or central ranks need
be enumerated. The bound on all lower-degree slopes is checked once. -/
def soloAccept {φ : ℕ → ℕ} {n : ℕ} {L : List ℕ} (T : TailProvider φ n L)
    (A cut start : ℕ) : Bool :=
  decide (cut<A ∧ retained T cut = {A} ∧ 1≤weight (T.terms (cut+1)) A ∧
    (massBound φ n L : ℚ)*((2*A+1:ℕ):ℚ)*(ratioBox A cut start).2 ≤ 1)

theorem soloAccept_steps {φ : ℕ → ℕ} {n : ℕ} {L : List ℕ} (T : TailProvider φ n L)
    {A cut start : ℕ} (pass : soloAccept T A cut start = true)
    (P : ℕ → ℕ) (bridge : ∀ k,(P k : ℤ) = (poly (peeledTerms φ n L)).coeff k)
    (initial : ∀ k<start, P k ≤ P (k+1)) :
    ∀ i j : ℕ, i<j → P (i+1)<P i → P (j+1)≤P j := by
  obtain ⟨hc,onlyA,lead,err⟩ := of_decide_eq_true pass
  have high : ∀ l ∈ retained T cut,l≤A := by simp [onlyA]
  rw [T.exactAbove _ _ hc] at lead
  let c := weight (peeledTerms φ n L)
  let lo := omitted φ n L cut
  let space := retained T cut ∪ lo
  have orig (k : ℕ) : (P k : ℤ) = Rather.coeff space c k :=
    (bridge k).trans (split_poly_coeff T cut k)
  have leadQ : (1:ℚ) ≤ c A := by exact_mod_cast lead
  have signs (k : ℕ) (hs : start≤k) (hk : k<A) :
      (2*k+2≤A → P k ≤ P (k+1)) ∧ (A≤2*k → P (k+1)≤P k) := by
    let t := fun l => (c l : ℚ)*(slope l k*ratio A l k)
    have mass := discardedError_sound lo c (fun _ h => (Finset.mem_filter.mp h).2) hc.le hs hk.le
    have e := discardedError_le_product φ n L A cut start lo
    have small : |∑ l ∈ lo,t l| ≤ 1 := mass.trans (e.trans err)
    have splitSum : ∑ l ∈ space,t l = (c A : ℚ)*slope A k + ∑ l ∈ lo,t l := by
      have dis : Disjoint (retained T cut) lo := Finset.disjoint_left.mpr (fun l h j =>
        (Nat.not_lt_of_ge (Finset.mem_filter.mp j).2) (Finset.mem_filter.mp h).2)
      rw [Finset.sum_union dis,onlyA,Finset.sum_singleton]
      simp [t,ratio,(Nat.choose_pos hk.le).ne']
    have eq := normSlope A k space c
    change (∑ l ∈ space,t l) = _ at eq
    rw [splitSum, ←orig, ←orig] at eq
    have denom : (0:ℚ)<A.choose k := by exact_mod_cast Nat.choose_pos hk.le
    have positive : (0:ℚ)<k+1 := by positivity
    have bounds := abs_le.mp small
    constructor
    · intro h
      have sl : 1 ≤ slope A k := by unfold slope; exact_mod_cast (show (1:ℤ) ≤ (A:ℤ)-2*k-1 by omega)
      have main : (1:ℚ) ≤ (c A : ℚ)*slope A k := by nlinarith [mul_nonneg (sub_nonneg.mpr leadQ) (sub_nonneg.mpr sl)]
      have pos : 0 ≤ (((k:ℚ)+1)*((P (k+1):ℚ)-P k)) := by
        have hz := (le_div_iff₀ denom).mp (show 0 ≤ _ from (by linarith [bounds.1] : (0:ℚ)≤(c A:ℚ)*slope A k+∑ l ∈ lo,t l) |>.trans_eq eq)
        simpa using hz
      exact_mod_cast sub_nonneg.mp ((mul_nonneg_iff_of_pos_left positive).mp pos)
    · intro h
      have sl : slope A k ≤ -1 := by unfold slope; exact_mod_cast (show (A:ℤ)-2*k-1≤ -1 by omega)
      have main : (c A : ℚ)*slope A k ≤ -1 := by nlinarith [mul_nonneg (sub_nonneg.mpr leadQ) (sub_nonneg.mpr sl)]
      have nonpos : (((k:ℚ)+1)*((P (k+1):ℚ)-P k)) ≤ 0 := by
        have hz := (div_le_iff₀ denom).mp (eq.symm.trans_le (show (c A:ℚ)*slope A k+∑ l ∈ lo,t l ≤ 0 by linarith [bounds.2]))
        simpa using hz
      have hs : (P (k+1):ℚ)-P k ≤ 0 := by by_contra! z; exact (not_lt_of_ge nonpos) (mul_pos positive z)
      exact_mod_cast sub_nonpos.mp hs
  intro i j ij drop
  by_cases hA : A≤j
  · have h := (bridge (j+1)).trans (peeled_coeff_zero_above T high hc.le (by omega))
    have z : P (j+1)=0 := by exact_mod_cast h
    omega
  have hs : start ≤ i := by by_contra! h; exact (Nat.not_lt_of_ge (initial i h)) drop
  by_cases hr : 2*i+2≤A
  · exact False.elim ((Nat.not_lt_of_ge ((signs i hs (by omega)).1 hr)) drop)
  · exact (signs j (by omega) (by omega)).2 (by omega)
end Rather.FiniteVerifier
