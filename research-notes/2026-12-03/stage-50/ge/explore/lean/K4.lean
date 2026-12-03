import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
namespace K4
@[reducible] def Shape : Nat → Type
  | 0 => Nat
  | n+1 => Shape n × Shape n
@[reducible] def Wide : Nat → Type
  | 0 => Nat
  | n+1 => Wide n × Wide n × Wide n

def plus : (n : Nat) → Shape n → Shape n → Shape n
  | 0,a,b => Nat.add a b
  | n+1,a,b => (plus n a.1 b.1,plus n a.2 b.2)
def addW : (n : Nat) → Wide n → Wide n → Wide n
  | 0,a,b => Nat.add a b
  | n+1,a,b => (addW n a.1 b.1,addW n a.2.1 b.2.1,addW n a.2.2 b.2.2)
def con : (n : Nat) → Shape n → Shape n → Wide n
  | 0,a,b => Nat.mul a b
  | n+1,a,b => (con n a.1 b.1,addW n (con n a.1 b.2) (con n a.2 b.1),con n a.2 b.2)
def constW : (n : Nat) → Nat → Wide n
  | 0,a => a
  | n+1,a => (constW n a,constW n 0,constW n 0)
def below : (n : Nat) → Wide n → Wide n → Bool
  | 0,a,b => decide ((a : Nat) ≤ b)
  | n+1,a,b => below n a.1 b.1 && below n a.2.1 b.2.1 && below n a.2.2 b.2.2
def ev (x : Nat → ℝ) : (n : Nat) → Shape n → ℝ
  | 0,a => ((a : Nat) : ℝ)
  | n+1,a => ev x n a.1 + x n * ev x n a.2
def evW (x : Nat → ℝ) : (n : Nat) → Wide n → ℝ
  | 0,a => ((a : Nat) : ℝ)
  | n+1,a => evW x n a.1 + x n * evW x n a.2.1 + x n ^ 2 * evW x n a.2.2

theorem ev_plus (x) (n) (a b : Shape n) :
    ev x n (plus n a b) = ev x n a + ev x n b := by
  induction n with
  | zero => simp [ev,plus]
  | succ n ih => simp only [plus,ev,ih]; ring

theorem ev_addW (x) (n) (a b : Wide n) :
    evW x n (addW n a b) = evW x n a + evW x n b := by
  induction n with
  | zero => simp [evW,addW]
  | succ n ih => simp only [addW,evW,ih]; ring

theorem ev_con (x) (n) (a b : Shape n) :
    evW x n (con n a b) = ev x n a * ev x n b := by
  induction n with
  | zero => simp [evW,ev,con]
  | succ n ih => simp only [con,evW,ev,ev_addW,ih]; ring

theorem ev_const (x) (n a) : evW x n (constW n a) = a := by
  induction n generalizing a with
  | zero => rfl
  | succ n ih => simp [constW,evW,ih]

theorem ev_below (x : Nat → ℝ) (hx : ∀ i, 0 ≤ x i) (n) (a b : Wide n)
    (h : below n a b = true) : evW x n a ≤ evW x n b := by
  induction n with
  | zero => simpa [below,evW] using h
  | succ n ih =>
    simp only [below,Bool.and_eq_true] at h
    exact add_le_add (add_le_add (ih _ _ h.1.1) (mul_le_mul_of_nonneg_left (ih _ _ h.1.2) (hx n)))
             (mul_le_mul_of_nonneg_left (ih _ _ h.2) (sq_nonneg _))




/-- The four base-three digits choose the three local matchings. -/
def digit (s i : Nat) : Nat := (s / 3^i) % 3

/-- A port is zero at a terminal and 1,2,3 at ascending neighboring vertex labels. -/
def trace (s : Nat) : Nat → Nat → Nat → Nat × Nat
  | 0,_,_ => (4,0)
  | fuel+1,v,p =>
    let q := Nat.xor p (digit s v + 1)
    if q = 0 then (v,1) else
      let u := if q-1 < v then q-1 else q
      let incoming := if v < u then v+1 else v
      let r := trace s fuel u incoming
      (r.1,r.2+1)

