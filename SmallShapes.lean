import CompressedPolynomial
import BinomialCertificate
import Mathlib.Data.Nat.Factors

namespace Rather

theorem choose_gain (a h k : ℕ) :
    a.choose (k+1) + h*a.choose k ≤ (a+h).choose (k+1) := by
  induction h with
  | zero => simp
  | succ h ih =>
    have step := Nat.choose_le_choose k (show a≤a+h by omega)
    rw [show a+(h+1)=a+h+1 by omega,Nat.choose_succ_succ,Nat.succ_mul]
    simp only [Nat.succ_eq_add_one] at *
    omega

theorem small_row_loss (a k : ℕ) (ha : a ≤ 2*(k+1)) :
    (((2*(k+1)-a)+1)*(a.choose (k+1))) ≤ (2*(k+1)).choose (k+1) := by
  by_cases e : a=2*(k+1)
  · simp [e]
  have s := chooseSlope a k
  have fac : (a:ℤ)-2*k-1 ≤ 0 := by omega
  have z := mul_nonpos_of_nonpos_of_nonneg fac (Int.natCast_nonneg (a.choose k))
  rw [← s] at z
  have hr := nonpos_of_mul_nonpos_right z (by positivity)
  have hr' : a.choose (k+1) ≤ a.choose k := by omega
  have total := choose_gain a (2*(k+1)-a) k
  rw [show a+(2*(k+1)-a)=2*(k+1) by omega] at total
  rw [Nat.succ_mul]
  have hsmall := Nat.mul_le_mul_left (2*(k+1)-a) hr'
  omega

/-- Both binomial rows together rise up to the center of the larger row. -/
theorem two_rows_up (a b k : ℕ) (hk : 0<k) (hb : 2*k+2 ≤ b) :
    (a.choose k:ℤ) + b.choose k ≤ a.choose (k+1) + b.choose (k+1) := by
  have sb := chooseSlope b k
  have sa := chooseSlope a k
  have big : ((2*k).choose k:ℤ) ≤ ((b:ℤ)-2*k-1)*b.choose k := by
    apply le_trans (b := (b.choose k:ℤ)) (by exact_mod_cast (Nat.choose_le_choose k (by omega : 2*k≤b)))
    have h := mul_le_mul_of_nonneg_right (show (1:ℤ) ≤ (b:ℤ)-2*k-1 by omega)
      (Int.natCast_nonneg (b.choose k))
    simpa using h
  have small : -((2*k).choose k:ℤ) ≤ ((a:ℤ)-2*k-1)*a.choose k := by
    by_cases h : a ≤ 2*k
    · obtain ⟨j,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (Nat.ne_of_gt hk)
      have v := small_row_loss a j h
      have m : ((2*(j+1)-a+1:ℕ):ℤ) * a.choose (j+1) ≤ (2*(j+1)).choose (j+1) := by exact_mod_cast v
      push_cast [Nat.cast_sub h] at m
      simp only [Nat.succ_eq_add_one,Nat.cast_add,Nat.cast_one]
      linarith only [m]
    · apply le_trans (by omega : -((2*k).choose k:ℤ) ≤ 0)
      exact mul_nonneg (by omega) (by positivity)
  have sign : 0 ≤ ((k:ℤ)+1)*((a.choose (k+1):ℤ) + b.choose (k+1)-((a.choose k:ℤ)+b.choose k)) :=
    by linarith only [sa,sb,small,big]
  have := nonneg_of_mul_nonneg_right sign (by positivity)
  omega

theorem row_down (a k : ℕ) (h : a ≤ 2*k+1) : a.choose (k+1) ≤ a.choose k := by
  have e := chooseSlope a k
  have z := mul_nonpos_of_nonpos_of_nonneg (show (a:ℤ)-2*k-1 ≤ 0 by omega) (Int.natCast_nonneg (a.choose k))
  rw [← e] at z
  have := nonpos_of_mul_nonpos_right z (by positivity)
  omega

end Rather
namespace ZeroDivisors
open Polynomial

