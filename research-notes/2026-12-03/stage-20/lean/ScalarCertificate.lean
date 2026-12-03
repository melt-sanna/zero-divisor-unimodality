import Mathlib.Algebra.Ring.MinimalAxioms
import Std

namespace LiteralRingGraph

variable {R : Type} [CommRing R] [DecidableEq R]

/-- A complete duplicate-free listing supplies executable finite quantification. -/
structure Listing (α : Type) where
  elems : List α
  nodup : elems.Nodup
  complete : ∀ x, x ∈ elems

def vertices (u : Listing R) : List R :=
  u.elems.filter fun a => decide (a ≠ 0) && u.elems.any (fun b => decide (b ≠ 0 ∧ a * b = 0))

theorem mem_vertices (u : Listing R) (a : R) :
    a ∈ vertices u ↔ a ≠ 0 ∧ ∃ b : R, b ≠ 0 ∧ a * b = 0 := by
  simp [vertices, List.any_eq_true, u.complete]

/-- Include a head only when it is compatible with the entire chosen tail. -/
def choices : List R → List (List R)
  | [] => [[]]
  | a :: xs =>
    let rest := choices xs
    rest ++ (rest.filter (fun s => s.all (fun b => decide (a * b ≠ 0)))).map (a :: ·)

theorem mem_choices (s xs : List R) :
    s ∈ choices xs ↔ s.Sublist xs ∧ s.Pairwise (fun a b => a * b ≠ 0) := by
  induction xs generalizing s with
  | nil => cases s <;> simp [choices]
  | cons a xs ih =>
    simp only [choices, List.mem_append, List.mem_map, List.mem_filter,
      List.all_eq_true, decide_eq_true_eq, ih]
    constructor
    · rintro (⟨h, p⟩ | ⟨t, ⟨⟨h,p⟩,q⟩,rfl⟩)
      · exact ⟨h.cons _,p⟩
      · exact ⟨h.cons_cons _,List.pairwise_cons.mpr ⟨q,p⟩⟩
    · rintro ⟨h,p⟩
      cases h with
      | cons _ h => exact Or.inl ⟨h,p⟩
      | cons_cons _ h =>
        obtain ⟨q,r⟩ := List.pairwise_cons.mp p
        exact Or.inr ⟨_,⟨⟨h,r⟩,q⟩,rfl⟩

theorem choices_nodup (xs : List R) (h : xs.Nodup) : (choices xs).Nodup := by
  induction xs with
  | nil => simp [choices]
  | cons a xs ih =>
    obtain ⟨absent, tail⟩ := List.nodup_cons.mp h
    have unique := ih tail
    apply List.pairwise_append.mpr
    refine ⟨unique,(unique.filter _).map _ (fun x y ne eq => ne (List.cons.inj eq).2),?_⟩
    intro s hs t ht eq
    obtain ⟨v,_,hv⟩ := List.mem_map.mp ht
    exact absent (((mem_choices s xs).mp hs).1.subset (by rw [eq,←hv]; simp))

def independentSets (u : Listing R) := choices (vertices u)

theorem independentSets_nodup (u : Listing R) : (independentSets u).Nodup :=
  choices_nodup _ (u.nodup.filter _)

/-- Sublists of a duplicate-free universe with the same membership are equal. -/
private theorem sublist_ext {α : Type} {s t xs : List α} (hs : s.Sublist xs)
    (ht : t.Sublist xs) (hx : xs.Nodup) (hm : ∀ a, a ∈ s ↔ a ∈ t) : s = t := by
  induction xs generalizing s t with
  | nil => simp_all
  | cons a xs ih =>
    obtain ⟨absent, tail⟩ := List.nodup_cons.mp hx
    cases hs with
    | cons _ hs =>
      cases ht with
      | cons _ ht => exact ih hs ht tail hm
      | cons_cons _ ht => exact False.elim (absent (hs.subset ((hm a).mpr (by simp))))
    | cons_cons _ hs =>
      cases ht with
      | cons _ ht => exact False.elim (absent (ht.subset ((hm a).mp (by simp))))
      | cons_cons _ ht =>
        congr 1
        apply ih hs ht tail
        intro b
        by_cases e : b = a
        · subst b
          exact ⟨fun h => (absent (hs.subset h)).elim, fun h => (absent (ht.subset h)).elim⟩
        · simpa [e] using hm b

