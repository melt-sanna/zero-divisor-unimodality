import FactoredGrowth

namespace Rather.FiniteVerifier
open Polynomial ZeroDivisors

abbrev PascalRows := List (ℕ × ℤ × ℕ)

def atRank (t : Terms) (k : ℕ) : PascalRows :=
  t.map (fun (l,c) => (l,c,l.choose k))

def advance (k : ℕ) (rows : PascalRows) : PascalRows :=
  rows.map fun (l,c,q) => (l,c,q*(l-k)/(k+1))

theorem advance_atRank (t : Terms) (k : ℕ) : advance k (atRank t k) = atRank t (k+1) := by
  unfold advance atRank
  rw [List.map_map]
  apply List.map_congr_left
  rintro ⟨l,c⟩ _
  simp only [Function.comp_apply,←Nat.choose_succ_right_eq,Nat.mul_div_cancel _ (Nat.succ_pos k)]

def slopeSum (k : ℕ) : PascalRows → ℤ
  | [] => 0
  | (l,c,q)::t => c*((l:ℤ)-2*k-1)*q + slopeSum k t

theorem slopeSum_atRank (t : Terms) (k : ℕ) :
    slopeSum k (atRank t k) = ((k:ℤ)+1)*((poly t).coeff (k+1)-(poly t).coeff k) := by
  induction t with
  | nil => simp [atRank,slopeSum,poly]
  | cons p t ih =>
    obtain ⟨l,c⟩ := p
    change c*((l:ℤ)-2*k-1)*l.choose k + slopeSum k (atRank t k) = _
    rw [ih]
    simp only [poly,coeff_add,coeff_C_mul,coeff_one_add_X_pow]
    have eq := Rather.chooseSlope l k
    linear_combination -c*eq

/-- Check each signed slope once, advancing all binomial rows by exact
integer division. One central step may have either sign. -/
def integerScan (m : ℕ) : ℕ → ℕ → PascalRows → Bool
  | 0,_,_ => true
  | fuel+1,k,rows =>
    (if k<m then decide (0≤slopeSum k rows) else if m<k then decide (slopeSum k rows≤0) else true) &&
      integerScan m fuel (k+1) (advance k rows)

theorem integerScan_sound (m : ℕ) (t : Terms) {k q fuel : ℕ}
    (h : integerScan m fuel k (atRank t k)=true) (lo : k≤q) (hi : q<k+fuel) :
    (q<m → (poly t).coeff q ≤ (poly t).coeff (q+1)) ∧
    (m<q → (poly t).coeff (q+1)≤(poly t).coeff q) := by
  induction fuel generalizing k with
  | zero => omega
  | succ fuel ih =>
    simp only [integerScan,Bool.and_eq_true,advance_atRank] at h
    by_cases now : k=q
    · subst k
      have pos : (0:ℤ)<q+1 := by omega
      constructor
      · intro up
        have hx := of_decide_eq_true (show decide (0≤slopeSum q (atRank t q))=true by simpa [up] using h.1)
        rw [slopeSum_atRank] at hx
        exact sub_nonneg.mp ((mul_nonneg_iff_of_pos_left pos).mp hx)
      · intro dn
        have hx := of_decide_eq_true (show decide (slopeSum q (atRank t q)≤0)=true by simpa [dn,show ¬q<m by omega] using h.1)
        rw [slopeSum_atRank] at hx
        by_contra! neg
        exact (not_lt_of_ge hx) (mul_pos pos (sub_pos.mpr neg))
    · exact ih h.2 (by omega) (by omega)

def integerTableCheck (w : ℕ → ℕ) (n : ℕ) (L : List ℕ) : Bool :=
  let t := peeledTerms w n L
  let A := (degrees t).sup id
  integerScan (A/2) A 0 (t.map (fun (l,c) => (l,c,1)))

theorem integerTableCheck_sound (w : ℕ → ℕ) (n : ℕ) (hn : 0<n) (L : List ℕ)
    (tab : OrderTableOK n L w) (pass : integerTableCheck w n L=true) :
    Unimodal (coefficients n) := by
  let t := peeledTerms w n L
  let A := (degrees t).sup id
  have check : integerScan (A/2) A 0 (atRank t 0)=true := by simpa [integerTableCheck,atRank,t,A] using pass
  have orig (k : ℕ) : (coefficient n k:ℤ)=(poly t).coeff k := by
    rw [← literal_coeff n k,full_on_orders n hn L tab.nodup tab.mem_iff,
      ← peeledTerms_sound w n L (fun s hs => (tab.weights s hs).1)]
  have above (k : ℕ) (hk : A<k) : coefficient n k=0 := by
    have zero : (poly t).coeff k=0 := by
      rw [poly_coeff]
      apply Finset.sum_eq_zero
      intro l hl
      have m : l ∈ t.map Prod.fst := List.mem_toFinset.mp hl
      have lim : l≤A := by
        exact Finset.le_sup (f:=id) hl
      rw [Nat.choose_eq_zero_of_lt (lim.trans_lt hk)]; simp
    exact_mod_cast (orig k).trans zero
  apply unimodal_of_steps
  intro i j ij drop
  by_cases ha : A≤j
  · rw [above _ (by omega)]; omega
  by_cases hm : i<A/2
  · have up := (integerScan_sound _ _ check (Nat.zero_le i) (show i<0+A by omega)).1 hm
    rw [←orig,←orig] at up; omega
  · have dn := (integerScan_sound _ _ check (Nat.zero_le j) (show j<0+A by omega)).2 (by omega)
    rw [←orig,←orig] at dn; omega

def integerFactored (F : List FastOrders.Factor) (n : ℕ) : Bool :=
  integerTableCheck (FastOrders.weight F) n ((FastOrders.orderList n F).insertionSort (· ≤ ·))

theorem integerFactored_sound (F : List FastOrders.Factor) (n : ℕ) (hn : 0<n)
    (eq : FastOrders.value F=n) (pr : ∀ t∈F,t.1.Prime) (sort : (F.map Prod.fst).Pairwise (· < ·))
    (pass : integerFactored F n=true) : Unimodal (coefficients n) := by
  let tab := factoredTable F eq pr sort
  have perm := List.perm_insertionSort (· ≤ ·) (FastOrders.orderList n F)
  exact integerTableCheck_sound _ _ hn _ ⟨perm.nodup_iff.mpr tab.nodup,
    fun s => perm.mem_iff.trans (tab.mem_iff s), fun s hs => tab.weights s (perm.mem_iff.mp hs)⟩ pass
end Rather.FiniteVerifier