/-- An explicit list of all proper orders may be supplied in any order. -/
theorem full_on_orders (n : ℕ) (hn : 0<n) (L : List ℕ) (nd : L.Nodup)
    (mem : ∀ a, a ∈ L ↔ a ∈ properOrders n) :
    blockPoly n (vertices n).toFinset = orderRec n (X:Polynomial ℤ) L := by
  have nd' : (properOrders n).Nodup := List.nodup_range.filter _
  have val : ∀ s ∈ properOrders n, validOrder n s := by
    intro s hs; simpa [validOrder,properOrders,and_comm,and_left_comm,and_assoc] using hs
  rw [full_orderRec n hn, ← orderRec_correct n hn _ nd' val,
    ← orderRec_correct n hn _ nd (fun s hs => val s ((mem s).mp hs))]
  congr 1
  ext a
  simp [classUnion,mem]

theorem prime_poly (p : ℕ) (hp : p.Prime) :
    blockPoly p (vertices p).toFinset = 1 := by
  apply Eq.trans (full_on_orders p hp.pos [] (by simp) ?_) (by simp [orderRec])
  intro a
  simp only [List.not_mem_nil,false_iff,properOrders,List.mem_filter,List.mem_range,decide_eq_true_eq]
  rintro ⟨lt,gt,dvd⟩
  rcases (Nat.dvd_prime hp).mp dvd with h | h <;> omega

private theorem pq_proper (p q s : ℕ) (hp : p.Prime) (hq : q.Prime) :
    s ∈ properOrders (p*q) ↔ s=p ∨ s=q := by
  have pp := hp.one_lt
  have qq := hq.one_lt
  have lt₁ : p<p*q := by nlinarith [Nat.mul_lt_mul_of_pos_left qq hp.pos]
  have lt₂ : q<p*q := by nlinarith [Nat.mul_lt_mul_of_pos_right pp hq.pos]
  simp only [properOrders,List.mem_filter,List.mem_range,decide_eq_true_eq]
  constructor
  · rintro ⟨lt,gt,dv⟩
    obtain ⟨a,b,ha,hb,e⟩ := Nat.dvd_mul.mp dv
    rcases (Nat.dvd_prime hp).mp ha with rfl|rfl <;>
      rcases (Nat.dvd_prime hq).mp hb with rfl|rfl <;> simp_all
  · rintro (rfl|rfl)
    · exact ⟨lt₁,pp,dvd_mul_right _ _⟩
    · exact ⟨lt₂,qq,dvd_mul_left _ _⟩

theorem square_poly (p : ℕ) (hp : p.Prime) :
    blockPoly (p*p) (vertices (p*p)).toFinset = 1+(p.totient:Polynomial ℤ)*X := by
  rw [full_on_orders _ (Nat.mul_pos hp.pos hp.pos) [p] (by simp) (by intro s; simp [pq_proper p p s hp hp])]
  simp [orderRec]

theorem pq_poly (p q : ℕ) (hp : p.Prime) (hq : q.Prime) (ne : p≠q) :
    blockPoly (p*q) (vertices (p*q)).toFinset =
      (1+X)^p.totient+(1+X)^q.totient-1 := by
  rw [full_on_orders _ (Nat.mul_pos hp.pos hq.pos) [p,q] (by simp [ne])
    (by intro s; simp [pq_proper p q s hp hq])]
  have hpp : ¬p*p ∣ p*q := fun h => ne (((Nat.dvd_prime hq).mp
    (Nat.dvd_of_mul_dvd_mul_left hp.pos h)).resolve_left hp.ne_one)
  have hqq : ¬q*q ∣ p*q := by
    intro h
    rw [Nat.mul_comm p q] at h
    exact ne.symm (((Nat.dvd_prime hp).mp (Nat.dvd_of_mul_dvd_mul_left hq.pos h)).resolve_left hq.ne_one)
  simp [orderRec,hpp,hqq]; ring

end ZeroDivisors
namespace ZeroDivisors
open Polynomial

theorem unimodal_of_steps (n : ℕ) (steps : ∀ i j : ℕ, i<j →
    coefficient n (i+1) < coefficient n i → coefficient n (j+1) ≤ coefficient n j) :
    Unimodal (coefficients n) := by
  have entry (k : ℕ) (hk : k ≤ (vertices n).length) :
      (coefficients n)[k]! = coefficient n k := by simp [coefficients,Nat.lt_succ_of_le hk]
  intro i j h d
  have hi := i.isLt
  have hj := j.isLt
  simp [coefficients] at hi hj
  rw [entry i (by omega),entry (i+1) (by omega)] at d
  rw [entry j (by omega),entry (j+1) (by omega)]
  exact steps i j h d