/-- Every independent subset has exactly one representation in the count. -/
theorem independent_subset_once (u : Listing R) (P : R → Prop) [DecidablePred P]
    (hv : ∀ a, P a → a ∈ vertices u)
    (hi : ∀ a b, P a → P b → a ≠ b → a * b ≠ 0) :
    ∃! s, s ∈ independentSets u ∧ ∀ a, a ∈ s ↔ P a := by
  let xs := vertices u
  let s := xs.filter (fun x => decide (P x))
  have hxs : xs.Nodup := u.nodup.filter _
  have hs : s.Sublist xs := List.filter_sublist
  have hm (a : R) : a ∈ s ↔ P a := by
    simp only [s, List.mem_filter, decide_eq_true_eq]
    exact ⟨And.right, fun h => ⟨hv a h,h⟩⟩
  refine ⟨s, ⟨(mem_choices _ _).mpr ⟨hs,?_⟩,hm⟩,?_⟩
  · have hn : s.Nodup := hs.nodup hxs
    exact hn.imp_of_mem (fun ha hb ne => hi _ _ ((hm _).mp ha) ((hm _).mp hb) ne)
  · intro t ht
    exact sublist_ext ((mem_choices _ _).mp ht.1).1 hs hxs (fun a => (ht.2 a).trans (hm a).symm)

def coefficient (u : Listing R) (k : Nat) : Nat :=
  ((independentSets u).filter (fun s => s.length == k)).length

end LiteralRingGraph

namespace Scalar128
open LiteralRingGraph

structure E where
  bits : Fin 128
  deriving DecidableEq

instance (p : E → Prop) [DecidablePred p] : Decidable (∀ x, p x) :=
  decidable_of_iff (∀ i : Fin 128, p ⟨i⟩) ⟨fun h ⟨i⟩ => h i, fun h i => h ⟨i⟩⟩

def pack (n : Nat) : E := ⟨Fin.ofNat 128 n⟩
instance : Zero E := ⟨pack 0⟩
instance : One E := ⟨pack 1⟩
instance : Neg E := ⟨id⟩
instance : Add E := ⟨fun a b => pack (a.bits.val ^^^ b.bits.val)⟩

/-- Bit 0 is the scalar, bits 1 through 5 are the vector, and bit 6 is the socle. -/
def multiply (a b : E) : E :=
  let x := a.bits.val
  let y := b.bits.val
  let common := (x &&& y) / 2
  let parity := (common ^^^ (common / 2) ^^^ (common / 4) ^^^ (common / 8) ^^^ (common / 16)) % 2
  pack (((x % 2) * y) ^^^ ((y % 2) * (x - x % 2)) ^^^ (64 * parity))

instance : Mul E := ⟨multiply⟩
instance : CommRing E := CommRing.ofMinimalAxioms
  (by native_decide) (by native_decide) (by native_decide)
  (by native_decide) (by native_decide) (by native_decide) (by native_decide)

def ringListing : Listing E where
  elems := (List.finRange 128).map E.mk
  nodup := by native_decide
  complete := by native_decide

theorem vertex_count : (vertices ringListing).length = 63 := by native_decide

theorem counts : coefficient ringListing 6 = 1620 ∧ coefficient ringListing 7 = 120 ∧
    coefficient ringListing 8 = 15 := by native_decide

theorem strict_failure : coefficient ringListing 7 ^ 2 <
    coefficient ringListing 6 * coefficient ringListing 8 := by
  rw [counts.1, counts.2.1, counts.2.2]
  decide

/-- The range through degree eight is exhaustive by the size bound below. -/
theorem coefficient_profile :
    (List.range 9).map (coefficient ringListing) = [1,63,976,4960,8700,6192,1620,120,15] := by
  native_decide

theorem maximum_degree : (independentSets ringListing).all (fun s => decide (s.length ≤ 8)) = true := by
  native_decide

#print axioms Scalar128.strict_failure
end Scalar128
