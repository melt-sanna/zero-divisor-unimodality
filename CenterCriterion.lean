import CenterMass
import ShortMass

namespace ZeroDivisors
open Polynomial

/-- The excess over the desired central curvature inequality. It is linear
in the polynomial. We charge only short rows, using their geometric weight. -/
def excess (A k : ℕ) (P : Polynomial ℤ) : ℚ :=
  (P.coeff k:ℚ) - 5*A*(2*(P.coeff k:ℚ)-P.coeff (k-1)-P.coeff (k+1))

private theorem excess_sum (A k : ℕ) (s : List α) (f : α → Polynomial ℤ) :
    excess A k (s.map f).sum = (s.map fun p => excess A k (f p)).sum := by
  induction s with
  | nil => simp [excess]
  | cons a s ih =>
    simp only [List.map_cons,List.sum_cons,← ih]
    simp only [excess,coeff_add,Int.cast_add]; ring

private theorem sum_bound (s : List α) (f g : α → ℚ) (h : ∀ p ∈ s, f p ≤ g p) :
    (s.map f).sum ≤ (s.map g).sum := by
  induction s with
  | nil => simp
  | cons x s ih =>
    simp only [List.map_cons,List.sum_cons]
    exact add_le_add (h x (by simp)) (ih (fun p hp => h p (by simp [hp])))

noncomputable def shiftedRow (j : ℕ) (p : BinRow) := (X:Polynomial ℤ)^j*rowPoly p

