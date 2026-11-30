import HardTail

namespace Rather.FiniteVerifier
open ZeroDivisors

def proposeGrowth (n : ℕ) (L : List ℕ) (w : ℕ → ℕ) (A H : ℕ) : GrowthWitness :=
  let N := (L.map w).sum
  let E := (L.map fun s => w s*orderDegree n s).sum
  let first := min (N/2-1) (N^2/(2*N+4*E))
  let lo := first+1
  let hi := 2*H-1
  ⟨first,(A/(4*lo)).log2,(A/(4*hi)).log2,
    (((hi+2)*2*((1+n.sqrt)*2^L.length)).log2+1)⟩

/-- All search limits affect completeness only. The arithmetic check always
uses the graph soundness theorem before a witness establishes the conclusion. -/
def proposeCut (A start M : ℕ) : Option ℕ :=
  let bits := FiniteCover.ceilBits (M*(2*A+1))
  let gaps := [bits+2,(6*bits+4)/5+2,(3*bits+1)/2+2,2*bits+3,
    3*bits+3,max 384 (3*bits+3)]
  (gaps.find? fun g => let cut := A-g
    decide (cut<A ∧ (M : ℚ)*((2*A+1:ℕ):ℚ)*(ratioBox A cut start).2≤1)).map (A-·)

/-- Bisect a closed-rank interval using a finite depth budget. -/
def proposeRuns (up : Bool) (box : ℕ → ℕ → ℚ × ℚ) : ℕ → ℕ → ℕ → Option (List ℕ)
  | 0, a, e => if a=e then some [] else none
  | fuel+1,a,e => do
    if a≥e then return []
    let b := e-1
    let v := box a b
    if (if up then decide (0≤v.1) else decide (v.2≤0)) then return [e]
    if e≤a+1 then none else
      let mid := (a+e)/2
      let left ← proposeRuns up box fuel a mid
      let right ← proposeRuns up box fuel mid e
      return left++right

def proposeCertificate (box : ℕ → ℕ → ℚ × ℚ) (A start : ℕ) : Option RunCertificate := Id.run do
  let fuel := A.log2+3
  for p in [A/2,(A/2)-1,(A/2)+1,(A/2)-2,(A/2)+2] do
    if start≤p ∧ p≤A then
      if let some up := proposeRuns true box fuel start p then
        if let some down := proposeRuns false box fuel (min (p+1) A) A then
          return some ⟨p,up,down⟩
  return none

def acceptTailSearch {φ : ℕ → ℕ} {n : ℕ} {L : List ℕ} (T : TailProvider φ n L)
    (A start cut : ℕ) : Bool :=
  soloAccept T A cut start || ((proposeCertificate (tailBounds T A cut) A start).any
    (fun r => tailAccept T A cut start r))

def acceptFullSearch (n : ℕ) (F : List FastOrders.Factor) (A : ℕ) : Bool :=
  let t := peeledTerms (FastOrders.weight F) n (FastOrders.orderList n F)
  (proposeCertificate (bounds A (degrees t) (weight t)) A 0).any
    (fun r => accept A (degrees t) (weight t) r)

/-- Tail shapes with one dominant basis row need no rank intervals. Remaining
small tables use bounded bisection, and then exact full-coefficient bounds. -/
def automatically (n : ℕ) (F : List FastOrders.Factor) : Bool :=
  let L := FastOrders.orderList n F
  let w := FastOrders.weight F
  let A := FiniteSieve.orientedWeight n L w
  let H := L.length+3*FiniteCover.ceilBits n+4
  let g := proposeGrowth n L w A H
  let first := min (A/2) (g.first+1)
  let candidate := min (A/2) (max first (A/2-H+1))
  let start := if growthTest n L w candidate g then candidate else first
  decide (L.length≤18) && ((growthTest n L w start g &&
    (proposeCut A start (massBound w n L)).any (acceptTailSearch (ordinaryTail w n L) A start))
    || acceptFullSearch n F A)

private theorem optAny {α : Type} (x : Option α) (f : α → Bool) :
    x.any f = true ↔ ∃ a, x=some a ∧ f a=true := by cases x <;> simp
theorem automatically_sound {n : ℕ} (hn : 0<n) (F : List FastOrders.Factor)
    (eq : FastOrders.value F=n) (pr : ∀ t∈F,t.1.Prime)
    (sort : (F.map Prod.fst).Pairwise (· < ·)) (pass : automatically n F=true) :
    Unimodal (coefficients n) := by
  simp only [automatically,Bool.and_eq_true,Bool.or_eq_true,optAny] at pass
  rcases pass.2 with ⟨early,cut,_,got⟩ | full
  · simp only [acceptTailSearch,Bool.or_eq_true,optAny] at got
    rcases got with solo | ⟨r,_,hit⟩
    · exact tableSolo_sound hn (factoredTable F eq pr sort) _ _ solo early
    · exact tableTail_sound hn (factoredTable F eq pr sort) _ _ r hit early
  · simp only [acceptFullSearch,optAny] at full
    obtain ⟨r,_,pass⟩ := full
    exact factoredAccept_sound hn F eq pr sort r pass
end Rather.FiniteVerifier
namespace Rather.FiniteVerifier
open ZeroDivisors

/-- One complementary-pair proposal follows the bounded small-table search.
A failure is explicit, so external hints can treat only remaining inputs. -/
def automaticWithPairs (n : ℕ) (F : List FastOrders.Factor) : Bool :=
  automatically n F ||
    let w := FastOrders.weight F
    let L := FastOrders.orderList n F
    let A := FiniteSieve.orientedWeight n L w
    let budget := FiniteCover.ceilBits (massBound w n L*(2*A+1))
    let gap := max 384 (3*budget+3)
    hardTailCheck F n (proposeHardTail F n gap)

theorem automaticWithPairs_sound {n : ℕ} (hn : 0<n) (F : List FastOrders.Factor)
    (eq : FastOrders.value F=n) (pr : ∀ t∈F,t.1.Prime)
    (sort : (F.map Prod.fst).Pairwise (· < ·)) (pass : automaticWithPairs n F=true) :
    Unimodal (coefficients n) := by
  simp only [automaticWithPairs,Bool.or_eq_true] at pass
  exact pass.elim (automatically_sound hn F eq pr sort) (hardTailCheck_sound F n _)
end Rather.FiniteVerifier
