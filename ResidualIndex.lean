import Std

namespace ResidualIndex
/-- The sorted manifest is packed by quotient and remainder modulo 2048.
Each digit is the ASCII byte 48+d for a little-endian base-64 digit d. -/
def offsets : ByteArray := (include_str "finite-proof-data"/"page-offsets.txt").toUTF8
def remainders : ByteArray := (include_str "finite-proof-data"/"page-residues.txt").toUTF8

def digit (buf : ByteArray) (i : Nat) := (buf[i]?.getD 0).toNat - 48

def pageStart (p : Nat) :=
  let i := 4*p
  digit offsets i + 64*(digit offsets (i+1) + 64*(digit offsets (i+2) + 64*digit offsets (i+3)))

def lowAt (i : Nat) := digit remainders (2*i) + 64*digit remainders (2*i+1)

def search (low : Nat) : Nat → Nat → Nat → Bool
  | 0, _, _ => false
  | fuel+1, a, b =>
    if a<b then
      let m := (a+b)/2
      let v := lowAt m
      if low=v then true else if low<v then search low fuel a m else search low fuel (m+1) b
    else false

def mem (n : Nat) : Bool :=
  let p := n/2048
  p<117628 && search (n%2048) 12 (pageStart p) (pageStart (p+1))

attribute [local irreducible] pageStart lowAt offsets remainders

private theorem search_witness (low fuel a b : Nat) (h : search low fuel a b = true) :
    ∃ i, a≤i ∧ i<b ∧ lowAt i=low := by
  induction fuel generalizing a b with
  | zero => simp [search] at h
  | succ fuel ih =>
    rw [search] at h
    split at h
    next lt =>
      dsimp only at h
      split at h
      next eq => exact ⟨(a+b)/2,by omega,by omega,eq.symm⟩
      next =>
        split at h
        next => obtain ⟨i,l,r,e⟩ := ih _ _ h; exact ⟨i,l,by omega,e⟩
        next => obtain ⟨i,l,r,e⟩ := ih _ _ h; exact ⟨i,by omega,r,e⟩
    next => contradiction

theorem mem_witness (n : Nat) (h : mem n=true) :
    ∃ i, pageStart (n/2048) ≤ i ∧ i < pageStart (n/2048+1) ∧
      n = 2048*(n/2048)+lowAt i := by
  have ok : search (n%2048) 12 (pageStart (n/2048)) (pageStart (n/2048+1)) = true :=
    (Bool.and_eq_true_iff.mp h).2
  obtain ⟨i,l,r,e⟩ := search_witness _ _ _ _ ok
  exact ⟨i,l,r,by rw [e]; exact (Nat.div_add_mod n 2048).symm⟩
theorem mem_page_bound (n : Nat) (h : mem n = true) : n/2048 < 117628 :=
  of_decide_eq_true (Bool.and_eq_true_iff.mp h).1
end ResidualIndex


