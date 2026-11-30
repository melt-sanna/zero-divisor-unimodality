import Mathlib.Tactic
import Mathlib.NumberTheory.ArithmeticFunction.Misc

namespace CutoffArithmetic

/-- A prime-power divisor-count contribution for any integer base q ≥ 2^k. -/
theorem divisor_factor_bound (q k a : ℕ) (hq : 2^k ≤ q) :
    (a+1)^k ≤ q^a := by
  have hs : a+1 ≤ 2^a := by
    induction a with
    | zero => decide
    | succ a ih => rw [pow_succ]; omega
  calc
    (a+1)^k ≤ (2^a)^k := Nat.pow_le_pow_left hs _
    _ = (2^k)^a := by rw [← pow_mul, ← pow_mul, Nat.mul_comm]
    _ ≤ q^a := Nat.pow_le_pow_left hq _

/-- After exponent eight the successive fifth-power numerator grows by at
most a factor two. -/
theorem fifth_step (a : ℕ) (ha : 8 ≤ a) : (a+2)^5 ≤ 2*(a+1)^5 := by
  obtain ⟨b,rfl⟩ := Nat.exists_eq_add_of_le ha
  simp only [Nat.add_assoc]
  ring_nf
  omega

/-- To prove (a+1)^5/q^a ≤ U/V for every exponent, it suffices to check
the first nine exponents. Cross multiplication keeps the proof integral. -/
theorem small_exponents_suffice (q U V : ℕ) (hq : 2 ≤ q)
    (initial : ∀ a ≤ 8, (a+1)^5*V ≤ U*q^a) :
    ∀ a, (a+1)^5*V ≤ U*q^a := by
  intro a
  induction a with
  | zero => exact initial 0 (by decide)
  | succ a ih =>
    by_cases h : a < 8
    · exact initial _ (by omega)
    · calc
        (a+1+1)^5*V ≤ (2*(a+1)^5)*V := Nat.mul_le_mul_right _ (fifth_step a (by omega))
        _ = 2*((a+1)^5*V) := by ring
        _ ≤ q*(U*q^a) := Nat.mul_le_mul hq ih
        _ = U*q^(a+1) := by ring


/-- Entries are (prime, numerator, denominator). -/
def smallTable : List (ℕ × ℕ × ℕ) :=
  [(2,16807,64),(3,3125,81),(5,243,25),(7,243,49),(11,32,11),
   (13,32,13),(17,32,17),(19,32,19),(23,32,23),(29,32,29),(31,32,31)]

theorem table_bounds (q U V : ℕ) (entry : (q,U,V) ∈ smallTable) (a : ℕ) :
    (a+1)^5*V ≤ U*q^a := by
  have checked : ∀ t ∈ smallTable, 2 ≤ t.1 ∧
      ∀ j : Fin 9, (j.val+1)^5*t.2.2 ≤ t.2.1*t.1^j.val := by decide
  obtain ⟨hq, h⟩ := checked _ entry
  exact small_exponents_suffice q U V hq (fun j hj => h ⟨j,by omega⟩) a

def bandCheck (p C : ℕ) : Prop :=
  let rows := smallTable.filter (fun t => p ≤ t.1)
  (rows.map (fun t => t.2.1)).prod ≤ C^5*(rows.map (fun t => t.2.2)).prod

theorem band_products :
    bandCheck 2 29 ∧ bandCheck 3 10 ∧ bandCheck 5 5 ∧
      bandCheck 11 3 ∧ bandCheck 37 1 := by
  unfold bandCheck
  decide


/-- A rational bound for the exceptional contribution of one prime. -/
def weight (q : ℕ) : ℚ :=
  match q with
  | 2 => 16807/64 | 3 => 3125/81 | 5 => 243/25 | 7 => 243/49
  | 11 => 32/11 | 13 => 32/13 | 17 => 32/17 | 19 => 32/19
  | 23 => 32/23 | 29 => 32/29 | 31 => 32/31 | _ => 1

private theorem weight_one_le (q : ℕ) : 1 ≤ weight q := by
  unfold weight
  split <;> norm_num

