import GraphCount
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Tactic.Ring
namespace ZeroDivisors
open Finset Polynomial
def allGraphSets (n : ℕ) (V : Finset ℕ) :=
  V.powerset.filter fun S => ∀ a ∈ S, ∀ b ∈ S, a ≠ b → (a*b)%n ≠ 0

noncomputable def blockPoly (n : ℕ) (V : Finset ℕ) : Polynomial ℤ :=
  ∑ S ∈ allGraphSets n V, X ^ S.card

theorem blockPoly_coeff (n k : ℕ) (V : Finset ℕ) :
    (blockPoly n V).coeff k = graphCount n k V := by
  classical
  have h : (allGraphSets n V).filter (fun S => k = S.card) = graphSets n k V := by
    ext S
    simp [graphSets, allGraphSets, and_assoc, and_comm, eq_comm]
  simp [blockPoly, finsetSum_coeff, coeff_X_pow, graphCount, h]
end ZeroDivisors


namespace ZeroDivisors
open Finset Polynomial
private theorem mem_all {n : ℕ} {S V : Finset ℕ} :
    S ∈ allGraphSets n V ↔ S ⊆ V ∧ ∀ a ∈ S, ∀ b ∈ S, a ≠ b → (a*b)%n ≠ 0 := by
  simp [allGraphSets]

private theorem splitSets (n : ℕ) (U B D : Finset ℕ)
    (hUD : Disjoint U D)
    (compat : ∀ a ∈ U, ∀ b ∈ B, (a*b)%n ≠ 0)
    (edge : ∀ a ∈ U, ∀ b ∈ D, (a*b)%n = 0) :
    allGraphSets n (U ∪ B ∪ D) = allGraphSets n (B ∪ D) ∪
      (((allGraphSets n U).erase ∅ ×ˢ allGraphSets n B).image (fun p => p.1 ∪ p.2)) := by
  classical
  ext S
  simp only [mem_union, mem_image, mem_product, mem_erase, mem_all]
  constructor
  · rintro ⟨sub, ind⟩
    by_cases hu : S ∩ U = ∅
    · left
      refine ⟨?_, ind⟩
      intro x hx
      have h := sub hx
      have outside : x ∉ U := fun hU => by
        have hm : x ∈ S ∩ U := mem_inter.mpr ⟨hx,hU⟩
        simp [hu] at hm
      simpa [mem_union, outside] using h
    · right
      obtain ⟨u, hum⟩ := Finset.nonempty_iff_ne_empty.mpr hu
      obtain ⟨hus, huu⟩ := mem_inter.mp hum
      have hd : ∀ d ∈ S, d ∉ D := by
        intro d hds hdd
        have ne : u ≠ d := fun e => Finset.disjoint_left.mp hUD huu (e ▸ hdd)
        exact ind u hus d hds ne (edge u huu d hdd)
      have cover : S ⊆ U ∪ B := by
        intro x hx
        exact (mem_union.mp (sub hx)).resolve_right (hd x hx)
      refine ⟨(S ∩ U, S ∩ B), ⟨⟨hu, inter_subset_right, ?_⟩, inter_subset_right, ?_⟩, ?_⟩
      · intro a ha b hb; exact ind a (mem_inter.mp ha).1 b (mem_inter.mp hb).1
      · intro a ha b hb; exact ind a (mem_inter.mp ha).1 b (mem_inter.mp hb).1
      · ext x
        simp only [mem_union, mem_inter]
        grind
  · rintro (⟨sub,ind⟩ | ⟨⟨T,R⟩, ⟨⟨_, hT, iT⟩, hR, iR⟩, rfl⟩)
    · exact ⟨fun x hx => by have := sub hx; simp only [mem_union] at *; tauto, ind⟩
    · constructor
      · intro x hx
        rcases mem_union.mp hx with ht | hr
        · exact mem_union_left _ (mem_union_left _ (hT ht))
        · exact mem_union_left _ (mem_union_right _ (hR hr))
      · intro a ha b hb ne
        rcases mem_union.mp ha with ha | ha <;> rcases mem_union.mp hb with hb | hb
        · exact iT a ha b hb ne
        · exact compat a (hT ha) b (hR hb)
        · simpa [Nat.mul_comm] using compat b (hT hb) a (hR ha)
        · exact iR a ha b hb ne
