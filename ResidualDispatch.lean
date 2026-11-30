import HardTilt
import ResidualAcceleration

namespace Rather.FiniteVerifier
open ZeroDivisors

/-- Select a gap from the bit size of the weighted error. All decisions made
here are only witness proposals, verified by hardTiltCheck. -/
def weightedProposal (F : List FastOrders.Factor) (n : ℕ) : HardTailCert :=
  let base := proposeHardTail F n 0
  withWeights F fun w =>
  let L := hardOrders n F
  let q := directTiltBound w n L * ((2*base.alpha+1 : ℕ) : ℚ)
  let bits := (q.num.natAbs.log2+2)-q.den.log2
  { base with cut := base.alpha-3*(bits+8) }

/-- If the two widest intervals do not work, bisect them and test a small
number of adjacent pivots. One independently checked concrete witness is
enough on any branch. -/
def adaptiveTilt (F : List FastOrders.Factor) (n : ℕ) (c : HardTailCert) : Bool :=
  withWeights F fun w =>
  let L := hardOrders n F
  let t := pairTailTerms w n L (c.cut+1)
  let hi := (degrees t).filter (fun l => c.cut<l)
  let e := directError w n L c.alpha c.cut
  (proposeCertificate (budgetBounds c.alpha hi (weight t) e) c.alpha c.start).any
    (fun runs => hardTiltCheck F n { c with runs := runs })

def residualDispatch (F : List FastOrders.Factor) (n : ℕ) : Bool :=
  cachedAutomatic n F false ||
  (let base := proposeHardTail F n 0
   if 0<base.alpha ∧ 7*base.alpha≤16*base.start then
     let c := weightedProposal F n
     hardTiltCheck F n c || adaptiveTilt F n c
   else false) ||
  cachedAutomatic n F true

private theorem fromOptional {α : Type} {x : Option α} {f : α → Bool}
    (h : x.any f=true) : ∃ a,f a=true := by
  cases x with
  | none => simp at h
  | some a => exact ⟨a,h⟩

theorem residualDispatch_sound (F : List FastOrders.Factor) (n : ℕ) (hn : 0<n)
    (eq : FastOrders.value F=n) (pr : ∀ t∈F,t.1.Prime)
    (sort : (F.map Prod.fst).Pairwise (· < ·)) (pass : residualDispatch F n=true) :
    Unimodal (coefficients n) := by
  simp only [residualDispatch,Bool.or_eq_true] at pass
  rcases pass with (small | tilt) | old
  · rw [cachedAutomatic_eq] at small
    exact automatically_sound hn F eq pr sort small
  · split at tilt
    · simp only [Bool.or_eq_true] at tilt
      rcases tilt with simple | bisected
      · exact hardTiltCheck_sound F n _ simple
      · unfold adaptiveTilt at bisected
        obtain ⟨_,hit⟩ := fromOptional bisected
        exact hardTiltCheck_sound F n _ hit
    · contradiction
  · rw [cachedAutomatic_eq] at old
    exact automaticWithPairs_sound hn F eq pr sort old
end Rather.FiniteVerifier
