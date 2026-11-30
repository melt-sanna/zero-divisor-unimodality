import GroupExpansion
import SmoothingArithmetic

namespace ZeroDivisors

/-- Bootstrap the incidence inequality without evaluating binomial coefficients. -/
theorem initial_ratio (N D : ℕ) (a : ℕ → ℕ) (a0 : a 0=1) (a1 : a 1=N)
    (rec : ∀ k, N*a (k+1) ≤ (k+1)*a (k+1)+(k+2)*a (k+2)+D*a k)
    (k : ℕ) (budget : k*(2*N+4*D) ≤ N^2) :
    N*a k ≤ 2*(k+1)*a (k+1) := by
  induction k with
  | zero => simp [a0,a1]; omega
  | succ k ih =>
    have prev := ih (by nlinarith)
    have step := rec k
    by_cases nz : N=0
    · simp [nz]
    have B : 2*(k+1)*N + 4*D*(k+1) ≤ N^2 := by nlinarith
    have scaled : N*(N*a (k+1)) ≤ N*(2*(k+2)*a (k+2)) := by
      nlinarith only [Nat.mul_le_mul_left (2*N) step,
        Nat.mul_le_mul_left (2*D) prev,Nat.mul_le_mul_right (a (k+1)) B]
    exact Nat.le_of_mul_le_mul_left scaled (Nat.pos_of_ne_zero nz)

theorem initial_growth_of_incidence (N D : ℕ) (a : ℕ → ℕ) (a0 : a 0=1) (a1 : a 1=N)
    (rec : ∀ k, N*a (k+1) ≤ (k+1)*a (k+1)+(k+2)*a (k+2)+D*a k)
    (k : ℕ) (budget : k*(2*N+4*D) ≤ N^2) (left : 2*(k+1) ≤ N) : a k ≤ a (k+1) := by
  have h := initial_ratio N D a a0 a1 rec k budget
  exact Nat.le_of_mul_le_mul_left ((Nat.mul_le_mul_right _ left).trans h) (by positivity)



section Incidence
open Smoothing
variable {α : Type*} [DecidableEq α] (V : Finset α) (R : α → α → Prop) [DecidableRel R]

private def containsAt (k : ℕ) (x : α) := (sets R V k).filter (fun X => x ∈ X)
def badNeighbors (x : α) := V.filter (fun y => ¬R x y)
def totalDegree := ∑ x ∈ V,(badNeighbors V R x).card

private theorem contains_sum (k : ℕ) :
    (∑ x ∈ V,(containsAt V R k x).card) = k*(sets R V k).card := by
  classical
  simp only [containsAt,Finset.card_filter]
  rw [Finset.sum_comm]
  have each (X : Finset α) (hx : X ∈ sets R V k) :
      (∑ x ∈ V, if x ∈ X then 1 else 0) = k := by
    obtain ⟨sub,len⟩ := Finset.mem_powersetCard.mp (Finset.mem_filter.mp hx).1
    rw [← Finset.card_filter]
    have e : V.filter (fun x => x ∈ X) = X := by ext; simp; tauto
    rwa [e]
  rw [Finset.sum_congr rfl each]; simp [mul_comm]

