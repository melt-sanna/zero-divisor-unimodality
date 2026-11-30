import HardTail
import DirectTilt

namespace Rather.FiniteVerifier
open ZeroDivisors

/-- Complementary-pair weighted mass check for the central and decreasing ranks. -/
def hardTiltCheck (F : List FastOrders.Factor) (n : ℕ) (c : HardTailCert) : Bool :=
  let L := hardOrders n F
  withWeights F fun w =>
  decide (0<n ∧ FastOrders.value F=n ∧ (∀ t∈F,t.1.Prime) ∧
    (F.map Prod.fst).Pairwise (· < ·) ∧ pairUpper w n L=c.alpha ∧
    0<c.alpha ∧ c.cut≤c.alpha ∧ 7*c.alpha≤16*c.start) &&
  growthTest n L w c.start c.growth &&
  budgetTailAccept c.alpha c.cut c.start (pairTailTerms w n L (c.cut+1))
    (directError w n L c.alpha c.cut) c.runs

theorem hardTiltCheck_sound (F : List FastOrders.Factor) (n : ℕ) (c : HardTailCert)
    (pass : hardTiltCheck F n c=true) : Unimodal (coefficients n) := by
  simp only [hardTiltCheck,withWeights,Bool.and_eq_true,decide_eq_true_eq] at pass
  obtain ⟨⟨⟨hn,eq,pr,sort,cap,hA,hc,ctr⟩,early⟩,run⟩ := pass
  let L := hardOrders n F
  let w := checkedWeight F
  let tab := hardTable F eq pr sort
  rw [directError_eq (w:=checkedWeight F) tab hn] at run
  have valid : ∀ t∈L,t∣n := fun t ht => (tab.valid t ht).1
  let T := complementaryTail w n L hn.ne' tab.nodup valid
  apply unimodal_of_steps
  apply budgetTail_steps T c.alpha c.cut c.start (weightedError w n L c.alpha c.cut)
    c.runs run (fun k lo hi => weightedError_sound w n L hn.ne' tab.nodup valid cap hA hc hi (by omega))
    _ _ (growthTest_sound tab hn c.growth early)
  intro k
  rw [← literal_coeff n k,full_on_orders n hn L tab.nodup tab.mem_iff,
    ← peeledTerms_sound w n L (fun s hs => (tab.weights s hs).1)]

end Rather.FiniteVerifier
