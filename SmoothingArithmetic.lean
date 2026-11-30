import Smoothing
import DivisorClasses

namespace ZeroDivisors

theorem unimodal_of_peak (n mode : ℕ)
    (peak : ∀ k, (k < mode → coefficient n k ≤ coefficient n (k+1)) ∧
      (mode ≤ k → coefficient n (k+1) ≤ coefficient n k)) : Unimodal (coefficients n) := by
  intro i j ij drop
  have get (k : ℕ) (hk : k < (vertices n).length+1) :
      (coefficients n)[k]! = coefficient n k := by
    have bound : k < (coefficients n).length := by simpa [coefficients] using hk
    rw [getElem!_pos (coefficients n) k bound]
    simp [coefficients]
  have hi := i.isLt
  have hj := j.isLt
  simp [coefficients] at hi hj
  rw [get _ (by omega),get _ (by omega)] at drop
  rw [get _ (by omega),get _ (by omega)]
  exact (peak _).2 (by have h := (peak i.val).1; change i.val < j.val at ij; omega)

def multiples (a b : ℕ) := (Finset.range (b-1)).image (fun i => a*(i+1))

theorem card_muls (a b : ℕ) (ha : 0<a) : (multiples a b).card=b-1 := by
  rw [multiples,Finset.card_image_of_injective,Finset.card_range]
  intro i j eq
  exact Nat.succ.inj (Nat.eq_of_mul_eq_mul_left ha eq)

theorem mem_muls (a b x : ℕ) (ha : 0<a) :
    x ∈ multiples a b ↔ 0<x ∧ x<a*b ∧ a ∣ x := by
  constructor
  · intro h
    obtain ⟨i,hi,rfl⟩ := Finset.mem_image.mp h
    have := Finset.mem_range.mp hi
    exact ⟨Nat.mul_pos ha (by omega), Nat.mul_lt_mul_of_pos_left (by omega) ha, dvd_mul_right _ _⟩
  · rintro ⟨pos,lt,i,rfl⟩
    have ib := (Nat.mul_lt_mul_left ha).mp lt
    have ip : 0 < i := by by_contra! h; simp [Nat.eq_zero_of_le_zero h] at pos
    exact Finset.mem_image.mpr ⟨i-1,Finset.mem_range.mpr (by omega),by congr 1; omega⟩

theorem large_prime_unimodal (m P : ℕ) (hm : 2≤m) (prime : P.Prime) (big : 3*m≤P) :
    Unimodal (coefficients (m*P)) := by
  let V := (vertices (m*P)).toFinset
  let U := V.filter fun a => ¬ P ∣ a
  let W := V.filter fun a => P ∣ a
  have hP := prime.pos
  have hn : 0<m*P := Nat.mul_pos (by omega) hP
  have partition : U∪W=V := by ext; simp [U,W]; tauto
  have disj : Disjoint U W := by
    apply Finset.disjoint_left.mpr
    intro x hx hw
    exact (Finset.mem_filter.mp hx).2 (Finset.mem_filter.mp hw).2
  have wc : W.card ≤ m-1 := by
    rw [← card_muls P m hP]
    apply Finset.card_le_card
    intro x hx
    obtain ⟨hv,pd⟩ := Finset.mem_filter.mp hx
    have h := (vertex_iff_gcd _ _ hn).mp (List.mem_toFinset.mp hv)
    exact (mem_muls _ _ _ hP).mpr ⟨by omega,by simpa [mul_comm] using h.1,pd⟩
  apply unimodal_of_peak (m*P) (U.card/2)
  apply Smoothing.zero_divisor_peak _ _ W partition disj
  · intro x hx y hy _ h
    have d := (dvd_mul_left P m).trans (Nat.dvd_of_mod_eq_zero h)
    exact prime.not_dvd_mul (Finset.mem_filter.mp hx).2 (Finset.mem_filter.mp hy).2 d
  · intro y hy
    have yd := (Finset.mem_filter.mp hy).2
    have counted : multiples m P ⊆ U.filter (fun x => x ≠ y ∧ (x*y)%(m*P)=0) := by
      intro x hx
      obtain ⟨i,hi,rfl⟩ := Finset.mem_image.mp hx
      have hi' := Finset.mem_range.mp hi
      have il : i+1<P := by omega
      have ip : 0 < i+1 := by omega
      have xp := prime.not_dvd_mul (Nat.not_dvd_of_pos_of_lt (by omega : 0<m) (by omega : m<P))
        (Nat.not_dvd_of_pos_of_lt ip il)
      have vert := (vertex_iff_gcd (m*P) (m*(i+1)) hn).mpr
        ⟨Nat.mul_lt_mul_of_pos_left il (by omega),Nat.mul_ne_zero (by omega) (by omega),
          by have h := Nat.le_of_dvd (Nat.gcd_pos_of_pos_left (m*(i+1)) hn)
                 (Nat.dvd_gcd (dvd_mul_right m P) (dvd_mul_right m (i+1)))
             omega⟩
      refine Finset.mem_filter.mpr ⟨Finset.mem_filter.mpr ⟨List.mem_toFinset.mpr vert,xp⟩,
        (fun eq => xp (eq ▸ yd)),Nat.mod_eq_zero_of_dvd ?_⟩
      obtain ⟨j,rfl⟩ := yd
      exact ⟨(i+1)*j,by ring⟩
    have h := Finset.card_le_card counted
    rw [card_muls m P (by omega)] at h
    omega