private theorem vertex_incidence (symm : ∀ a b, R a b → R b a) (refl : ∀ a, R a a)
    (k : ℕ) (x : α) (hx : x∈V) :
    (sets R V (k+1)).card ≤ (containsAt V R (k+1) x).card +
      (containsAt V R (k+2) x).card + (badNeighbors V R x).card*(sets R V k).card := by
  classical
  let G := (containsAt V R (k+2) x).image (fun T => T.erase x)
  let B := (badNeighbors V R x).biUnion (fun y => (sets R V k).image (insert y))
  have cover : sets R V (k+1) ⊆ (containsAt V R (k+1) x ∪ G) ∪ B := by
    intro X hX
    obtain ⟨hr,ok⟩ := Finset.mem_filter.mp hX
    obtain ⟨sub,len⟩ := Finset.mem_powersetCard.mp hr
    by_cases xi : x∈X
    · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_filter.mpr ⟨hX,xi⟩))
    by_cases clean : ∀ y∈X, R x y
    · apply Finset.mem_union_left
      apply Finset.mem_union_right
      refine Finset.mem_image.mpr ⟨insert x X,?_,Finset.erase_insert xi⟩
      apply Finset.mem_filter.mpr
      refine ⟨Finset.mem_filter.mpr ⟨Finset.mem_powersetCard.mpr ⟨Finset.insert_subset hx sub,?_⟩,?_⟩,
        Finset.mem_insert_self _ _⟩
      · simp [xi,len]
      · intro a ha b hb
        rcases Finset.mem_insert.mp ha with ea|haX <;> rcases Finset.mem_insert.mp hb with eb|hbX
        · simpa [ea,eb] using refl x
        · simpa [ea] using clean b hbX
        · simpa [eb] using symm _ _ (clean a haX)
        · exact ok _ haX _ hbX
    · push Not at clean
      obtain ⟨y,hy,bad⟩ := clean
      apply Finset.mem_union_right
      apply Finset.mem_biUnion.mpr
      refine ⟨y,Finset.mem_filter.mpr ⟨sub hy,bad⟩,Finset.mem_image.mpr ⟨X.erase y,?_,
        Finset.insert_erase hy⟩⟩
      apply Finset.mem_filter.mpr
      refine ⟨Finset.mem_powersetCard.mpr ⟨(Finset.erase_subset _ _).trans sub,?_⟩,
        fun a ha b hb => ok a (Finset.mem_of_mem_erase ha) b (Finset.mem_of_mem_erase hb)⟩
      simp [Finset.card_erase_of_mem hy,len]
  have g : G.card ≤ (containsAt V R (k+2) x).card := Finset.card_image_le
  have b : B.card ≤ (badNeighbors V R x).card*(sets R V k).card := by
    apply Finset.card_biUnion_le.trans
    calc
      _ ≤ ∑ _y ∈ badNeighbors V R x, (sets R V k).card :=
        Finset.sum_le_sum (fun _ _ => Finset.card_image_le)
      _ = _ := by simp
  have first := Finset.card_le_card cover
  have sec := Finset.card_union_le (containsAt V R (k+1) x ∪ G) B
  have third := Finset.card_union_le (containsAt V R (k+1) x) G
  omega

theorem graph_incidence (symm : ∀ a b, R a b → R b a) (refl : ∀ a, R a a) (k : ℕ) :
    V.card*(sets R V (k+1)).card ≤ (k+1)*(sets R V (k+1)).card+
      (k+2)*(sets R V (k+2)).card+totalDegree V R*(sets R V k).card := by
  have h := Finset.sum_le_sum (vertex_incidence V R symm refl k)
  simpa [Finset.sum_add_distrib,contains_sum,← Finset.sum_mul,totalDegree] using h

end Incidence


def compatible (n x y : ℕ) : Prop := x ≠ y → x*y%n ≠ 0
instance (n : ℕ) : DecidableRel (compatible n) := fun x y => by unfold compatible; infer_instance

def vertexCount (n : ℕ) := (vertices n).toFinset.card
def orderDegree (n s : ℕ) := n/s-1-(if s*s ∣ n then 1 else 0)
def degreeSum (n : ℕ) := ∑ s ∈ (properOrders n).toFinset, s.totient*orderDegree n s