/-- A third circuit would leave fewer than eight pairs on the two traced paths. -/
def actualRoutes (j : Nat) : List Nat := (List.range 81).filter fun s =>
  let r := trace s 8 0 0
  let t := trace s 8 (if r.1 = 1 then 2 else 1) 0
  decide (r.1 = j+1 ∧ r.1 < 4 ∧ t.1 < 4 ∧ r.2+t.2 = 8)

def zeroS : (n : Nat) → Shape n
  | 0 => 0
  | n+1 => (zeroS n,zeroS n)
def weight (d s : Nat) : (n : Nat) → Shape n
  | 0 => 1
  | n+1 =>
    let p := weight d s n
    (p,if digit d n = digit s n then p else zeroS n)
def sumS (d : Nat) (ss : List Nat) : Shape 4 :=
  ss.foldr (fun s p => plus 4 (weight d s 4) p) (zeroS 4)

theorem ev_zero (x) (n) : ev x n (zeroS n) = 0 := by
  induction n with
  | zero => simp [zeroS,ev]
  | succ n ih => simp [zeroS,ev,ih]

theorem ev_weight (x) (d s n : Nat) :
    ev x n (weight d s n) = ∏ i ∈ Finset.range n, (if digit d i = digit s i then 1+x i else 1) := by
  induction n with
  | zero => simp [weight,ev]
  | succ n ih =>
    rw [Finset.prod_range_succ]
    by_cases h : digit d n = digit s n <;> (simp [weight,ev,h,ih,ev_zero]; try ring)

theorem ev_sum (x) (d) (ss : List Nat) :
    ev x 4 (sumS d ss) = (ss.map fun s => ∏ i ∈ Finset.range 4,
      (if digit d i = digit s i then 1+x i else 1)).sum := by
  induction ss with
  | nil => simp [sumS,ev_zero]
  | cons s ss ih =>
    change ev x 4 (plus 4 (weight d s 4) (sumS d ss)) = _
    simp [ev_plus,ev_weight,ih]

def cert (a b c : Shape 4) : Bool :=
  let l := addW 4 (constW 4 484) (con 4 a b)
  let r := con 4 c c
  below 4 l (addW 4 r (con 4 a c)) || below 4 l (addW 4 r (con 4 b c))

theorem sound (x) (hx : ∀ i, 0 ≤ x i) (a b c : Shape 4) (h : cert a b c = true) :
    484 + ev x 4 a * ev x 4 b ≤ ev x 4 c * ev x 4 c + max (ev x 4 a * ev x 4 c) (ev x 4 b * ev x 4 c) := by
  simp only [cert,Bool.or_eq_true] at h
  rcases h with h|h
  · have t := ev_below x hx _ _ _ h
    simp only [ev_addW,ev_const,ev_con,Nat.cast_ofNat] at t
    exact t.trans (add_le_add_right (le_max_left _ _) _)
  · have t := ev_below x hx _ _ _ h
    simp only [ev_addW,ev_const,ev_con,Nat.cast_ofNat] at t
    exact t.trans (add_le_add_right (le_max_right _ _) _)

set_option maxRecDepth 100000
set_option maxHeartbeats 0

def fastRoutes : Nat → List Nat
  | 0 => [3, 6, 9, 16, 18, 22, 27, 32, 37, 38, 45, 49, 54, 62, 63, 71, 73, 74, 75, 77, 78, 79]
  | 1 => [4, 7, 10, 15, 19, 21, 28, 31, 33, 35, 43, 44, 47, 50, 51, 52, 55, 57, 59, 61, 65, 69]
  | 2 => [5, 8, 11, 12, 13, 17, 20, 23, 24, 25, 29, 30, 40, 41, 46, 48, 56, 60, 64, 66, 68, 70]
  | _ => []
theorem routes_ok (j : Fin 3) : fastRoutes j = actualRoutes j := by
  fin_cases j <;> rfl

def row (d j : Nat) := sumS d (fastRoutes j)
def ok (d j : Nat) := cert (row d ((j+1)%3)) (row d ((j+2)%3)) (row d j)



theorem all_cases : (List.range 81).all (fun d => (List.range 3).all (ok d)) = true := by rfl

def raw (k : Nat → ℝ) (d j : Nat) : ℝ :=
  ((actualRoutes j).map fun s => ∏ i ∈ Finset.range 4,
    (if digit d i = digit s i then k i else 1)).sum