def properClasses (n : ℕ) := n.divisors.filter fun g => 1<g ∧ g<n
def classVertices (n : ℕ) (C : Finset ℕ) :=
  (vertices n).toFinset.filter fun x => n.gcd x ∈ C

theorem classVertices_card (n : ℕ) (hn : 0<n) (C : Finset ℕ) (valid : C ⊆ properClasses n) :
    (classVertices n C).card = ∑ g ∈ C,(n/g).totient := by
  have maps : ((classVertices n C : Finset ℕ) : Set ℕ).MapsTo (n.gcd ·) C :=
    fun _ hx => (Finset.mem_filter.mp hx).2
  rw [Finset.card_eq_sum_card_fiberwise maps]
  apply Finset.sum_congr rfl
  intro g hg
  obtain ⟨dg,lo,hi⟩ := Finset.mem_filter.mp (valid hg)
  rw [← class_size n g hn (Nat.mem_divisors.mp dg).1 lo hi]
  congr 1; ext x; simp [classVertices]; grind

private theorem vertex_class (n x : ℕ) (hn : 0<n) (hx : x ∈ (vertices n).toFinset) :
    n.gcd x ∈ properClasses n := by
  obtain ⟨lt,ne,g⟩ := (vertex_iff_gcd _ _ hn).mp (List.mem_toFinset.mp hx)
  exact Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨Nat.gcd_dvd_left _ _,hn.ne'⟩,
    g,(Nat.le_of_dvd (Nat.pos_of_ne_zero ne) (Nat.gcd_dvd_right _ _)).trans_lt lt⟩

theorem outside_degree_eq (n : ℕ) (hn : 0<n) (C : Finset ℕ) (valid : C ⊆ properClasses n)
    (y : ℕ) (out : n.gcd y ∉ C) :
    ((classVertices n C).filter (fun x => x ≠ y ∧ (x*y)%n=0)).card =
      ∑ g ∈ C.filter (fun g => n ∣ g*n.gcd y),(n/g).totient := by
  rw [← classVertices_card n hn _ ((Finset.filter_subset _ _).trans valid)]
  congr 1
  ext x
  have e : n ∣ n.gcd x*n.gcd y ↔ n ∣ x*y := by
    rw [Nat.dvd_gcd_mul_iff_dvd_mul,mul_comm x (n.gcd y),Nat.dvd_gcd_mul_iff_dvd_mul,mul_comm]
  simp only [classVertices,Finset.mem_filter]
  constructor
  · rintro ⟨⟨v,c⟩,_,h⟩
    exact ⟨v,c,e.mpr (Nat.dvd_of_mod_eq_zero h)⟩
  · rintro ⟨v,c,h⟩
    exact ⟨⟨v,c⟩,fun eq => out (eq ▸ c),Nat.mod_eq_zero_of_dvd (e.mp h)⟩

theorem class_certificate_unimodal (n : ℕ) (hn : 0<n) (C : Finset ℕ)
    (valid : C ⊆ properClasses n)
    (ind : ∀ g ∈ C, ∀ h ∈ C, ¬n ∣ g*h)
    (mass : ∀ h ∈ properClasses n \ C,
      3*(∑ g ∈ properClasses n \ C,(n/g).totient)+2 ≤
        ∑ g ∈ C.filter (fun g => n ∣ g*h),(n/g).totient) : Unimodal (coefficients n) := by
  let U := classVertices n C
  let W := classVertices n (properClasses n \ C)
  have part : U∪W=(vertices n).toFinset := by
    ext x
    simp only [U,W,classVertices,Finset.mem_union,Finset.mem_filter,Finset.mem_sdiff]
    have cls := vertex_class n x hn
    tauto
  have disj : Disjoint U W := by
    apply Finset.disjoint_left.mpr
    intro x hx hw
    exact (Finset.mem_sdiff.mp (Finset.mem_filter.mp hw).2).2 (Finset.mem_filter.mp hx).2
  have equiv (x y : ℕ) : n ∣ n.gcd x*n.gcd y ↔ n ∣ x*y := by
    rw [Nat.dvd_gcd_mul_iff_dvd_mul,mul_comm x (n.gcd y),Nat.dvd_gcd_mul_iff_dvd_mul,mul_comm]
  apply unimodal_of_peak n (U.card/2)
  apply Smoothing.zero_divisor_peak _ _ W part disj
  · intro x hx y hy _ h
    exact ind _ (Finset.mem_filter.mp hx).2 _ (Finset.mem_filter.mp hy).2
      ((equiv x y).mpr (Nat.dvd_of_mod_eq_zero h))
  · intro y hy
    have hyc := (Finset.mem_filter.mp hy).2
    change 3*(classVertices n (properClasses n \ C)).card+2 ≤
      ((classVertices n C).filter (fun x => x ≠ y ∧ (x*y)%n=0)).card
    rw [classVertices_card n hn _ Finset.sdiff_subset,
      outside_degree_eq n hn C valid y (Finset.mem_sdiff.mp hyc).2]
    exact mass _ hyc

end ZeroDivisors


