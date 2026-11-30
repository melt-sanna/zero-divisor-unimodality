import MixtureBounds
import Mathlib.Data.Nat.Choose.Sum

namespace Rather

theorem middleMass (a : ℕ) : 2^a ≤ (a+1)*a.choose (a/2) := by
  rw [← Nat.sum_range_choose]
  calc
    _ ≤ ∑ _k ∈ Finset.range (a+1), a.choose (a/2) :=
      Finset.sum_le_sum fun k _ => Nat.choose_le_middle k a
    _ = _ := by simp

/-- Maximum loss for one step moving down from the middle, within width b. -/
theorem middleStep (a k b : ℕ) (hk : k < a/2) (hb : a/2 ≤ k+b) :
    (a:ℤ)*((a.choose (k+1):ℤ)-a.choose k) ≤
      (4*(b:ℤ)+2)*a.choose (a/2) := by
  let u : ℤ := a.choose k
  let v : ℤ := a.choose (k+1)
  let m : ℤ := a.choose (a/2)
  have hv : 0 ≤ v-u := by
    have e := Nat.choose_le_succ_of_lt_half_left hk
    dsimp [u,v]; omega
  have hm : v ≤ m := by dsimp [v,m]; exact_mod_cast Nat.choose_le_middle (k+1) a
  have hs : ((k:ℤ)+1)*(v-u) = ((a:ℤ)-2*k-1)*u := chooseSlope a k
  have he : ((a:ℤ)-k)*(v-u) = ((a:ℤ)-2*k-1)*v := by linarith only [hs]
  have h1 : (a:ℤ) ≤ 2*((a:ℤ)-k) := by omega
  have h2 : 2*((a:ℤ)-2*k-1) ≤ 4*(b:ℤ)+2 := by omega
  have h3 : 0 ≤ v := by dsimp [v]; positivity
  change (a:ℤ)*(v-u) ≤ (4*(b:ℤ)+2)*m
  calc
    _ ≤ (2*((a:ℤ)-k))*(v-u) := mul_le_mul_of_nonneg_right h1 hv
    _ = (2*((a:ℤ)-2*k-1))*v := by rw [mul_assoc, he]; ring
    _ ≤ (4*(b:ℤ)+2)*v := mul_le_mul_of_nonneg_right h2 h3
    _ ≤ _ := mul_le_mul_of_nonneg_left hm (by positivity)

theorem middleTravel (a k b d : ℕ) (he : k+d=a/2) (hb : d ≤ b) :
    (a:ℤ)*(a.choose (a/2):ℤ) ≤
      (a:ℤ)*(a.choose k:ℤ) + ((4*(b:ℤ)+2)*d)*(a.choose (a/2):ℤ) := by
  induction d generalizing k with
  | zero => simp at he; simp [he]
  | succ d ih =>
    have h := ih (k+1) (by omega) (by omega)
    have step := middleStep a k b (by omega) (by omega)
    push_cast
    linarith only [h,step]

theorem nearMiddleMass (a k b : ℕ) (ha : 0 < a)
    (hl : a/2 ≤ k+b) (hr : k ≤ a/2+b) (hsize : 2*(4*b+2)*b ≤ a) :
    2^a ≤ 2*(a+1)*a.choose k := by
  have below (i : ℕ) (hi : i ≤ a/2) (hd : a/2 ≤ i+b) :
      a.choose (a/2) ≤ 2*a.choose i := by
    have ht := middleTravel a i b (a/2-i) (by omega) (by omega)
    have hbnd : 2*((4*(b:ℤ)+2)*(a/2-i : ℕ)) ≤ a := by
      exact_mod_cast (show 2*((4*b+2)*(a/2-i)) ≤ a from by
        calc
          _ ≤ 2*((4*b+2)*b) := by gcongr; omega
          _ ≤ _ := by simpa only [mul_assoc] using hsize)
    have hg := mul_le_mul_of_nonneg_right hbnd
      (show (0:ℤ) ≤ a.choose (a/2) by positivity)
    have hpos : (0:ℤ) < a := by omega
    have res : (a:ℤ)*(a.choose (a/2):ℤ) ≤ (a:ℤ)*(2*(a.choose i:ℤ)) := by
      linarith only [ht,hg]
    exact_mod_cast le_of_mul_le_mul_left res hpos
  have h : a.choose (a/2) ≤ 2*a.choose k := by
    by_cases h : k ≤ a/2
    · exact below k h hl
    · have hka : k ≤ a := by
        have hba : 2*b ≤ a := by nlinarith [hsize, Nat.zero_le (b*b)]
        have : b ≤ a/2 := by omega
        omega
      rw [← Nat.choose_symm hka]
      exact below (a-k) (by omega) (by omega)
  calc
    _ ≤ (a+1)*a.choose (a/2) := middleMass a
    _ ≤ (a+1)*(2*a.choose k) := Nat.mul_le_mul_left _ h
    _ = _ := by ring

end Rather
