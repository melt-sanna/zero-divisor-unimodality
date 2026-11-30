import ZeroDivisors
import Mathlib.Data.Finset.Powerset
namespace ZeroDivisors

def graphSets (n k : ℕ) (V : Finset ℕ) : Finset (Finset ℕ) :=
  (V.powersetCard k).filter fun S => ∀ a ∈ S, ∀ b ∈ S, a ≠ b → (a*b)%n ≠ 0

def graphCount (n k : ℕ) (V : Finset ℕ) := (graphSets n k V).card

private theorem recover {s v : List ℕ} (h : s.Sublist v) (hv : v.Nodup) :
    v.filter (fun a => decide (a ∈ s.toFinset)) = s := by
  induction h with
  | slnil => rfl
  | @cons s v a h ih =>
    have ha : a ∉ s := fun hm => (List.nodup_cons.mp hv).1 (h.subset hm)
    simpa [List.filter_cons, ha] using ih (List.nodup_cons.mp hv).2
  | @cons_cons s v a h ih =>
    have hn := List.nodup_cons.mp hv
    rw [List.filter_cons]
    simp only [List.mem_toFinset, List.mem_cons, true_or, decide_true, ↓reduceIte, List.cons.injEq, true_and]
    convert ih hn.2 using 1
    apply List.filter_congr
    intro x hx
    have ne : x ≠ a := fun e => hn.1 (e ▸ hx)
    simp [ne]

theorem graphCount_eq_coefficient (n k : ℕ) :
    graphCount n k (vertices n).toFinset = coefficient n k := by
  let L := (independentSets n).filter (fun s => s.length == k)
  have hv : (vertices n).Nodup := List.nodup_range.filter _
  have spec (s : List ℕ) : s ∈ L.toFinset ↔ (s.Sublist (vertices n) ∧
      ∀ a ∈ s, ∀ b ∈ s, a ≠ b → (a*b)%n ≠ 0) ∧ s.length = k := by
    simp [L, mem_independentSets_iff]
  change (graphSets n k (vertices n).toFinset).card = L.length
  rw [← List.toFinset_card_of_nodup ((independentSets_nodup n).filter _ : L.Nodup)]
  symm
  apply Finset.card_bij (fun s _ => s.toFinset)
  · intro s hs
    obtain ⟨⟨sub, ind⟩, len⟩ := (spec s).mp hs
    have nd := hv.sublist sub
    simpa [graphSets, Finset.mem_powersetCard, List.toFinset_card_of_nodup nd, len] using
      And.intro (show s.toFinset ⊆ (vertices n).toFinset from fun x hx => List.mem_toFinset.mpr (sub.subset (List.mem_toFinset.mp hx))) ind
  · intro s hs t ht eq
    rw [← recover ((spec s).mp hs).1.1 hv, ← recover ((spec t).mp ht).1.1 hv, eq]
  · intro S hS
    obtain ⟨⟨sub, card⟩, ind⟩ := (Finset.mem_filter.mp hS).imp_left Finset.mem_powersetCard.mp
    let s := (vertices n).filter (fun x => decide (x ∈ S))
    have eq : s.toFinset = S := by
      ext x
      simp only [s, List.mem_toFinset, List.mem_filter, decide_eq_true_eq]
      exact ⟨And.right, fun hx => ⟨List.mem_toFinset.mp (sub hx), hx⟩⟩
    refine ⟨s, (spec s).mpr ⟨⟨List.filter_sublist, ?_⟩, ?_⟩, eq⟩
    · simpa [← eq] using ind
    · rw [← List.toFinset_card_of_nodup (hv.filter _ : s.Nodup), eq, card]
end ZeroDivisors

