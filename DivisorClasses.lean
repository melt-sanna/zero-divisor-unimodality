import ZeroDivisors
import Mathlib.Data.Nat.Totient

namespace ZeroDivisors

/-- Additive order of the residue of a modulo a positive modulus. -/
def orderClass (n a : ℕ) : ℕ := n / n.gcd a

theorem product_dvd_iff_class (n a b : ℕ) (hn : 0 < n) :
    n ∣ a*b ↔ orderClass n a ∣ b := by
  let g := n.gcd a
  have hg : 0 < g := Nat.gcd_pos_of_pos_left a hn
  have prod : g * orderClass n a = n := Nat.mul_div_cancel' (Nat.gcd_dvd_left n a)
  calc
    n ∣ a*b ↔ n ∣ g*b := Nat.dvd_gcd_mul_iff_dvd_mul.symm
    _ ↔ g * orderClass n a ∣ g*b := by rw [prod]
    _ ↔ orderClass n a ∣ b := Nat.mul_dvd_mul_iff_left hg

theorem product_dvd_iff_class_product (n a b : ℕ) (hn : 0 < n) :
    n ∣ a*b ↔ orderClass n a * orderClass n b ∣ n := by
  have hd := Nat.div_dvd_of_dvd (Nat.gcd_dvd_left n a)
  rw [product_dvd_iff_class _ _ _ hn]
  have h : n / orderClass n b = n.gcd b := by
    exact Nat.div_div_self (Nat.gcd_dvd_left n b) hn.ne'
  have hb : orderClass n b ∣ n := Nat.div_dvd_of_dvd (Nat.gcd_dvd_left n b)
  rw [Nat.mul_comm, ← Nat.dvd_div_iff_mul_dvd hb,h]
  exact ⟨Nat.dvd_gcd hd, fun hdiv => Nat.dvd_trans hdiv (Nat.gcd_dvd_right n b)⟩

theorem vertex_iff_gcd (n a : ℕ) (hn : 0<n) :
    a ∈ vertices n ↔ a < n ∧ a ≠ 0 ∧ 1 < n.gcd a := by
  rw [mem_vertices_iff]
  refine and_congr_right fun _ => and_congr_right fun _ => ?_
  constructor
  · rintro ⟨b,hb,hb0,h⟩
    have hh := (product_dvd_iff_class n a b hn).mp (Nat.dvd_of_mod_eq_zero h)
    by_contra! small
    have pos := Nat.gcd_pos_of_pos_left a hn
    have one : n.gcd a = 1 := by omega
    simp [orderClass,one] at hh
    exact (Nat.not_dvd_of_pos_of_lt (by omega) hb) hh
  · intro hg
    refine ⟨orderClass n a, Nat.div_lt_self hn hg, ?_, ?_⟩
    · exact (Nat.div_pos (Nat.le_of_dvd hn (Nat.gcd_dvd_left n a)) (by omega)).ne'
    · exact Nat.mod_eq_zero_of_dvd ((product_dvd_iff_class _ _ _ hn).mpr dvd_rfl)

theorem class_size (n g : ℕ) (hn : 0<n) (hg : g ∣ n) (hlo : 1<g) (hhi : g<n) :
    ((vertices n).toFinset.filter (fun a => n.gcd a = g)).card = (n/g).totient := by
  rw [Nat.totient_div_of_dvd hg]
  congr 1
  ext a
  simp only [Finset.mem_filter,List.mem_toFinset,Finset.mem_range,vertex_iff_gcd _ _ hn]
  constructor
  · rintro ⟨⟨ha,_,_⟩,eq⟩; exact ⟨ha,eq⟩
  · rintro ⟨ha,eq⟩
    refine ⟨⟨ha,?_,eq ▸ hlo⟩,eq⟩
    rintro rfl
    simp at eq
    omega

end ZeroDivisors