theorem shifted_coeff (j k : ℕ) (p : BinRow) : (shiftedRow j p).coeff k =
    if j ≤ k then (p.1.choose (k-j):ℤ) else 0 := by
  simp [shiftedRow, rowPoly,coeff_X_pow_mul',coeff_one_add_X_pow]

theorem group_window (A H k : ℕ) (g : Occupancy)
    (capacity : g.capacity ≤ A) (shift : g.forced+g.sizes.length ≤ H)
    (hH : 50 ≤ H) (hA : 144*H^2 ≤ A)
    (hk₁ : A ≤ 2*k+2*H+4) (hk₂ : 2*k ≤ A+2*H+4) :
    excess A k (groupPoly g) ≤
      ((10*(A:ℚ)+1)*2^(A-3*H))*4^g.sizes.length := by
  let j := g.forced+g.sizes.length
  have group : groupPoly g = ((expandRows g.sizes).map (shiftedRow j)).sum := by
    rw [occupancy_rows,← List.sum_map_mul_left]; rfl
  rw [group,excess_sum]
  let C := (10*(A:ℚ)+1)*2^(A-3*H)
  have pt (p : BinRow) (hp : p ∈ expandRows g.sizes) :
      excess A k (shiftedRow j p) ≤ C*rowWeight p := by
    have ht : g.sizes.sum ≤ A := by unfold Occupancy.capacity at capacity; omega
    have hrow := row_budget _ _ hp
    have jH : j ≤ H := shift
    by_cases hs : p.1+6*H ≤ A
    · let W := (2:ℚ)^(A-3*H)*rowWeight p
      have bound (t : ℕ) : ((shiftedRow j p).coeff t:ℚ) ≤ W := by
        rw [shifted_coeff]
        split
        · dsimp [W]; push_cast; exact short_row_mass A H (t-j) _ _ hp ht hs
        · dsimp [W,rowWeight]; positivity
      have nonneg : (0:ℚ) ≤ (shiftedRow j p).coeff k := by
        rw [shifted_coeff]; split <;> positivity
      have u := bound (k-1)
      have v := bound (k+1)
      have w := bound k
      have pos : (0:ℚ) ≤ 5*A := by positivity
      have h := mul_le_mul_of_nonneg_left (add_le_add u v) pos
      have z := mul_nonneg pos nonneg
      change _ ≤ (10*(A:ℚ)+1)*2^(A-3*H)*rowWeight p
      dsimp [excess] 
      dsimp [W] at w h
      linarith only [h,z,w]
    · obtain ⟨hjk,hkl,h⟩ := Rather.long_window A H p.1 j k hH hA (by omega) (by omega) jH hk₁ hk₂
      have hi : j ≤ k-1 := by omega
      have he₁ : k-1-j = k-j-1 := by omega
      have he₂ : k+1-j = k-j+1 := by omega
      have z : excess A k (shiftedRow j p) ≤ 0 := by
        simp only [excess,shifted_coeff,if_pos (by omega : j≤k),if_pos hi,
          if_pos (by omega : j≤k+1),he₁,he₂,sub_nonpos]
        exact_mod_cast h
      apply z.trans
      dsimp [C,rowWeight]; positivity
  calc
    _ ≤ ((expandRows g.sizes).map (fun p => C*rowWeight p)).sum := sum_bound _ _ _ pt
    _ = C*((expandRows g.sizes).map rowWeight).sum := List.sum_map_mul_left ..
    _ ≤ _ := mul_le_mul_of_nonneg_left (rowWeightSum _) (by dsimp [C]; positivity)

theorem center_budget (A n B d H : ℕ) (han : A ≤ n) (hn : n ≤ 2^B)
    (hH : d+3*B+12 ≤ H) (ht : 3*H ≤ A) :
    2*(A+1)*(10*A+1)*((1+n)*2^d)*4^d*2^(A-3*H) < 2^A := by
  have hpos : 0 < 2^B := by positivity
  have h1 : A+1 ≤ 2^(B+1) := by rw [pow_succ]; omega
  have h2 : 10*A+1 ≤ 2^(B+4) := by rw [pow_add]; norm_num; omega
  have h3 : 1+n ≤ 2^(B+1) := by rw [pow_succ]; omega
  calc
    _ ≤ 2*2^(B+1)*2^(B+4)*(2^(B+1)*2^d)*4^d*2^(A-3*H) := by gcongr
    _ = 2^(1+(B+1)+(B+4)+(B+1)+d+2*d+(A-3*H)) := by
      rw [show 4=2^2 by decide,← pow_mul]
      simp only [pow_add,pow_one]; ring
    _ < _ := Nat.pow_lt_pow_right (by decide) (by omega)

theorem center_concave (n A d B H k : ℕ) (hn : 0<n) (alpha : A=graphAlpha n)
    (han : A ≤ n) (bits : n ≤ 2^B) (t : (properOrders n).length ≤ d)
    (height : d+3*B+12 ≤ H) (hH : 50 ≤ H) (hA : 144*H^2 ≤ A)
    (hk₁ : A ≤ 2*k+2*H+4) (hk₂ : 2*k ≤ A+2*H+4) :
    (blockPoly n (vertices n).toFinset).coeff (k-1)
      + (blockPoly n (vertices n).toFinset).coeff (k+1)
       < 2*(blockPoly n (vertices n).toFinset).coeff k := by
  let V := (vertices n).toFinset
  let L := properOrders n
  let G := occupancyGroups n L
  let P := blockPoly n V
  let M := ((10*(A:ℚ)+1)*2^(A-3*H))*4^d
  have bound (g : Occupancy) (hg : g ∈ G) : excess A k (groupPoly g) ≤ M := by
    have lo := minimum_le_orders n L g hg
    change g.forced+g.sizes.length ≤ (properOrders n).length at lo
    have w := group_window A H k g (alpha ▸ group_capacity_le_alpha n hn g hg) (by omega)
      hH hA hk₁ hk₂
    apply w.trans
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    exact pow_le_pow_right₀ (by norm_num) (by omega)
  have nd : L.Nodup := by dsimp [L,properOrders]; exact List.nodup_range.filter _
  have cnt : G.length ≤ (1+n)*2^d := by
    apply (group_count_bound n L).trans
    have hc := (cliqueWeight_bound n hn L nd).trans (Nat.sqrt_le_self n)
    gcongr; decide
  have ex : excess A k P ≤ (G.length:ℚ)*M := by
    have eq : P=groupSum G := graph_group_expansion n hn
    rw [eq,groupSum,excess_sum]
    apply le_trans (sum_bound G _ (fun _ => M) bound)
    simp
  have aBig : 3*H ≤ A := by nlinarith [Nat.zero_le ((H-1)^2)]
  have loss := center_budget A n B d H han bits height aBig
  have hb : 2*(4*(H+3)+2)*(H+3) ≤ A := by
    nlinarith [Nat.zero_le ((H-1)^2),show 50*H ≤ H*H from Nat.mul_le_mul_right H hH]
  have mid := Rather.nearMiddleMass A k (H+3) (by omega) (by omega) (by omega) hb
  have orig := alpha_choose_le n k
  rw [← alpha] at orig
  have middle : 2^A ≤ 2*(A+1)*graphCount n k V :=
    mid.trans (Nat.mul_le_mul_left _ orig)
  have const : (G.length:ℚ)*M < (P.coeff k:ℚ) := by
    change _ < ((blockPoly n V).coeff k:ℚ)
    rw [blockPoly_coeff]
    push_cast
    have small : ((1+n)*2^d)*(10*A+1)*2^(A-3*H)*4^d < graphCount n k V := by
      apply Nat.lt_of_mul_lt_mul_left (a := 2*(A+1))
      calc
        _ = 2*(A+1)*(10*A+1)*((1+n)*2^d)*4^d*2^(A-3*H) := by ring
        _ < _ := loss.trans_le middle
    have c : G.length*(10*A+1)*2^(A-3*H)*4^d < graphCount n k V :=
      lt_of_le_of_lt (by gcongr) small
    dsimp [M]
    norm_cast
    nlinarith only [c]
  have z := ex.trans_lt const
  change _ < 2*P.coeff k
  have hapos : (0:ℚ)<A := by exact_mod_cast (show 0 < A by omega)
  have pos : (0:ℚ) < 5*A := by positivity
  unfold excess at z
  have pc : 0 < (2*(P.coeff k:ℚ) - P.coeff (k-1)-P.coeff (k+1)) :=
    pos_of_mul_pos_right (by linarith only [z] : 0 < (5*(A:ℚ))*_) pos.le
  exact_mod_cast (show (P.coeff (k-1):ℚ) + P.coeff (k+1) < 2*P.coeff k by linarith only [pc])

private theorem coeff_list (s : List α) (f : α → Polynomial ℤ) (k : ℕ) :
    (s.map f).sum.coeff k = (s.map (fun t => (f t).coeff k)).sum := by
  induction s with
  | nil => simp
  | cons t ts ih => simp [ih]

private theorem sum_bound_int (s : List α) (f g : α → ℤ) (h : ∀ p ∈ s, f p ≤ g p) :
    (s.map f).sum ≤ (s.map g).sum := by
  induction s with
  | nil => simp
  | cons x s ih =>
    simp only [List.map_cons,List.sum_cons]
    exact add_le_add (h x (by simp)) (ih (fun p hp => h p (by simp [hp])))

theorem graph_upper_tail (n k d : ℕ) (hn : 0<n) (t : (properOrders n).length ≤ d)
    (hk : graphAlpha n + d ≤ 2*k) : coefficient n (k+1) ≤ coefficient n k := by
  let G := occupancyGroups n (properOrders n)
  have groupdown (g : Occupancy) (hg : g∈G) : (groupPoly g).coeff (k+1) ≤ (groupPoly g).coeff k := by
    let j := g.forced+g.sizes.length
    have eq : groupPoly g = ((expandRows g.sizes).map (shiftedRow j)).sum := by
      rw [occupancy_rows,← List.sum_map_mul_left]; rfl
    rw [eq,coeff_list,coeff_list]
    apply sum_bound_int
    intro p hp
    have jle := minimum_le_orders n _ g hg
    change j ≤ _ at jle
    have cap := group_capacity_le_alpha n hn g hg
    unfold Occupancy.capacity at cap
    have hb := row_budget _ _ hp
    have deg : p.1+j ≤ graphAlpha n := by dsimp [j]; omega
    have jk : j ≤ k := by omega
    simp only [shifted_coeff,if_pos jk, if_pos (by omega : j ≤ k+1)]
    rw [show k+1-j=(k-j)+1 by omega]
    have hs := Rather.chooseSlope p.1 (k-j)
    have fac : (p.1:ℤ)-2*(k-j : ℕ)-1 ≤ 0 := by omega
    have sign := mul_nonpos_of_nonpos_of_nonneg fac (Int.natCast_nonneg (p.1.choose (k-j)))
    rw [← hs] at sign
    have := nonpos_of_mul_nonpos_right sign (by positivity)
    omega
  have all : (groupSum G).coeff (k+1) ≤ (groupSum G).coeff k := by
    simp only [groupSum,coeff_list]
    exact sum_bound_int _ _ _ groupdown
  change (groupSum (occupancyGroups n (properOrders n))).coeff (k+1) ≤ _ at all
  rw [← graph_group_expansion n hn] at all
  simpa only [blockPoly_coeff,graphCount_eq_coefficient,Int.ofNat_le] using all

/-- This glues the three overlapping ranges. No particular central step is
assumed to be the peak, and all flat steps and the zero tail are allowed. -/
theorem glue_ranges (f : ℕ → ℤ) (A H d : ℕ) (hd : d ≤ H)
    (left : ∀ k, 2*k+2*H ≤ A → f k ≤ f (k+1))
    (center : ∀ k, A ≤ 2*k+2*H+4 → 2*k ≤ A+2*H+4 →
      f (k-1)+f (k+1) ≤ 2*f k)
    (right : ∀ k, A+d ≤ 2*k → f (k+1) ≤ f k) :
    ∀ i j, i ≤ j → f (i+1) < f i → f (j+1) ≤ f j := by
  intro i j hij drop
  induction j, hij using Nat.le_induction with
  | base => omega
  | succ j hij ih =>
    by_cases in_tail : A+d ≤ 2*(j+1)
    · exact right _ in_tail
    · have hlow : ¬(2*i+2*H ≤ A) := fun e => (not_lt_of_ge (left i e)) drop
      have c := center (j+1) (by omega) (by omega)
      simp only [Nat.add_sub_cancel] at c
      omega

end ZeroDivisors