private theorem weighted_factor (q a : ℕ) (prime : q.Prime) :
    ((a+1:ℕ):ℚ)^5 ≤ weight q * (q:ℚ)^a := by
  by_cases h : q < 32
  · have rows : ∀ j : Fin 32, j.val.Prime → ∃ t ∈ smallTable,
        t.1 = j.val ∧ weight j.val = (t.2.1:ℚ)/t.2.2 ∧ 0 < t.2.2 := by
      intro j
      fin_cases j <;> norm_num [weight, smallTable]
    obtain ⟨⟨_,U,V⟩, entry, rfl, w, hv⟩ := rows ⟨q,h⟩ prime
    have bd := table_bounds _ U V entry a
    rw [w, div_mul_eq_mul_div, le_div_iff₀ (by exact_mod_cast hv)]
    exact_mod_cast bd
  · have eq : weight q = 1 := by unfold weight; split <;> first | rfl | omega
    rw [eq, one_mul]
    exact_mod_cast divisor_factor_bound q 5 a (by omega)

theorem large_prime_divisor_bound (n k : ℕ) (hn : n ≠ 0)
    (h : ∀ q ∈ n.primeFactors, 2^k ≤ q) : n.divisors.card^k ≤ n := by
  rw [Nat.card_divisors hn, ← Finset.prod_pow]
  exact (Finset.prod_le_prod' (fun q hq => divisor_factor_bound q k _ (h q hq))).trans_eq
    (Nat.prod_primeFactors_pow_factorization hn).symm


def bandSet (p : ℕ) := (Finset.range 32).filter (p ≤ ·)

theorem band_tau (n p C : ℕ) (hn : n ≠ 0) (h : ∀ q ∈ n.primeFactors, p ≤ q)
    (bound : (bandSet p).prod weight ≤ (C:ℚ)^5) :
    n.divisors.card^5 ≤ C^5*n := by
  have localBd := Finset.prod_le_prod (s := n.primeFactors)
    (fun q _ => by positivity : ∀ q ∈ n.primeFactors, 0 ≤ ((n.factorization q + 1 : ℕ):ℚ)^5)
    (fun q hq => weighted_factor q _ (Nat.prime_of_mem_primeFactors hq))
  have eq : n.primeFactors.prod weight =
      (n.primeFactors.filter (· < 32)).prod weight := by
    symm
    apply Finset.prod_subset (Finset.filter_subset _ _)
    intro q hq out
    have h32 : ¬q<32 := by simpa [hq] using out
    unfold weight
    split <;> first | rfl | omega
  have wb : n.primeFactors.prod weight ≤ (C:ℚ)^5 := by
    rw [eq]
    apply LE.le.trans _ bound
    apply Finset.prod_le_prod_of_subset_of_one_le
    · intro q hq
      simp only [Finset.mem_filter] at hq
      exact Finset.mem_filter.mpr ⟨Finset.mem_range.mpr hq.2,h q hq.1⟩
    · intro q _; exact le_trans zero_le_one (weight_one_le q)
    · intro q _ _; exact weight_one_le q
  rw [Finset.prod_mul_distrib, Finset.prod_pow] at localBd
  push_cast at localBd
  have main : (n.divisors.card:ℚ)^5 ≤ (C:ℚ)^5*n := by
    rw [Nat.card_divisors hn]
    push_cast
    apply localBd.trans
    have prodEq : (∏ q ∈ n.primeFactors, (q:ℚ)^n.factorization q) = n := by
      exact_mod_cast (Nat.prod_primeFactors_pow_factorization hn).symm
    rw [prodEq]
    gcongr
  exact_mod_cast main

theorem five_tau_bounds (n : ℕ) (hn : n ≠ 0) :
    ∀ pc ∈ [(2,29),(3,10),(5,5),(11,3),(37,1)], (∀ q ∈ n.primeFactors, pc.1 ≤ q) →
      n.divisors.card^5 ≤ pc.2^5*n := by
  intro pc hpc h
  apply band_tau n _ _ hn h
  simp at hpc
  rcases hpc with rfl|rfl|rfl|rfl|rfl <;> norm_num [bandSet, Finset.prod_filter, Finset.prod_range_succ, weight, Nat.reduceAdd]



/-- Scalar passage from p³ ≤ n and the independent-set size 2pα ≥ n
to the second cutoff inequality, with no real square roots. -/
theorem alpha_square_cutoff (n p α : ℕ) (hn : 2^34 ≤ n)
    (hp : p^3 ≤ n) (ha : n ≤ 2*p*α) : 576*n ≤ α^2 := by
  have hpow : (2304*p^2)^3 ≤ n^3 := calc
    (2304*p^2)^3 = 48^6*(p^3)^2 := by ring
    _ ≤ n*n^2 := by gcongr; exact le_trans (by decide : 48^6 ≤ 2^34) hn
    _ = n^3 := by ring
  have hsmall : 2304*p^2 ≤ n := by
    by_contra! bad
    have : n^3 < (2304*p^2)^3 := by gcongr
    omega
  have hl : n^2 ≤ (2*p*α)^2 := Nat.pow_le_pow_left ha _
  by_contra! bad
  have hlt : (2*p*α)^2 < n^2 := calc
    (2*p*α)^2 = 4*p^2*α^2 := by ring
    _ < 4*p^2*(576*n) := by
      have : p ≠ 0 := by intro e; simp [e] at ha; omega
      gcongr
    _ = (2304*p^2)*n := by ring
    _ ≤ n^2 := by simpa [pow_two] using Nat.mul_le_mul_right n hsmall
  omega


/-- Upper bound for the paper's H (including at powers of two). -/
def height (n : ℕ) := n.divisors.card + 3*(n.log2+1)+12

private theorem dyadic (n k C : ℕ) (hn : 2^34 ≤ n) (hk : 1 ≤ k) (hk' : k ≤ 7)
    (u : Fin k → ℕ) (roots : ∀ r, 2^(35+r.val) ≤ (u r)^k)
    (hd : n.divisors.card^k ≤ C^k*n) :
    ∃ (r : Fin k) (s : ℕ), 1 ≤ s ∧
      height n ≤ (C*u r+3*(35+r.val)+12)*s ∧ 2^(34+r.val)*s^k ≤ n := by
  have hlog := (Nat.le_log2 (by omega : n ≠ 0)).mpr hn
  let t := (n.log2-34)/k
  let r : Fin k := ⟨(n.log2-34)%k, Nat.mod_lt _ hk⟩
  have eqn : n.log2 = 34+r.val+k*t := by
    have := Nat.mod_add_div (n.log2-34) k
    dsimp [r,t]; omega
  let s : ℕ := 2^t
  have lo := Nat.log2_self_le (by omega : n ≠ 0)
  have hi := Nat.lt_log2_self (n := n)
  rw [eqn, pow_add, Nat.mul_comm k t, pow_mul] at lo
  have e : n.log2+1 = (35+r.val)+t*k := by rw [eqn, Nat.mul_comm k]; omega
  rw [e,pow_add,pow_mul] at hi
  have d : n.divisors.card ≤ C*u r*s := by
    by_contra! bad
    have less : (C*u r*s)^k < n.divisors.card^k := by gcongr
    have bound : C^k*n ≤ (C*u r*s)^k := by
      simp only [mul_pow]
      exact Nat.mul_le_mul_left _ (hi.le.trans (Nat.mul_le_mul_right _ (roots r))) |>.trans_eq (by ring)
    omega
  have grow : t+1 ≤ s := by
    change t+1 ≤ 2^t
    induction t with
    | zero => decide
    | succ t ih => rw [pow_succ]; omega
  refine ⟨r,s,Nat.one_le_two_pow,?_,lo⟩
  unfold height
  rw [eqn]
  have kt : k*t ≤ 7*t := Nat.mul_le_mul_right _ hk'
  have lin : (3*(35+r.val)+12)*(t+1) ≤ (3*(35+r.val)+12)*s := Nat.mul_le_mul_left _ grow
  nlinarith [Nat.zero_le (r.val*t)]

private def root5 (r : Fin 5) : ℕ := [128,148,169,195,223][r.val]!
private def root7 (r : Fin 7) : ℕ := [32,36,40,44,48,53,58][r.val]!

theorem small_band_height (n α p P C : ℕ) (hn : 2^34 ≤ n) (hp : p ≤ P)
    (ha : n ≤ 2*p*α) (hd : n.divisors.card^5 ≤ C^5*n)
    (band : (P,C) ∈ [(2,29),(3,10),(7,5),(31,3),(127,1)]) :
    144*(height n)^2 ≤ α := by
  obtain ⟨r,s,hs,hH,lo⟩ := dyadic n 5 C hn (by decide) (by decide) root5 (by decide) hd
  have finite : ∀ pc ∈ [(2,29),(3,10),(7,5),(31,3),(127,1)], ∀ z : Fin 5,
      288*pc.1*(pc.2*root5 z+3*(35+z.val)+12)^2 ≤ 2^(34+z.val) := by decide
  have b := finite (P,C) band r
  have aux : 288*P*(height n)^2 ≤ n := calc
    _ ≤ 288*P*((C*root5 r+3*(35+r.val)+12)*s)^2 := by gcongr
    _ = (288*P*(C*root5 r+3*(35+r.val)+12)^2)*s^2 := by ring
    _ ≤ 2^(34+r.val)*s^5 := Nat.mul_le_mul b (Nat.pow_le_pow_right hs (by decide))
    _ ≤ _ := lo
  by_contra! bad
  have hpos : 0 < p := by by_contra! h; have e : p=0 := Nat.eq_zero_of_le_zero h; rw [e] at ha; omega
  nlinarith [Nat.mul_lt_mul_of_pos_left bad hpos, Nat.mul_le_mul_right ((height n)^2) hp]


theorem large_band_height (n α p : ℕ) (hn : 2^34 ≤ n) (hp : p^3 ≤ n)
    (ha : n ≤ 2*p*α) (hd : n.divisors.card^7 ≤ n) : 144*(height n)^2 ≤ α := by
  obtain ⟨r,s,hs,hH,lo⟩ := dyadic n 7 1 hn (by decide) (by decide) root7 (by decide) (by simpa)
  simp only [one_mul] at hH
  have finite : ∀ z : Fin 7, (288*(root7 z+3*(35+z.val)+12)^2)^3 ≤ (2^(34+z.val))^2 := by decide
  have target : (288*(height n)^2)^3 ≤ n^2 := calc
    _ ≤ (288*((root7 r+3*(35+r.val)+12)*s)^2)^3 := by gcongr
    _ = (288*(root7 r+3*(35+r.val)+12)^2)^3*s^6 := by ring
    _ ≤ (2^(34+r.val))^2*s^14 := Nat.mul_le_mul (finite r) (Nat.pow_le_pow_right hs (by decide))
    _ = (2^(34+r.val)*s^7)^2 := by ring
    _ ≤ _ := Nat.pow_le_pow_left lo _
  by_contra! bad
  have pp : 0 < p := by by_contra! h; have e : p=0 := Nat.eq_zero_of_le_zero h; rw [e] at ha; omega
  have contra : n^3 < n^3 := calc
    _ ≤ (2*p*α)^3 := Nat.pow_le_pow_left ha _
    _ < (p*(288*(height n)^2))^3 := by
      apply Nat.pow_lt_pow_left _ (by decide)
      nlinarith [Nat.mul_lt_mul_of_pos_left bad pp]
    _ = p^3*(288*(height n)^2)^3 := by ring
    _ ≤ n*n^2 := Nat.mul_le_mul hp target
    _ = _ := by ring
  omega


/-- Full arithmetic implication for any prime p no larger than the prime
factors of n, in particular its least prime divisor. -/
theorem scalar_cutoff (n α p : ℕ) (hn : 2^34 ≤ n) (prime : p.Prime)
    (least : ∀ q ∈ n.primeFactors, p ≤ q) (hp : p^3 ≤ n) (ha : n ≤ 2*p*α) :
    50 ≤ height n ∧ 144*(height n)^2 ≤ α ∧ 576*n ≤ α^2 := by
  have logBd := (Nat.le_log2 (by omega : n ≠ 0)).mpr hn
  refine ⟨by unfold height; omega, ?_, alpha_square_cutoff n p α hn hp ha⟩
  by_cases hi : 128 ≤ p
  · exact large_band_height n α p hn hp ha (large_prime_divisor_bound n 7 (by omega)
      (fun q hq => hi.trans (least q hq)))
  · let bands : List (ℕ × ℕ × ℕ) := [(2,2,29),(3,3,10),(5,7,5),(11,31,3),(37,127,1)]
    have cover : ∀ z : Fin 128, z.val.Prime →
        ∃ t ∈ bands, t.1 ≤ z.val ∧ z.val ≤ t.2.1 := by decide
    obtain ⟨⟨a,P,C⟩,mem,lower,upper⟩ := cover ⟨p,by omega⟩ prime
    have valid : ∀ t ∈ bands, (t.1,t.2.2) ∈ [(2,29),(3,10),(5,5),(11,3),(37,1)] ∧
        (t.2.1,t.2.2) ∈ [(2,29),(3,10),(7,5),(31,3),(127,1)] := by decide
    obtain ⟨first,last⟩ := valid _ mem
    apply small_band_height n α p P C hn upper ha _ last
    exact five_tau_bounds n (by omega) _ first (fun q hq => lower.trans (least q hq))

end CutoffArithmetic
