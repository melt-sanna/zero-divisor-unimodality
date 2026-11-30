import BinomialCertificate
import Mathlib.Tactic.LinearCombination

namespace Rather

/-- Exact curvature of a binomial row, with no division or roundoff.
The central rank is h+1 so both adjacent entries are defined. -/
theorem chooseCurvature (l h : ℕ) :
    (h+2 : ℤ) * ((l:ℤ)-h) *
      (2*(l.choose (h+1) : ℤ) - l.choose h - l.choose (h+2)) =
      ((l:ℤ)+2-((l:ℤ)-2*(h+1))^2) * l.choose (h+1) := by
  have left : ((l:ℤ)-h) * l.choose h = (h+1 : ℤ)*l.choose (h+1) := by
    linarith only [chooseSlope l h]
  have right : (h+2 : ℤ) * l.choose (h+2) =
      ((l:ℤ)-h-1) * l.choose (h+1) := by
    have step := chooseSlope l (h+1)
    push_cast at step
    linarith only [step]
  linear_combination ((l:ℤ)-h) * (-right) - (h+2 : ℤ) * left

/-- A lower bound on curvature for the long summands; h+1 is the
rank within the unshifted binomial row. All hypotheses are integer bounds. -/
theorem longCurvature (l h A : ℕ) (hh : h+1 ≤ l)
    (hgap : (h+2 : ℤ)*((l:ℤ)-h) ≤
      (5*A : ℤ)*((l:ℤ)+2-((l:ℤ)-2*(h+1))^2)) :
    (l.choose (h+1) : ℤ) ≤ (5*A : ℤ) *
      (2*(l.choose (h+1) : ℤ) - l.choose h - l.choose (h+2)) := by
  let den : ℤ := (h+2 : ℤ)*((l:ℤ)-h)
  have hd : 0 < den := mul_pos (by omega) (by omega)
  have bound := mul_le_mul_of_nonneg_right hgap (by positivity : (0:ℤ) ≤ l.choose (h+1))
  apply le_of_mul_le_mul_left (a := den) _ hd
  change den * (l.choose (h+1) : ℤ) ≤ _
  calc
    _ ≤ (5*A : ℤ)*(((l:ℤ)+2-((l:ℤ)-2*(h+1))^2)*l.choose (h+1)) := by
      simpa only [mul_assoc, den] using bound
    _ = _ := by rw [← chooseCurvature]; dsimp [den]; ring

/-- Adding many short summands cannot destroy the central curvature if their
combined mass at each of the three adjacent ranks is at most S. -/
theorem curvatureWithError (c S p q r u v w : ℤ)
    (hc : 0 < c) (hu : 0 ≤ u) (hu' : u ≤ S) (hv : v ≤ S) (hw : w ≤ S)
    (hlong : p ≤ c*(2*p-q-r))
    (hbig : (2*c+1)*S < p+u) :
    0 < 2*(p+u)-(q+v)-(r+w) := by
  have h1 : p+u ≤ c*(2*p-q-r) + S := by linarith
  have h2 : 2*c*S < c*(2*p-q-r) := by linarith
  have h3 : 2*S < 2*p-q-r := by
    apply lt_of_mul_lt_mul_left (a := c) _ (by omega)
    linarith only [h2]
  omega

/-- Numerical hypotheses for a long row inside a window of radius H+2.
The rank within the row is k-j=h+1. -/
theorem long_window (A H l j k : ℕ) (hH : 50 ≤ H) (hA : 144*H^2 ≤ A)
    (hl : l ≤ A) (hshort : A ≤ l+6*H) (hj : j ≤ H)
    (hk₁ : A ≤ 2*k+2*H+4) (hk₂ : 2*k ≤ A+2*H+4) :
    j < k ∧ k-j < l ∧
    (l.choose (k-j) : ℤ) ≤ (5*A : ℤ)*
      (2*(l.choose (k-j):ℤ) - l.choose (k-j-1) - l.choose (k-j+1)) := by
  have big : 20*H+20 ≤ A := by nlinarith [sq_nonneg ((H:ℤ)-50)]
  have hjk : j < k := by omega
  have hkl : k-j < l := by omega
  refine ⟨hjk,hkl,?_⟩
  obtain ⟨h,he⟩ : ∃ h, k-j = h+1 := ⟨k-j-1,by omega⟩
  rw [he]
  simp only [Nat.add_sub_cancel]
  apply longCurvature
  · omega
  · have neg : -(10*(H:ℤ)+4) ≤ (l:ℤ)-2*((h:ℤ)+1) := by omega
    have pos : (l:ℤ)-2*((h:ℤ)+1) ≤ 10*(H:ℤ)+4 := by omega
    have sq : ((l:ℤ)-2*((h:ℤ)+1))^2 ≤ (10*(H:ℤ)+4)^2 :=
      by nlinarith [mul_nonneg (sub_nonneg.mpr pos) (sub_nonneg.mpr neg)]
    have size : 144*(H:ℤ)^2 ≤ A := by exact_mod_cast hA
    have base : (50:ℤ) ≤ H := by omega
    have poly : (10*(H:ℤ)+4)^2+6*H-2 ≤ 108*(H:ℤ)^2 := by
      nlinarith [mul_nonneg (show 0 ≤ (H:ℤ)-50 by omega) (show 0 ≤ 8*(H:ℤ)+314 by omega)]
    have num : (A:ℤ) ≤ 4*((l:ℤ)+2-((l:ℤ)-2*(h+1))^2) := by
      have near : (A:ℤ) ≤ l+6*(H:ℤ) := by omega
      linarith only [sq, size, poly, near]
    have den : ((h:ℤ)+2)*((l:ℤ)-h) ≤ ((A:ℤ)+1)^2 := by
      calc
        _ ≤ ((A:ℤ)+1)*((A:ℤ)+1) := mul_le_mul (by omega) (by omega) (by omega) (by omega)
        _ = _ := by ring
    have denom : 4*((A:ℤ)+1)^2 ≤ 5*(A:ℤ)^2 := by
      nlinarith [mul_nonneg (show 0≤(A:ℤ)-10 by omega) (show 0≤(A:ℤ)+2 by omega)]
    have mult := mul_le_mul_of_nonneg_left num (show 0 ≤ 5*(A:ℤ) by positivity)
    linarith only [den,denom,mult]

end Rather