theorem local_degree (n x s : ℕ) (hn : 0<n) (hs : validOrder n s)
    (hx : x ∈ (vertices n).toFinset) (ord : orderClass n x = s) :
    (badNeighbors (vertices n).toFinset (compatible n) x).card = orderDegree n s := by
  obtain ⟨sn,sl,_⟩ := hs
  have eq := Nat.mul_div_cancel' sn
  have all : badNeighbors (vertices n).toFinset (compatible n) x = (multiples s (n/s)).erase x := by
    ext y
    have h := product_dvd_iff_class n x y hn
    rw [ord] at h
    simp only [badNeighbors,Finset.mem_filter,List.mem_toFinset,compatible,not_forall,not_not,
      Finset.mem_erase,mem_muls s _ _ (by omega),eq]
    constructor
    · rintro ⟨hv,ne,zero⟩
      obtain ⟨lt,nz,_⟩ := (vertex_iff_gcd _ _ hn).mp hv
      exact ⟨Ne.symm ne,by omega,lt,h.mp (Nat.dvd_of_mod_eq_zero zero)⟩
    · rintro ⟨ne,pos,lt,sy⟩
      exact ⟨(vertex_iff_gcd _ _ hn).mpr ⟨lt,pos.ne',sl.trans_le
        (Nat.le_of_dvd (Nat.gcd_pos_of_pos_left _ hn) (Nat.dvd_gcd sn sy))⟩,
        Ne.symm ne,Nat.mod_eq_zero_of_dvd (h.mpr sy)⟩
  rw [all]
  obtain ⟨lt,nz,_⟩ := (vertex_iff_gcd _ _ hn).mp (List.mem_toFinset.mp hx)
  have self : x ∈ multiples s (n/s) ↔ s*s ∣ n := by
    rw [mem_muls _ _ _ (by omega),eq]
    have h := product_dvd_iff_class n x x hn
    have j := product_dvd_iff_class_product n x x hn
    simp only [ord] at h j
    exact ⟨fun a => j.mp (h.mpr a.2.2),fun a => ⟨by omega,lt,h.mp (j.mpr a)⟩⟩
  by_cases div : s*s ∣ n
  · simp [orderDegree,div,Finset.card_erase_of_mem (self.mpr div),card_muls s _ (by omega : 0<s)]
  · simp [orderDegree,div,Finset.erase_eq_of_notMem (self.not.mpr div),card_muls s _ (by omega : 0<s)]

theorem totalDegree_eq (n : ℕ) (hn : 0<n) :
    totalDegree (vertices n).toFinset (compatible n) = degreeSum n := by
  classical
  have maps : ((vertices n).toFinset : Set ℕ).MapsTo (orderClass n) (properOrders n).toFinset := by
    intro x hx
    obtain ⟨lt,ne,hg⟩ := (vertex_iff_gcd n x hn).mp (List.mem_toFinset.mp hx)
    have d := Nat.gcd_dvd_left n x
    have pos := Nat.gcd_pos_of_pos_left x hn
    have small := (Nat.le_of_dvd (Nat.pos_of_ne_zero ne) (Nat.gcd_dvd_right n x)).trans_lt lt
    have ord : 1 < n/n.gcd x := by
      have e := Nat.mul_div_cancel' d
      by_contra! lo
      have h := Nat.mul_le_mul_left (n.gcd x) lo
      omega
    simp [properOrders,orderClass,Nat.div_lt_self hn hg,Nat.div_dvd_of_dvd d,ord]
  unfold totalDegree degreeSum
  rw [← Finset.sum_fiberwise_of_maps_to maps]
  apply Finset.sum_congr rfl
  intro s hs
  have valid : validOrder n s := by
    simpa [validOrder,properOrders,and_comm,and_left_comm,and_assoc] using hs
  have sz := order_size n s hn valid
  simp only [classUnion,List.mem_singleton] at sz
  calc
    _ = ∑ _x ∈ (vertices n).toFinset.filter (fun x => orderClass n x = s), orderDegree n s := by
      apply Finset.sum_congr rfl
      intro x hx
      exact local_degree n x s hn valid (Finset.mem_filter.mp hx).1 (Finset.mem_filter.mp hx).2
    _ = _ := by simp [sz]


