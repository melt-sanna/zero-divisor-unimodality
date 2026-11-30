import WeightedPairs

namespace Rather.FiniteVerifier
open Finset

def budgetBounds (A : ℕ) (hi : Finset ℕ) (w : ℕ → ℤ) (error : ℚ) (a b : ℕ) : ℚ × ℚ :=
  let ends := bounds A hi w a b
  (ends.1-error,ends.2+error)

def budgetTailAccept (A cut start : ℕ) (t : Terms) (error : ℚ) (r : RunCertificate) : Bool :=
  let hi := (degrees t).filter (fun l => cut<l)
  let box := budgetBounds A hi (weight t) error
  decide (cut≤A ∧ start≤r.pivot ∧ r.pivot≤A ∧ ∀ l∈hi,l≤A) &&
    testRuns true box r.pivot start r.before &&
    testRuns false box A (min (r.pivot+1) A) r.after

theorem budgetTail_steps {φ : ℕ → ℕ} {n : ℕ} {L : List ℕ} (T : TailProvider φ n L)
    (A cut start : ℕ) (error : ℚ) (r : RunCertificate)
    (pass : budgetTailAccept A cut start (T.terms (cut+1)) error r=true)
    (bound : ∀ k, start≤k → k≤A →
      |∑ l ∈ omitted φ n L cut,(weight (peeledTerms φ n L) l:ℚ)*(slope l k*ratio A l k)| ≤ error)
    (P : ℕ → ℕ) (bridge : ∀ k,(P k:ℤ)=(poly (peeledTerms φ n L)).coeff k)
    (initial : ∀ k<start, P k≤P (k+1)) :
    ∀ i j : ℕ,i<j → P (i+1)<P i → P (j+1)≤P j := by
  let hi := retained T cut
  let lo := omitted φ n L cut
  let c := weight (peeledTerms φ n L)
  let d := weight (T.terms (cut+1))
  let box := budgetBounds A hi d error
  simp only [budgetTailAccept,Bool.and_eq_true,decide_eq_true_eq] at pass
  obtain ⟨⟨⟨hc,hstart,hA,high⟩,rise⟩,fall⟩ := pass
  have orig (k : ℕ) : (P k : ℤ) = Rather.coeff (hi∪lo) c k :=
    (bridge k).trans (split_poly_coeff T cut k)
  have obs {a b k : ℕ} (hs : start≤k) (ha : a≤k) (hk : k≤b) (hb : b<A) :
      (0≤(box a b).1 → P k≤P (k+1)) ∧ ((box a b).2≤0 → P (k+1)≤P k) := by
    let t := fun l => (c l:ℚ)*(slope l k*ratio A l k)
    have each (l : ℕ) (hl : l∈hi) := termBox_sound (d l) (high l hl) ha hk hb.le
    have upper : ∑ l∈hi,t l ≤ (bounds A hi d a b).2 := by
      apply Finset.sum_le_sum
      intro l hl
      have eq := T.exactAbove (cut+1) l (Finset.mem_filter.mp hl).2
      change d l=c l at eq
      simpa only [t,←eq] using (each l hl).2
    have lower : (bounds A hi d a b).1 ≤ ∑ l∈hi,t l := by
      change (∑ l∈hi,(termBox A l a b (d l)).1) ≤ _
      apply Finset.sum_le_sum
      intro l hl
      have eq := T.exactAbove (cut+1) l (Finset.mem_filter.mp hl).2
      change d l=c l at eq
      simpa only [t,←eq] using (each l hl).1
    have tail := abs_le.mp (bound k hs (hk.trans hb.le))
    change -error ≤ ∑ l∈lo,t l ∧ ∑ l∈lo,t l ≤ error at tail
    have dis : Disjoint hi lo := Finset.disjoint_left.mpr (fun l h j =>
      (Nat.not_lt_of_ge (Finset.mem_filter.mp j).2) (Finset.mem_filter.mp h).2)
    have eq := normSlope A k (hi∪lo) c
    change (∑ l ∈ hi∪lo,t l) = _ at eq
    rw [Finset.sum_union dis,←orig,←orig] at eq
    have den : (0:ℚ)<A.choose k := by exact_mod_cast Nat.choose_pos (hk.trans hb.le)
    have pos : (0:ℚ)<k+1 := by positivity
    constructor
    · intro h
      change 0≤(bounds A hi d a b).1-error at h
      have nn := (le_div_iff₀ den).mp (show 0 ≤ _ from (by linarith [tail.1] : 0 ≤ (∑ l∈hi,t l) + ∑ l∈lo,t l) |>.trans_eq eq)
      simp only [zero_mul] at nn
      exact_mod_cast sub_nonneg.mp ((mul_nonneg_iff_of_pos_left pos).mp nn)
    · intro h
      change (bounds A hi d a b).2+error≤0 at h
      have nn := (div_le_iff₀ den).mp (eq.symm.trans_le (show (∑ l∈hi,t l)+∑ l∈lo,t l≤0 by linarith [tail.2]))
      simp only [zero_mul] at nn
      have z : (P (k+1):ℚ)-P k ≤ 0 := by by_contra! u; exact (not_lt_of_ge nn) (mul_pos pos u)
      exact_mod_cast sub_nonpos.mp z
  intro i j ij drop
  by_cases hj : A≤j
  · have hz := (bridge (j+1)).trans (peeled_coeff_zero_above T high hc (by omega))
    have : P (j+1)=0 := by exact_mod_cast hz
    omega
  have early : start ≤ i := by by_contra! h; exact (Nat.not_lt_of_ge (initial i h)) drop
  by_cases hp : i<r.pivot
  · have z := testRuns_sound true box (fun k => start≤k → P k≤P (k+1)) r.pivot
      (fun _ _ _ ha hk hb h hh => (obs hh ha hk (hb.trans_le hA)).1 h)
      r.before rise early hp
    exact False.elim ((Nat.not_lt_of_ge (z early)) drop)
  · exact testRuns_sound false box (fun k => start≤k → P (k+1)≤P k) A
      (fun _ _ _ ha hk hb h hh => (obs hh ha hk hb).2 h)
      r.after fall (show min (r.pivot+1) A≤j by omega) (by omega) (by omega)
end Rather.FiniteVerifier