theorem eval_raw (k : Nat → ℝ) (d : Fin 81) (j : Fin 3) :
    ev (fun i => k i - 1) 4 (row d j) = raw k d j := by
  simp [row,routes_ok j,ev_sum,raw]

/-- Every choice of the 4 local defaults, every real strength >=1, and every choice
    of channel C. A and B denote the remaining two channels in cyclic order. -/
theorem full (k : Nat → ℝ) (hk : ∀ i, 1 ≤ k i) (d : Fin 81) (j : Fin 3) :
    let A := raw k d ((j.val+1)%3)
    let B := raw k d ((j.val+2)%3)
    let C := raw k d j
    484 + A*B ≤ C*C + max (A*C) (B*C) := by
  have hj : ok d j = true := List.all_eq_true.mp
    (List.all_eq_true.mp all_cases _ (List.mem_range.mpr d.isLt)) _ (List.mem_range.mpr j.isLt)
  let j1 : Fin 3 := ⟨(j.val+1)%3,Nat.mod_lt _ (by decide)⟩
  let j2 : Fin 3 := ⟨(j.val+2)%3,Nat.mod_lt _ (by decide)⟩
  have h := sound (fun i => k i-1) (fun i => sub_nonneg.mpr (hk i))
    (row d j1) (row d j2) (row d j) hj
  rwa [eval_raw k d j1,eval_raw k d j2,eval_raw k d j] at h

theorem analytic (t : ℝ) (ht : 0 ≤ t) :
    1-t ≤ Real.exp (-2*t)*(1+t) := by
  let f : ℝ → ℝ := fun u => Real.exp (-2*u)*(1+u) - (1-u)
  have d (u : ℝ) : HasDerivAt f (1-(1+2*u)*Real.exp (-2*u)) u := by
    dsimp [f]
    convert (((((hasDerivAt_id u).const_mul (-2 : ℝ)).exp).mul
      ((hasDerivAt_id u).const_add 1)).sub ((hasDerivAt_id u).const_sub 1)) using 1 <;> first | rfl | (simp only [id_eq]; ring)
  have mono : Monotone f := monotone_of_deriv_nonneg (fun u => (d u).differentiableAt) (by
    intro u
    rw [(d u).deriv]
    have e := Real.add_one_le_exp (2*u)
    have h : (1+2*u)*Real.exp (-2*u) ≤ 1 := by
      rw [show -2*u = -(2*u) by ring, Real.exp_neg, ← div_eq_mul_inv]
      apply (div_le_one (Real.exp_pos _)).2
      linarith
    linarith)
  have h := mono ht
  simpa [f] using h

theorem expOfStrong (A B C : ℝ) (hA : 0 < A) (hC : 0 ≤ C)
    (h : A*B ≤ C*(A+C)) :
    A-C ≤ (A+C)*Real.exp (-2*B/(A+C)) := by
  have hsum : 0 < A+C := by linarith
  have hr : B/(A+C) ≤ C/A := by
    apply (div_le_div_iff₀ hsum hA).2
    linarith
  have he : Real.exp (-2*(C/A)) ≤ Real.exp (-2*B/(A+C)) := by
    apply Real.exp_le_exp.mpr
    rw [mul_div_assoc]
    linarith
  have hp := mul_le_mul_of_nonneg_left (analytic (C/A) (div_nonneg hC hA.le)) hA.le
  calc
    A-C ≤ (A+C)*Real.exp (-2*(C/A)) := by
      field_simp [ne_of_gt hA] at hp ⊢
      nlinarith
    _ ≤ _ := mul_le_mul_of_nonneg_left he hsum.le

theorem raw_pos (k : Nat → ℝ) (hk : ∀ i, 1 ≤ k i) (d : Fin 81) (j : Fin 3) :
    0 < raw k d j := by
  have weight_pos (s : Nat) : 0 < ∏ i ∈ Finset.range 4,
      (if digit d i = digit s i then k i else 1) := by
    apply Finset.prod_pos
    intro i hi
    split <;> linarith [hk i]
  have ne : actualRoutes j ≠ [] := by
    rw [← routes_ok j]
    fin_cases j <;> decide
  unfold raw
  generalize h : actualRoutes j = ll at *
  cases ll with
  | nil => contradiction
  | cons s ss =>
    simp only [List.map_cons,List.sum_cons]
    have hn : 0 ≤ (ss.map fun t => ∏ i ∈ Finset.range 4,
      (if digit d i = digit t i then k i else 1)).sum := by
      clear h ne
      induction ss with
      | nil => simp
      | cons t ts ih => exact add_nonneg (weight_pos t).le ih
    linarith [weight_pos s]