end ZeroDivisors
namespace ZeroDivisors
open Finset Polynomial
theorem blockPoly_delete (n : ℕ) (U B D : Finset ℕ)
    (hUB : Disjoint U B) (hUD : Disjoint U D)
    (compat : ∀ a ∈ U, ∀ b ∈ B, (a*b)%n ≠ 0)
    (edge : ∀ a ∈ U, ∀ b ∈ D, (a*b)%n = 0) :
    blockPoly n (U ∪ B ∪ D) = blockPoly n (B ∪ D) +
      (blockPoly n U - 1) * blockPoly n B := by
  classical
  let F := (allGraphSets n U).erase ∅ ×ˢ allGraphSets n B
  have props {p : Finset ℕ × Finset ℕ} (hp : p ∈ F) :
      p.1.Nonempty ∧ p.1 ⊆ U ∧ p.2 ⊆ B := by
    obtain ⟨h₁,h₂⟩ := mem_product.mp hp
    exact ⟨nonempty_iff_ne_empty.mpr (mem_erase.mp h₁).1,
      (mem_all.mp (mem_erase.mp h₁).2).1,(mem_all.mp h₂).1⟩
  have dis : Disjoint (allGraphSets n (B ∪ D)) (F.image (fun p => p.1 ∪ p.2)) := by
    apply Finset.disjoint_left.mpr
    intro S hS hI
    obtain ⟨p,hp,rfl⟩ := mem_image.mp hI
    obtain ⟨hne,sub,_⟩ := props hp
    obtain ⟨x,hx⟩ := hne
    have hm := (mem_all.mp hS).1 (mem_union_left _ hx)
    rcases mem_union.mp hm with hb | hd
    · exact Finset.disjoint_left.mp hUB (sub hx) hb
    · exact Finset.disjoint_left.mp hUD (sub hx) hd
  have inj : Set.InjOn (fun p : Finset ℕ × Finset ℕ => p.1 ∪ p.2) (↑F) := by
    intro p hp q hq eq
    obtain ⟨_,pU,pB⟩ := props hp
    obtain ⟨_,qU,qB⟩ := props hq
    have hd := Finset.disjoint_left.mp hUB
    apply Prod.ext <;> ext x <;> have he := Finset.ext_iff.mp eq x <;>
      simp only [mem_union] at he <;> first | exact ⟨fun h => (he.mp (Or.inl h)).resolve_right (fun hb => hd (pU h) (qB hb)), fun h => (he.mpr (Or.inl h)).resolve_right (fun hb => hd (qU h) (pB hb))⟩ | exact ⟨fun h => (he.mp (Or.inr h)).resolve_left (fun hu => hd (qU hu) (pB h)), fun h => (he.mpr (Or.inr h)).resolve_left (fun hu => hd (pU hu) (qB h))⟩
  have emp : ∅ ∈ allGraphSets n U := by simp [allGraphSets]
  have rem := Finset.sum_erase_add (allGraphSets n U) (fun S : Finset ℕ => (X : Polynomial ℤ)^S.card) emp
  simp only [card_empty, pow_zero] at rem
  unfold blockPoly
  rw [splitSets n U B D hUD compat edge, Finset.sum_union dis, Finset.sum_image inj]
  congr 1
  rw [← rem, add_sub_cancel_right, Finset.sum_mul]
  rw [Finset.sum_product]
  apply Finset.sum_congr rfl
  intro T hT
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro R hR
  rw [Finset.card_union_of_disjoint (hUB.mono (mem_all.mp (mem_erase.mp hT).2).1 (mem_all.mp hR).1), pow_add]
end ZeroDivisors


