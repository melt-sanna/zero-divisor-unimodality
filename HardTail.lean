import PairUpper
import FactoredGrowth

namespace Rather.FiniteVerifier
open ZeroDivisors

structure HardTailCert where
  alpha : ℕ
  cut : ℕ
  start : ℕ
  growth : GrowthWitness
  runs : RunCertificate
deriving Repr

private def compileRows : List FastOrders.Row → Std.HashMap ℕ ℕ
  | [] => ∅
  | (s,w)::rest => (compileRows rest).insert s w

private theorem readRows (rs : List FastOrders.Row) (s : ℕ) :
    (compileRows rs)[s]? = rs.lookup s := by
  induction rs with
  | nil => simp [compileRows]
  | cons r rs ih =>
    rcases r with ⟨t,w⟩
    by_cases e : t=s
    · subst s; simp [compileRows,List.lookup]
    · simp [compileRows,List.lookup,Std.HashMap.getElem?_insert,e,beq_eq_false_iff_ne.mpr (Ne.symm e),ih]

private def cachedWeight (F : List FastOrders.Factor) := 
  let m := compileRows (FastOrders.rows F)
  fun (s : ℕ) => (m[s]?).getD 0

private theorem cachedWeight_eq (F : List FastOrders.Factor) :
    cachedWeight F = FastOrders.weight F := by
  funext s
  simp [cachedWeight,FastOrders.weight,readRows]

def checkedWeight := FastOrders.weight
@[csimp] private theorem checkedWeight_fast : @checkedWeight = @cachedWeight := by
  funext F
  exact (cachedWeight_eq F).symm

@[noinline] private def withMap {α : Type} (m : Std.HashMap ℕ ℕ) (f : (ℕ → ℕ) → α) :=
  f (fun s => (m[s]?).getD 0)

def withWeights {α : Type} (F : List FastOrders.Factor) (f : (ℕ → ℕ) → α) :=
  f (checkedWeight F)

private def withWeightsFast {α : Type} (F : List FastOrders.Factor) (f : (ℕ → ℕ) → α) :=
  withMap (compileRows (FastOrders.rows F)) f

@[csimp] private theorem withWeights_fast : @withWeights = @withWeightsFast := by
  funext α F f
  change f (checkedWeight F) = f (cachedWeight F)
  rw [checkedWeight_fast]

def hardOrders (n : ℕ) (F : List FastOrders.Factor) :=
  let rs := List.insertionSort
    (fun (a b : FastOrders.Row) => b.2<a.2 ∨ (a.2=b.2 ∧ a.1≤b.1)) (FastOrders.proper n F)
  (rs.map Prod.fst).dedup

theorem hardTable {n : ℕ} (F : List FastOrders.Factor) (eq : FastOrders.value F=n)
    (pr : ∀ t∈F,t.1.Prime) (sort : (F.map Prod.fst).Pairwise (· < ·)) :
    OrderTableOK n (hardOrders n F) (FastOrders.weight F) := by
  have old := factoredTable F eq pr sort
  have p : (hardOrders n F).Perm (FastOrders.orderList n F) := by
    apply List.Perm.dedup
    exact (List.perm_insertionSort _ _).map Prod.fst
  exact ⟨p.nodup_iff.mpr old.nodup,fun s => p.mem_iff.trans (old.mem_iff s),
    fun s hs => old.weights s (p.mem_iff.mp hs)⟩

@[noinline] private def runTail (t : Terms) (mass A cut start : ℕ) (r : RunCertificate) : Bool :=
  let S := (degrees t).filter (fun l => cut<l)
  let box := fun a b =>
    let range := bounds A S (weight t) a b
    let err := (mass : ℚ) * ((2*A+1:ℕ):ℚ) * (ratioBox A cut a).2
    (range.1-err,range.2+err)
  decide (cut≤A ∧ start≤r.pivot ∧ r.pivot≤A ∧ ∀ l∈S,l≤A) &&
    testRuns true box r.pivot start r.before &&
    testRuns false box A (min (r.pivot+1) A) r.after

private def cachedTail {w n L} (T : TailProvider w n L) (A cut start : ℕ) (r : RunCertificate) :=
  runTail (T.terms (cut+1)) (massBound w n L) A cut start r

private theorem cachedTail_eq {w n L} (T : TailProvider w n L) : cachedTail T = tailAccept T := rfl

/-- All arithmetic data are checked, including validity of the supplied
factorization. The result is proof-producing via hardTailCheck_sound. -/
def hardTailCheck (F : List FastOrders.Factor) (n : ℕ) (c : HardTailCert) : Bool :=
  if h : 0<n ∧ FastOrders.value F=n ∧ (∀ t∈F,t.1.Prime) ∧
      (F.map Prod.fst).Pairwise (· < ·) then
    let tab := hardTable F h.2.1 h.2.2.1 h.2.2.2
    let L := hardOrders n F
    withWeights F fun w =>
    growthTest n L w c.start c.growth &&
      cachedTail (complementaryTail w n L h.1.ne' tab.nodup (fun t ht => (tab.valid t ht).1))
        c.alpha c.cut c.start c.runs
  else false

theorem hardTailCheck_sound (F : List FastOrders.Factor) (n : ℕ) (c : HardTailCert)
    (pass : hardTailCheck F n c=true) : Unimodal (coefficients n) := by
  unfold hardTailCheck at pass
  split at pass
  · rename_i h
    simp only [withWeights,Bool.and_eq_true] at pass
    obtain ⟨early,middle⟩ := pass
    exact tableTail_sound h.1 (hardTable F h.2.1 h.2.2.1 h.2.2.2) _ c.growth c.runs middle early
  · contradiction

theorem hardTailCheck_of_table {n : ℕ} (F : List FastOrders.Factor) (c : HardTailCert)
    (h : 0<n ∧ FastOrders.value F=n ∧ (∀ t∈F,t.1.Prime) ∧ (F.map Prod.fst).Pairwise (· < ·))
    (L : List ℕ) (w : ℕ → ℕ) (listEq : hardOrders n F = L) (weightEq : checkedWeight F = w)
    (nd : L.Nodup) (dvd : ∀ s∈L,s∣n)
    (early : growthTest n L w c.start c.growth = true)
    (tail : tailAccept (complementaryTail w n L h.1.ne' nd dvd) c.alpha c.cut c.start c.runs = true) :
    hardTailCheck F n c = true := by
  subst L
  subst w
  unfold hardTailCheck
  rw [dif_pos h]
  dsimp only [withWeights]
  rw [early]
  exact tail

/-- Generate a proposed prefix and two intervals. The actual checker
decides whether they suffice. Additional cuts can be supplied externally. -/
def proposeHardTail (F : List FastOrders.Factor) (n gap : ℕ) : HardTailCert :=
  let L := hardOrders n F
  withWeights F fun w =>
  let A := FiniteSieve.orientedWeight n L w
  let N := (L.map w).sum
  let E := (L.map (fun s => w s*orderDegree n s)).sum
  let first := min (A-1) (min (N/2-1) (N^2/(2*N+4*E)))
  let H := L.length+3*FiniteCover.ceilBits n+4
  let lo := first+1
  let hi := 2*H-1
  let demand := ((hi+2)*2*((1+n.sqrt)*2^L.length)).log2+1
  let g := GrowthWitness.mk first (A/(4*lo)).log2 (A/(4*hi)).log2 demand
  let pivot := A/2
  let start := max lo (pivot-H+1)
  ⟨A,A-gap,start,g,⟨pivot,if start<pivot then [pivot] else [],if pivot+1<A then [A] else []⟩⟩

end Rather.FiniteVerifier




