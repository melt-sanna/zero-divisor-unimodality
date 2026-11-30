import PageTraversal
import AutoResidual
import FiniteCover

namespace IndexedReplay
open Rather.FiniteVerifier

/-- Trial factorization supplies a proposal. Its correctness is validated by
the product, prime and ordering tests, independently of how it was obtained.
The counter decreases on both kinds of trial, including repeated factors. -/
def gather : Nat → Nat → Nat → List (Nat × Nat)
  | 0, n, _ => if n>1 then [(n,1)] else []
  | fuel+1, n, p =>
    if n≤1 then []
    else if p*p>n then [(n,1)]
    else if n%p=0 then
      match gather fuel (n/p) p with
      | [] => [(p,1)]
      | (q,e)::xs => if q=p then (p,e+1)::xs else (p,1)::(q,e)::xs
    else gather fuel n (if p=2 then 3 else p+2)

def proposal (n : Nat) := gather (n.sqrt+64) n 2

/-- A failed primality, factorization, or graph check produces false. -/
def withFactors (accept : Nat → List (Nat × Nat) → Bool) (n : Nat) (F : List (Nat × Nat)) :=
  decide (0<n ∧ FastOrders.value F=n ∧ (F.map Prod.fst).Pairwise (· < ·)) &&
    F.all (fun t => decide (2≤t.1) && FiniteCover.trial t.1 t.1 2) && accept n F

theorem withFactors_sound (accept : Nat → List (Nat × Nat) → Bool)
    (correct : ∀ n, 0<n → ∀ F, FastOrders.value F=n → (∀ t∈F,t.1.Prime) →
      (F.map Prod.fst).Pairwise (· < ·) → accept n F=true →
      ZeroDivisors.Unimodal (ZeroDivisors.coefficients n))
    (n : Nat) (F : List (Nat × Nat)) (h : withFactors accept n F=true) :
    ZeroDivisors.Unimodal (ZeroDivisors.coefficients n) := by
  simp only [withFactors,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true] at h
  obtain ⟨⟨⟨hn,prod,sort⟩,prime⟩,done⟩ := h
  exact correct n hn F prod (fun t ht =>
    (FiniteCover.trial_exact (prime t ht).1).mp (prime t ht).2) sort done

def automatic (_slot n : Nat) := withFactors automaticWithPairs n (proposal n)

theorem automatic_sound (slot n : Nat) (h : automatic slot n=true) :
    ZeroDivisors.Unimodal (ZeroDivisors.coefficients n) :=
  withFactors_sound _ (fun _ hn F eq pr sort ok => automaticWithPairs_sound hn F eq pr sort ok) _ _ h

theorem index_sound (width count : Nat) (pos : 0<width) (enough : 117628≤count*width)
    (ok : (List.range count).all (fun j => PageTraversal.checkShard automatic width j)=true) :
    ∀ n, ResidualIndex.mem n=true → ZeroDivisors.Unimodal (ZeroDivisors.coefficients n) :=
  PageTraversal.from_shards _ _ _ pos enough automatic_sound ok

end IndexedReplay
