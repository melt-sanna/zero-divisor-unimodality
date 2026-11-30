import AutoResidual

namespace Rather.FiniteVerifier
open ZeroDivisors

/-- Materialized coefficients for all ranks used by one verification run. -/
def annotatedRows (t : Terms) (keep : ℕ → Bool) : Terms :=
  (((t.map Prod.fst).dedup).filter keep).map (fun l => (l,weight t l))

/-- The two endpoints share each expensive binomial-ratio call. -/
@[noinline] def pairBounds (A a b : ℕ) : Terms → ℚ × ℚ
  | [] => (0,0)
  | (l,c)::t =>
    let r := termBox A l a b c
    let s := pairBounds A a b t
    (r.1+s.1,r.2+s.2)

private theorem pairBounds_spec (A a b : ℕ) (T : Terms) :
    pairBounds A a b T =
      ((T.map (fun p => (termBox A p.1 a b p.2).1)).sum,
       (T.map (fun p => (termBox A p.1 a b p.2).2)).sum) := by
  induction T with
  | nil => rfl
  | cons h t ih => cases h; simp [pairBounds,ih]

theorem annotated_bounds (A a b : ℕ) (t : Terms) (keep : ℕ → Bool) :
    pairBounds A a b (annotatedRows t keep) = bounds A ((degrees t).filter (fun l => keep l = true)) (weight t) a b := by
  let D := ((t.map Prod.fst).dedup).filter keep
  have nd : D.Nodup := (List.nodup_dedup _).filter _
  have eq : D.toFinset = (degrees t).filter (fun l => keep l = true) := by ext l; simp [D,degrees]
  rw [pairBounds_spec,← eq]
  unfold annotatedRows bounds
  simp only [List.map_map,Function.comp_def]
  congr 1 <;> exact (List.sum_toFinset _ nd).symm

@[noinline] def tailSearchRows (t : Terms) (M A start cut : ℕ) : Bool :=
  let rows := annotatedRows t (fun l => decide (cut<l))
  let cf := (M : ℚ)*((2*A+1:ℕ):ℚ)
  let box := fun a b =>
    let r := pairBounds A a b rows
    let e := cf*(ratioBox A cut a).2
    (r.1-e,r.2+e)
  let S := (degrees t).filter (fun l => cut<l)
  decide (cut<A ∧ S={A} ∧ 1≤weight t A ∧ cf*(ratioBox A cut start).2 ≤ 1) ||
    (proposeCertificate box A start).any (fun cert =>
      decide (cut≤A ∧ start≤cert.pivot ∧ cert.pivot≤A ∧ ∀ l∈S,l≤A) &&
      testRuns true box cert.pivot start cert.before &&
      testRuns false box A (min (cert.pivot+1) A) cert.after)

theorem tailSearchRows_eq {φ n L} (T : TailProvider φ n L) (M A start cut : ℕ)
    (h : M=massBound φ n L) :
    tailSearchRows (T.terms (cut+1)) M A start cut = acceptTailSearch T A start cut := by
  subst M
  simp only [tailSearchRows,annotated_bounds,decide_eq_true_eq]
  rfl

@[noinline] def fullSearchRows (t : Terms) (A : ℕ) : Bool :=
  let d := degrees t
  let rows := annotatedRows t (fun _ => true)
  let box := fun a b => pairBounds A a b rows
  (proposeCertificate box A 0).any (fun cert =>
    decide (cert.pivot≤A ∧ ∀ l∈d,l≤A) &&
    testRuns true box cert.pivot 0 cert.before &&
    testRuns false box A (min (cert.pivot+1) A) cert.after)

private theorem test_cover (up : Bool) (A : ℕ) (s : Finset ℕ) (c : ℕ → ℤ)
    (stop start : ℕ) (rs : List ℕ) :
    testRuns up (bounds A s c) stop start rs = cover up A s c stop start rs := by
  induction rs generalizing start with
  | nil => rfl
  | cons e rs ih => simp only [testRuns,cover,ih]

theorem fullSearchRows_eq (n : ℕ) (F : List FastOrders.Factor) (A : ℕ) :
    fullSearchRows (peeledTerms (FastOrders.weight F) n (FastOrders.orderList n F)) A = acceptFullSearch n F A := by
  simp [fullSearchRows,annotated_bounds,test_cover,acceptFullSearch,accept]
end Rather.FiniteVerifier


namespace Rather.FiniteVerifier
open ZeroDivisors
private def buildWeights : List FastOrders.Row → Std.HashMap ℕ ℕ
  | [] => ∅
  | (s,w)::rest => (buildWeights rest).insert s w

private theorem buildWeights_get (rs : List FastOrders.Row) (s : ℕ) :
    (buildWeights rs)[s]? = rs.lookup s := by
  induction rs with
  | nil => simp [buildWeights]
  | cons r rs ih =>
    rcases r with ⟨t,w⟩
    by_cases e : t=s
    · subst s; simp [buildWeights,List.lookup]
    · simp [buildWeights,List.lookup,Std.HashMap.getElem?_insert,e,beq_eq_false_iff_ne.mpr (Ne.symm e),ih]

@[noinline] private def autoFromTable (n : ℕ) (L : List ℕ) (w : ℕ → ℕ) (A M : ℕ) : Bool :=
  decide (L.length≤18) &&
    let H := L.length+3*FiniteCover.ceilBits n+4
    let g := proposeGrowth n L w A H
    let first := min (A/2) (g.first+1)
    let candidate := min (A/2) (max first (A/2-H+1))
    let start := if growthTest n L w candidate g then candidate else first
    ((growthTest n L w start g && (proposeCut A start M).any (fun cut =>
      tailSearchRows (tailTerms w n L (cut+1)) M A start cut)) ||
      fullSearchRows (peeledTerms w n L) A)

@[noinline] private def dispatchAuto (n : ℕ) (F : List FastOrders.Factor) (L : List ℕ) (w : ℕ → ℕ) (pairs : Bool) :=
  let A := FiniteSieve.orientedWeight n L w
  let M := massBound w n L
  autoFromTable n L w A M || (pairs &&
    let b := FiniteCover.ceilBits (M*(2*A+1))
    hardTailCheck F n (proposeHardTail F n (max 384 (3*b+3))))

def cachedAutomatic (n : ℕ) (F : List FastOrders.Factor) (pairs : Bool) :=
  let tab := buildWeights (FastOrders.rows F)
  dispatchAuto n F (FastOrders.orderList n F) (fun s => (tab[s]?).getD 0) pairs

private theorem revertTail (φ : ℕ → ℕ) (n : ℕ) (L : List ℕ) (A start cut : ℕ) :
    tailSearchRows (tailTerms φ n L (cut+1)) (massBound φ n L) A start cut =
      acceptTailSearch (ordinaryTail φ n L) A start cut :=
  tailSearchRows_eq (ordinaryTail φ n L) (massBound φ n L) A start cut rfl

theorem cachedAutomatic_eq (n : ℕ) (F : List FastOrders.Factor) (pairs : Bool) :
    cachedAutomatic n F pairs = (if pairs then automaticWithPairs n F else automatically n F) := by
  have w : (fun s : ℕ => ((buildWeights (FastOrders.rows F))[s]?).getD 0) = FastOrders.weight F := by
    funext s; simp [buildWeights_get,FastOrders.weight]
  unfold cachedAutomatic
  simp only [w,dispatchAuto,autoFromTable,revertTail,fullSearchRows_eq]
  cases pairs <;> simp [automaticWithPairs,automatically]
end Rather.FiniteVerifier