theorem literal_incidence (n k : ℕ) (hn : 0<n) :
    vertexCount n*coefficient n (k+1) ≤ (k+1)*coefficient n (k+1)+
      (k+2)*coefficient n (k+2)+degreeSum n*coefficient n k := by
  have h := graph_incidence (vertices n).toFinset (compatible n)
    (fun x y h ne => by simpa [Nat.mul_comm] using h ne.symm)
    (fun _ ne => False.elim (ne rfl)) k
  rw [totalDegree_eq n hn] at h
  have eq (j : ℕ) : Smoothing.sets (compatible n) (vertices n).toFinset j = graphSets n j (vertices n).toFinset := by
    ext X
    simp [Smoothing.sets,Smoothing.safe,compatible,graphSets]
  simpa only [eq,← graphCount_eq_coefficient,vertexCount,graphCount] using h

private theorem coefficient_small (n k : ℕ) (hk : k≤1) :
    coefficient n k = (vertexCount n).choose k := by
  rw [←graphCount_eq_coefficient,graphCount,vertexCount,←Finset.card_powersetCard]
  congr 1
  apply Finset.filter_true_of_mem
  intro S hs a ha b hb ne
  have len := (Finset.mem_powersetCard.mp hs).2
  have : a=b := Finset.card_le_one.mp (len.le.trans hk) a ha b hb
  exact False.elim (ne this)

theorem initial_growth (n k : ℕ) (hn : 0<n)
    (budget : k*(2*vertexCount n+4*degreeSum n) ≤ (vertexCount n)^2)
    (left : 2*(k+1) ≤ vertexCount n) : coefficient n k ≤ coefficient n (k+1) := by
  exact initial_growth_of_incidence _ _ _ (by simp [coefficient_small n 0 (by decide)])
    (by simp [coefficient_small n 1 (by decide)]) (fun j => literal_incidence n j hn) k budget left



/-- Choosing one item from each of k disjoint q-element blocks. -/
theorem choose_blocks (q k : ℕ) : q^k ≤ (k*q).choose k := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ,Nat.succ_mul,Nat.add_choose_eq,Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
    apply (Nat.mul_le_mul_right q ih).trans
    have h := Finset.single_le_sum (f:=fun i : ℕ => (k*q).choose i*q.choose (k+1-i))
      (fun _ _ => Nat.zero_le _) (show k ∈ Finset.range (k+1+1) by simp)
    simpa using h

theorem endpoint_power (A k e D : ℕ) (fit : k*(4*2^e) ≤ A) (budget : D ≤ k*e) :
    2^D*4^k ≤ A.choose k := by
  calc
    _ ≤ 2^(k*e)*4^k := Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by decide) budget)
    _ = (4*2^e)^k := by rw [mul_pow,Nat.mul_comm k e,pow_mul,mul_comm]
    _ ≤ _ := (choose_blocks _ _).trans (Nat.choose_le_choose k fit)

private theorem step_up (A k : ℕ) (h : 5*k+4 ≤ A) :
    4*A.choose k ≤ A.choose (k+1) := by
  apply Nat.le_of_mul_le_mul_right (c:=k+1) _ (by omega)
  rw [Nat.choose_succ_right_eq]
  nlinarith [Nat.mul_le_mul_left (A.choose k) (show 4*(k+1) ≤ A-k by omega)]

private theorem step_down (A k : ℕ) (h : A ≤ 5*k+4) :
    A.choose (k+1) ≤ 4*A.choose k := by
  apply Nat.le_of_mul_le_mul_right (c:=k+1) _ (by omega)
  rw [Nat.choose_succ_right_eq]
  nlinarith [Nat.mul_le_mul_left (A.choose k) (show A-k ≤ 4*(k+1) by omega)]