theorem literal_coeff (n k : ℕ) :
    (blockPoly n (vertices n).toFinset).coeff k = (coefficient n k : ℤ) := by
  rw [blockPoly_coeff,graphCount_eq_coefficient]

private theorem unimodal_low_degree (n : ℕ)
    (h : ∀ k, 2≤k → (blockPoly n (vertices n).toFinset).coeff k=0) :
    Unimodal (coefficients n) := by
  apply unimodal_of_steps
  intro i j hj _
  have z := h (j+1) (by omega)
  rw [literal_coeff] at z
  omega

theorem prime_unimodal (p : ℕ) (hp : p.Prime) : Unimodal (coefficients p) := by
  apply unimodal_low_degree
  intro k hk
  simp [prime_poly p hp,coeff_one,show k≠0 by omega]

theorem square_unimodal (p : ℕ) (hp : p.Prime) : Unimodal (coefficients (p*p)) := by
  apply unimodal_low_degree
  intro k hk
  rw [square_poly p hp]
  obtain ⟨t,rfl⟩ : ∃ t,k=t+1 := ⟨k-1,by omega⟩
  simp [coeff_add,coeff_one,coeff_mul_X,show t≠0 by omega]

theorem pq_unimodal (p q : ℕ) (hp : p.Prime) (hq : q.Prime) (ne : p≠q) :
    Unimodal (coefficients (p*q)) := by
  let a := p.totient
  let b := q.totient
  have coeff (k : ℕ) (h : 0<k) : coefficient (p*q) k = a.choose k + b.choose k := by
    have h' := literal_coeff (p*q) k
    rw [pq_poly p q hp hq ne] at h'
    simp [coeff_add,coeff_sub,coeff_one_add_X_pow,coeff_one,show k≠0 by omega] at h'
    exact_mod_cast h'.symm
  have hzero : coefficient (p*q) 0 = 1 := by
    have h := literal_coeff (p*q) 0
    rw [pq_poly p q hp hq ne] at h
    simp [coeff_add,coeff_sub,coeff_one_add_X_pow] at h
    omega
  apply unimodal_of_steps
  intro i j hij drop
  by_cases hi : i=0
  · subst i
    rw [hzero,coeff 1 (by decide)] at drop
    have ha : 0<a := Nat.totient_pos.mpr hp.pos
    simp at drop
    omega
  have hj : 0<j := by omega
  rw [coeff _ (by omega),coeff _ (by omega)] at drop ⊢
  by_cases ha : a ≤ 2*j+1
  · by_cases hb : b ≤ 2*j+1
    · exact Nat.add_le_add (Rather.row_down a j ha) (Rather.row_down b j hb)
    · have := Rather.two_rows_up a b i (by omega) (by omega)
      omega
  · have := Rather.two_rows_up b a i (by omega) (by omega)
    omega

theorem at_most_two_unimodal (n : ℕ) (hn : 2≤n) (h : n.primeFactorsList.length ≤ 2) :
    Unimodal (coefficients n) := by
  have e := Nat.prod_primeFactorsList (show n≠0 by omega)
  have primes : ∀ p ∈ n.primeFactorsList, Nat.Prime p :=
    fun _ hp => Nat.prime_of_mem_primeFactorsList hp
  cases l : n.primeFactorsList with
  | nil => simp [l] at e; omega
  | cons p tail =>
    have hp := primes p (by simp [l])
    cases t : tail with
    | nil =>
      have he : p=n := by simpa [l,t] using e
      exact he ▸ prime_unimodal p hp
    | cons q rest =>
      have hq := primes q (by simp [l,t])
      have lr : rest=[] := by simpa [l,t] using h
      have eq : p*q=n := by simpa [l,t,lr] using e
      rw [← eq]
      by_cases same : p=q
      · subst q; exact square_unimodal p hp
      · exact pq_unimodal p q hp hq same

end ZeroDivisors
