import CenterCriterion
import CutoffWitness
import SmallShapes

namespace ZeroDivisors

theorem orders_le_divisors (n : ℕ) (hn : 0<n) :
    (properOrders n).length ≤ n.divisors.card := by
  have nd : (properOrders n).Nodup := List.nodup_range.filter _
  rw [← List.toFinset_card_of_nodup nd]
  apply Finset.card_le_card
  intro s hs
  simp [properOrders] at hs
  exact Nat.mem_divisors.mpr ⟨hs.2.2,by omega⟩

/-- A dimension and divisor-count criterion for the literal conjecture.
All three slope regions are proved on the coefficients of the original graph. -/
theorem sufficient (n B H : ℕ) (hn : 0<n) (bits : n≤2^B)
    (height : (properOrders n).length+3*B+12 ≤ H) (hH : 50≤H)
    (hA : 144*H^2 ≤ graphAlpha n) (hsqrt : 24*n.sqrt ≤ graphAlpha n) :
    Unimodal (coefficients n) := by
  let f : ℕ → ℤ := fun k => coefficient n k
  have up (k : ℕ) (hk : 2*k+2*H ≤ graphAlpha n) : f k ≤ f (k+1) := by
    have h := graph_increasing_to_center n B H k hn hH bits (by omega) hA hsqrt hk
    dsimp [f]; omega
  have mid (k : ℕ) (lo : graphAlpha n ≤ 2*k+2*H+4) (hi : 2*k ≤ graphAlpha n+2*H+4) :
      f (k-1)+f (k+1) ≤ 2*f k := by
    have h := center_concave n (graphAlpha n) (properOrders n).length B H k hn rfl
      (graphAlpha_le_n n) bits le_rfl height hH hA lo hi
    simp only [literal_coeff] at h
    exact h.le
  have down (k : ℕ) (hk : graphAlpha n+(properOrders n).length ≤ 2*k) : f (k+1) ≤ f k := by
    dsimp [f]; exact_mod_cast graph_upper_tail n k _ hn le_rfl hk
  have glue := glue_ranges f (graphAlpha n) H (properOrders n).length (by omega) up mid down
  apply unimodal_of_steps
  intro i j ij drop
  have h := glue i j ij.le (by dsimp [f]; exact_mod_cast drop)
  exact_mod_cast (show (coefficient n (j+1):ℤ) ≤ coefficient n j from h)

theorem large_modulus_unimodal (n : ℕ) (hn : 2^34≤n) : Unimodal (coefficients n) := by
  by_cases small : n.primeFactorsList.length ≤ 2
  · exact at_most_two_unimodal n (by omega) small
  have pos : 0<n := by omega
  have hp := minFac_cube_of_three_factors n (by omega) (by omega)
  obtain ⟨S,hS,hh,ha,hQ⟩ := cutoff_graph_witness n hn hp
  have inAll : S ∈ allGraphSets n (vertices n).toFinset := by
    obtain ⟨sub,ok⟩ := Finset.mem_filter.mp hS
    exact Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr (Finset.mem_powersetCard.mp sub).1,ok⟩
  have card : S.card ≤ graphAlpha n := Finset.le_sup (f:=Finset.card) inAll
  have root : 24*n.sqrt ≤ S.card := by
    have hsq := Nat.sqrt_le n
    nlinarith only [hsq,hQ,sq_nonneg (S.card:ℤ)]
  apply sufficient n (n.log2+1) (CutoffArithmetic.height n) pos Nat.lt_log2_self.le _ hh
    (ha.trans card) (root.trans card)
  have h := orders_le_divisors n pos
  unfold CutoffArithmetic.height
  omega

end ZeroDivisors
