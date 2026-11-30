import Std

/-!
Literal finite model of the zero-divisor graph of Z/nZ, for n ≥ 2.
Check with Lean 4.33.1: lean ZeroDivisors.lean
-/
namespace ZeroDivisors

/-- Representatives 1,...,n-1 which annihilate some nonzero representative.
The witness may coincide with the vertex, so square-zero elements are included. -/
def vertices (n : Nat) : List Nat :=
  (List.range n).filter fun a =>
    a != 0 && (List.range n).any (fun b => b != 0 && (a*b) % n == 0)

theorem mem_vertices_iff (n a : Nat) :
    a ∈ vertices n ↔ a < n ∧ a ≠ 0 ∧ ∃ b, b < n ∧ b ≠ 0 ∧ (a*b) % n = 0 := by
  simp [vertices, List.any_eq_true]

/-- Edge relation on the vertex list; distinct endpoints ensure a simple graph. -/
def adjacent (n a b : Nat) : Bool := a != b && (a*b) % n == 0

/-- Subsets are represented by sublists of the increasing list of vertices. -/
def subsets {α : Type} : List α → List (List α)
  | [] => [[]]
  | a :: as => let ss := subsets as; ss ++ ss.map (a :: ·)

theorem mem_subsets_iff {α : Type} (s v : List α) :
    s ∈ subsets v ↔ s.Sublist v := by
  induction v generalizing s with
  | nil => simp [subsets]
  | cons a v ih =>
    simp only [subsets, List.mem_append, List.mem_map]
    constructor
    · rintro (h | ⟨t, ht, rfl⟩)
      · exact ((ih s).mp h).cons _
      · exact ((ih t).mp ht).cons_cons _
    · intro h
      cases h with
      | cons _ h => exact Or.inl ((ih _).mpr h)
      | cons_cons _ h => exact Or.inr ⟨_, (ih _).mpr h, rfl⟩

theorem subsets_nodup {α : Type} (v : List α) (hv : v.Nodup) : (subsets v).Nodup := by
  induction v with
  | nil => simp [subsets]
  | cons a v ih =>
    obtain ⟨absent, hv'⟩ := List.nodup_cons.mp hv
    have tail := ih hv'
    apply List.pairwise_append.mpr
    refine ⟨tail, tail.map (a :: ·) (fun x y h eq => h (List.cons.inj eq).2), ?_⟩
    intro s hs t ht eq
    obtain ⟨u, _, h⟩ := List.mem_map.mp ht
    have av := ((mem_subsets_iff s v).mp hs).subset (a := a)
    exact absent (av (by rw [eq, ← h]; simp))

def independent (n : Nat) (s : List Nat) : Bool :=
  s.all fun a => s.all fun b => !(adjacent n a b)

theorem independent_iff (n : Nat) (s : List Nat) :
    independent n s = true ↔ ∀ a ∈ s, ∀ b ∈ s, a ≠ b → (a*b) % n ≠ 0 := by
  simp [independent, adjacent, List.all_eq_true, Classical.or_iff_not_imp_left]

def independentSets (n : Nat) : List (List Nat) :=
  (subsets (vertices n)).filter (independent n)

theorem mem_independentSets_iff (n : Nat) (s : List Nat) :
    s ∈ independentSets n ↔ s.Sublist (vertices n) ∧
      ∀ a ∈ s, ∀ b ∈ s, a ≠ b → (a*b) % n ≠ 0 := by
  simp [independentSets, mem_subsets_iff, independent_iff]

theorem independentSets_nodup (n : Nat) : (independentSets n).Nodup := by
  have v : (vertices n).Nodup := List.nodup_range.filter _
  exact (subsets_nodup _ v).filter _

/-- The kth coefficient of the literal independence polynomial. -/
def coefficient (n k : Nat) : Nat :=
  ((independentSets n).filter (fun s => s.length == k)).length

/-- Coefficients through the vertex count, including possible trailing zeros. -/
def coefficients (n : Nat) : List Nat :=
  (List.range ((vertices n).length+1)).map (coefficient n)

/-- No strictly decreasing step is followed by a strictly increasing step.
Indices identify adjacent steps starting at 0,...,length-2. -/
def Unimodal (c : List Nat) : Prop :=
  ∀ i j : Fin (c.length-1), i < j →
    c[i.val]! > c[i.val+1]! → c[j.val]! ≥ c[j.val+1]!

instance (c : List Nat) : Decidable (Unimodal c) := by
  unfold Unimodal
  infer_instance

/-- Rather's conjecture specialized to the literal finite graph model. -/
def Conjecture : Prop := ∀ n, 2 ≤ n → Unimodal (coefficients n)

theorem coefficients_twelve : coefficients 12 = [1,7,13,9,2,0,0,0] := by decide

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem unimodal_two_through_twelve :
    ∀ i : Fin 11, Unimodal (coefficients (i.val+2)) := by decide

end ZeroDivisors