theorem exponential
    (k : Nat → ℝ) (hk : ∀ i, 1 ≤ k i) (d : Fin 81) (j : Fin 3) :
    let a := raw k d ((j.val+1)%3)
    let b := raw k d ((j.val+2)%3)
    let C := raw k d j
    let A := max a b
    let B := min a b
    A-C ≤ (A+C)*Real.exp (-2*B/(A+C)) := by
  let j1 : Fin 3 := ⟨(j.val+1)%3,Nat.mod_lt _ (by decide)⟩
  let j2 : Fin 3 := ⟨(j.val+2)%3,Nat.mod_lt _ (by decide)⟩
  have a := raw_pos k hk d j1
  have b := raw_pos k hk d j2
  have c := raw_pos k hk d j
  have h := full k hk d j
  change 484+raw k d j1*raw k d j2 ≤ raw k d j*raw k d j + max (raw k d j1*raw k d j) (raw k d j2*raw k d j) at h
  change max (raw k d j1) (raw k d j2)-raw k d j ≤ (max (raw k d j1) (raw k d j2)+raw k d j)*Real.exp (-2*min (raw k d j1) (raw k d j2)/(max (raw k d j1) (raw k d j2)+raw k d j))
  rcases le_total (raw k d j1) (raw k d j2) with le|le
  · have e := mul_le_mul_of_nonneg_right le c.le
    simp only [max_eq_right e] at h
    simp only [max_eq_right le, min_eq_left le]
    apply expOfStrong _ _ _ b c.le
    nlinarith
  · have e := mul_le_mul_of_nonneg_right le c.le
    simp only [max_eq_left e] at h
    simp only [max_eq_left le, min_eq_right le]
    apply expOfStrong _ _ _ a c.le
    nlinarith

theorem normalizedOfRaw (A B C : ℝ) (hA : 0 < A) (hB : 0 < B) (hC : 0 < C)
    (h : A-C ≤ (A+C)*Real.exp (-2*B/(A+C))) :
    let β := B/(A+B+C)
    let γ := C/(A+B+C)
    (1-β)/2 * (1-Real.exp (2*β/(β-1))) ≤ γ := by
  dsimp
  have hp : 0 < A+B+C := by linarith
  have hac : 0 < A+C := by linarith
  have hb : B/(A+B+C)-1 = -(A+C)/(A+B+C) := by
    field_simp [hp.ne']
    ring
  have he : 2*(B/(A+B+C))/(B/(A+B+C)-1) = -2*B/(A+C) := by
    rw [hb,← mul_div_assoc,div_div_div_cancel_right₀ hp.ne',div_neg]
    ring
  rw [he]
  generalize hE : Real.exp (-2*B/(A+C)) = E at h ⊢
  field_simp [hp.ne']
  nlinarith
/-- For j chosen as a least channel, beta and gamma are the middle and least
    normalized counts in the original conjecture. In fact the displayed inequality
    holds for every j with beta the lesser of the other two normalized counts. -/
theorem conjecture_K4
    (k : Nat → ℝ) (hk : ∀ i, 1 ≤ k i) (d : Fin 81) (j : Fin 3) :
    let a := raw k d ((j.val+1)%3)
    let b := raw k d ((j.val+2)%3)
    let C := raw k d j
    let A := max a b
    let B := min a b
    let β := B/(A+B+C)
    let γ := C/(A+B+C)
    (1-β)/2 * (1-Real.exp (2*β/(β-1))) ≤ γ := by
  let j1 : Fin 3 := ⟨(j.val+1)%3,Nat.mod_lt _ (by decide)⟩
  let j2 : Fin 3 := ⟨(j.val+2)%3,Nat.mod_lt _ (by decide)⟩
  have h1 := raw_pos k hk d j1
  have h2 := raw_pos k hk d j2
  exact normalizedOfRaw _ _ _ (lt_max_of_lt_left h1) (lt_min h1 h2) (raw_pos k hk d j)
    (exponential k hk d j)

#print axioms full
#print axioms conjecture_K4
end K4

