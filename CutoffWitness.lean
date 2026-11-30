import CutoffArithmetic
import DivisorClasses
import GraphCount

namespace ZeroDivisors

/-- A literal independent set formed by multiplying p by the integers
1,...,m that are not divisible by q. -/
theorem multiple_witness_exact (p m q : ℕ) (pp : p.Prime) (qp : q.Prime) (hm : 0<m)
    (qm : q ∣ m) (obstruction : ∀ x y : ℕ, p*m ∣ (p*x)*(p*y) → q ∣ x*y) :
    ∃ S ∈ graphSets (p*m) S.card (vertices (p*m)).toFinset, S.card = m-m/q := by
  let A := (Finset.range m).filter (fun e => ¬ q ∣ e+1)
  let f := fun e : ℕ => p*(e+1)
  let S := A.image f
  have hc : S.card = A.card := Finset.card_image_of_injective _ (by
    intro a b eq; exact Nat.succ.inj (Nat.eq_of_mul_eq_mul_left pp.pos eq))
  have hcard := Finset.card_filter_add_card_filter_not (s := Finset.range m) (fun e => q ∣ e+1)
  rw [Nat.card_multiples, Finset.card_range] at hcard
  change m/q + A.card = m at hcard
  refine ⟨S,Finset.mem_filter.mpr ⟨Finset.mem_powersetCard.mpr ⟨?_,rfl⟩,?_⟩,?_⟩
  · intro v hv
    obtain ⟨e,he,rfl⟩ := Finset.mem_image.mp hv
    obtain ⟨hr,hn⟩ := Finset.mem_filter.mp he
    have he' := Finset.mem_range.mp hr
    have lt : e+1 < m := by
      by_contra! h
      have eq : e+1=m := by omega
      exact hn (eq ▸ qm)
    simp only [List.mem_toFinset]
    apply (vertex_iff_gcd _ _ (Nat.mul_pos pp.pos hm)).mpr
    exact ⟨Nat.mul_lt_mul_of_pos_left lt pp.pos, Nat.mul_ne_zero pp.ne_zero (by omega),
      pp.one_lt.trans_le (Nat.le_of_dvd (Nat.gcd_pos_of_pos_left _ (Nat.mul_pos pp.pos hm))
        (Nat.dvd_gcd (dvd_mul_right p m) (dvd_mul_right p (e+1))))⟩
  · intro a ha b hb _ eq
    obtain ⟨e,he,rfl⟩ := Finset.mem_image.mp ha
    obtain ⟨j,hj,rfl⟩ := Finset.mem_image.mp hb
    exact (qp.not_dvd_mul (Finset.mem_filter.mp he).2 (Finset.mem_filter.mp hj).2)
      (obstruction _ _ (Nat.dvd_of_mod_eq_zero eq))
  · rw [hc]; omega

theorem multiple_witness (p m q : ℕ) (pp : p.Prime) (qp : q.Prime) (hm : 0<m)
    (qm : q ∣ m) (obstruction : ∀ x y : ℕ, p*m ∣ (p*x)*(p*y) → q ∣ x*y) :
    ∃ S ∈ graphSets (p*m) S.card (vertices (p*m)).toFinset, p*m ≤ 2*p*S.card := by
  obtain ⟨S,hs,eq⟩ := multiple_witness_exact p m q pp qp hm qm obstruction
  refine ⟨S,hs,?_⟩
  have hh := Nat.div_mul_le_self m q
  have h := Nat.mul_le_mul_left (m/q) qp.two_le
  have half : m ≤ 2*S.card := by omega
  nlinarith [Nat.mul_le_mul_left p half]


theorem prime_independent_witness (n p : ℕ) (pp : p.Prime) (pd : p ∣ n)
    (large : p^3 ≤ n) :
    ∃ S ∈ graphSets n S.card (vertices n).toFinset, n ≤ 2*p*S.card := by
  obtain ⟨m,rfl⟩ := pd
  have pm : p*p ≤ m := Nat.le_of_mul_le_mul_left (by simpa [pow_succ, Nat.mul_assoc] using large) pp.pos
  have mgt : 1 < m := by nlinarith [pp.two_le]
  by_cases h : p ∣ m
  · obtain ⟨z,rfl⟩ := h
    have zge : p ≤ z := Nat.le_of_mul_le_mul_left pm pp.pos
    let q := z.minFac
    have qp : q.Prime := Nat.minFac_prime (by have := pp.two_le; omega)
    have qz : q ∣ z := Nat.minFac_dvd _
    apply multiple_witness p (p*z) q pp qp (by omega) (qz.trans (dvd_mul_left z p))
    intro x y dvd
    have hh : (p*p)*z ∣ (p*p)*(x*y) := by convert dvd using 1 <;> ring
    exact qz.trans ((Nat.mul_dvd_mul_iff_left (Nat.mul_pos pp.pos pp.pos)).mp hh)
  · let q := m.minFac
    have qp : q.Prime := Nat.minFac_prime (by omega)
    have qm : q ∣ m := Nat.minFac_dvd _
    have ne : ¬ q ∣ p := by
      intro dvd
      rcases (Nat.dvd_prime pp).mp dvd with one | eq
      · exact qp.ne_one one
      · exact h (eq ▸ qm)
    apply multiple_witness p m q pp qp (by omega) qm
    intro x y dvd
    have hh : p*m ∣ p*(p*(x*y)) := by convert dvd using 1; ring
    exact (qp.dvd_mul.mp (qm.trans ((Nat.mul_dvd_mul_iff_left pp.pos).mp hh))).resolve_left ne


/-- A witness in the actual graph meeting both cutoff inequalities. -/
theorem cutoff_graph_witness (n : ℕ) (hn : 2^34 ≤ n) (hp : n.minFac^3 ≤ n) :
    ∃ S ∈ graphSets n S.card (vertices n).toFinset,
      50 ≤ CutoffArithmetic.height n ∧
      144*(CutoffArithmetic.height n)^2 ≤ S.card ∧ 576*n ≤ S.card^2 := by
  have prime := Nat.minFac_prime (by omega : n ≠ 1)
  obtain ⟨S,hS,ha⟩ := prime_independent_witness n n.minFac prime (Nat.minFac_dvd _) hp
  refine ⟨S,hS,CutoffArithmetic.scalar_cutoff n S.card n.minFac hn prime ?_ hp ha⟩
  intro q hq
  exact Nat.minFac_le_of_dvd (Nat.prime_of_mem_primeFactors hq).two_le
    (Nat.dvd_of_mem_primeFactors hq)


theorem minFac_cube_of_three_factors (n : ℕ) (hn : n ≠ 0)
    (h : 3 ≤ n.primeFactorsList.length) : n.minFac^3 ≤ n := by
  have aux (l : List ℕ) (lower : ∀ q ∈ l, n.minFac ≤ q) : n.minFac^l.length ≤ l.prod := by
    induction l with
    | nil => simp
    | cons q l ih =>
      simp only [List.length_cons, pow_succ', List.prod_cons]
      exact Nat.mul_le_mul (lower _ (by simp)) (ih (fun t ht => lower t (by simp [ht])))
  apply (Nat.pow_le_pow_right (Nat.minFac_pos n) h).trans

  simpa [Nat.prod_primeFactorsList hn] using aux n.primeFactorsList
    (fun q hq => Nat.minFac_le_of_dvd (Nat.prime_of_mem_primeFactorsList hq).two_le
      (Nat.dvd_of_mem_primeFactorsList hq))

end ZeroDivisors