theorem endpoints_inside (A lo hi k M : ℕ) (lk : lo ≤ k) (kh : k ≤ hi)
    (l : M*4^lo ≤ A.choose lo) (r : M*4^hi ≤ A.choose hi) : M*4^k ≤ A.choose k := by
  by_cases asc : 5*k ≤ A+1
  · induction k with
    | zero => have e := Nat.eq_zero_of_le_zero lk; simpa [e] using l
    | succ k ih =>
      by_cases eq : lo=k+1
      · simpa [eq] using l
      · have prev := ih (by omega) (by omega) (by omega)
        rw [pow_succ]
        nlinarith [step_up A k (by omega)]
  · induction hi with
    | zero => have e := Nat.eq_zero_of_le_zero kh; simpa [e] using r
    | succ hi ih =>
      by_cases eq : k=hi+1
      · simpa [eq] using r
      · have hh : k ≤ hi := by omega
        apply ih hh
        rw [pow_succ] at r
        nlinarith [step_down A hi (by omega)]

/-- A cheap certificate for a whole middle interval. Only small integer
exponents and endpoint fits are needed; no binomial coefficients are inputs. -/
theorem growth_middle_endpoints (n lo hi k e f D : ℕ) (hn : 0<n)
    (lk : lo≤k) (kh : k≤hi)
    (fit₁ : lo*(4*2^e) ≤ graphAlpha n) (fit₂ : hi*(4*2^f) ≤ graphAlpha n)
    (budget₁ : D ≤ lo*e) (budget₂ : D ≤ hi*f)
    (cost : (hi+2)*2*((1+n.sqrt)*2^(properOrders n).length) < 2^D) :
    coefficient n k < coefficient n (k+1) := by
  have low := endpoint_power _ _ _ _ fit₁ budget₁
  have high := endpoint_power _ _ _ _ fit₂ budget₂
  have eig := endpoints_inside _ _ _ _ _ lk kh low high
  apply graph_growth_mid n k hn
  apply lt_of_lt_of_le _ eig
  have sc := Nat.mul_le_mul_right (2*((1+n.sqrt)*2^(properOrders n).length)) (Nat.add_le_add_right kh 2)
  have h := Nat.mul_lt_mul_of_pos_right (sc.trans_lt (by simpa [Nat.mul_assoc] using cost)) (show 0<4^k by positivity)
  nlinarith only [h]


/-- A graph-prefix certificate with first the final rank of the degree
argument. If first already covers 2H-1 the endpoint condition is vacuous. -/
theorem certified_prefix (n B H first e f D k : ℕ) (hn : 0<n)
    (budget : first*(2*vertexCount n+4*degreeSum n) ≤ (vertexCount n)^2)
    (left : 2*(first+1) ≤ vertexCount n)
    (hh : 2≤H) (hb : n≤2^B) (hd : (properOrders n).length+3*B+4≤H)
    (mid : first+1 ≤ 2*H-1 →
      (first+1)*(4*2^e) ≤ graphAlpha n ∧ (2*H-1)*(4*2^f) ≤ graphAlpha n ∧
      D ≤ (first+1)*e ∧ D ≤ (2*H-1)*f ∧
      ((2*H-1)+2)*2*((1+n.sqrt)*2^(properOrders n).length) < 2^D)
    (covered : k≤first ∨ k≤2*H-1 ∨ 2*k+2*H≤graphAlpha n) :
    coefficient n k ≤ coefficient n (k+1) := by
  by_cases low : k≤first
  · exact initial_growth n k hn ((Nat.mul_le_mul_right _ low).trans budget) (by omega)
  by_cases middle : k≤2*H-1
  · obtain ⟨fit₁,fit₂,b₁,b₂,c⟩ := mid (by omega)
    exact (growth_middle_endpoints n (first+1) _ k e f D hn (by omega) middle
      fit₁ fit₂ b₁ b₂ c).le
  · exact (graph_growth_after_2H_weak n B H k hn hh hb hd (by omega) (by omega)).le

end ZeroDivisors
