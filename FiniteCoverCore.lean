import Std

namespace FiniteCover

abbrev Factor := Nat × Nat

def value (F : List Factor) := (F.map (fun t => t.1^t.2)).prod
def shape (F : List Factor) := F.map Prod.snd

def nextLower (b : Nat) := if b<32 then (([2,3,5,7,11,13,17,19,23,29,31,37].find? (fun q => b<q)).getD (b+1)) else b+1

def shapes (maxExp : Nat) : Nat → Nat → Nat → List (List Nat)
  | 0, _, _ => [[]]
  | fuel+1, base, budget =>
    [] :: ((List.range maxExp).flatMap fun j =>
      let e := j+1
      if base^e ≤ budget then
        (shapes maxExp fuel (nextLower base) (budget/base^e)).map (e :: ·)
      else [])

def ceilBits (n : Nat) := if n ≤ 1 then 0 else (n-1).log2+1

def capStep (p d upper : Nat) :=
  min upper (max 8192 (max (288*p*(d+3*(ceilBits upper)+12)^2) (2304*p^2)))

def capLoop (p d : Nat) : Nat → Nat → Nat
  | 0, upper => upper
  | fuel+1, upper =>
    let next := capStep p d upper
    if next < upper then capLoop p d fuel next else upper

def shapeCap (p d upper : Nat) := capLoop p d 64 upper

def tauShape (es : List Nat) := (es.map (·+1)).prod

def scan {α : Type} (ok : Nat → Bool) (emit : Nat → List Nat → List α) : List Nat → List α
  | [] => []
  | p::ps => if ok p then emit p ps ++ scan ok emit ps else []

def fastTree {α : Type} (emit : List Factor → Nat → List α) : List Nat → List Nat → List Factor → Nat → Nat → List α
  | [], _, rev, acc, upper => if acc≤upper then emit rev.reverse acc else []
  | e::es, pool, rev, acc, upper =>
    scan (fun p => decide (acc*p^(e+es.sum)≤upper ∧ ¬(es=[] ∧ e=1 ∧ 2≤acc ∧ 3*acc≤p)))
      (fun p ps => fastTree emit es ps ((p,e)::rev) (acc*p^e) upper) pool

def fastBlock {α : Type} (emit : List Factor → Nat → List α) (pool : List Nat) (upper : Nat) (es : List Nat) :=
  if es.sum ≤ 2 then [] else
  match es with
  | [] => []
  | e::tail =>
    scan (fun p => decide (p^(e+tail.sum) ≤ upper)) (fun p ps =>
      fastTree emit tail ps [(p,e)] (p^e) (shapeCap p (tauShape es) upper)) pool

def missed (check : List Factor → Nat → Bool) (F : List Factor) (n : Nat) :=
  if check F n then [] else [n]

end FiniteCover

namespace FiniteCover
/-- Mark entries b*(j+2), keeping both factors greater than one. -/
def markRow (b : Nat) : Nat → Array Bool → Array Bool
  | 0, a => a
  | j+1, a => markRow b j (a.setIfInBounds (b*(j+2)) false)

def sieveRows (K : Nat) : Nat → Nat → Array Bool → Array Bool
  | 0, _, a => a
  | fuel+1, b, a =>
    if b*b>K then a else
    let next := if a[b]?.getD false then markRow b (K/b-1) a else a
    sieveRows K fuel (b+1) next

def sievePool (K : Nat) :=
  let flags := sieveRows K K 2 (Array.replicate (K+1) true)
  (List.range (K+1)).filter (fun p => 2≤p && flags[p]?.getD false)
end FiniteCover
namespace FiniteCover

def trial (p : Nat) : Nat → Nat → Bool
  | 0, _ => true
  | fuel+1, d => if p<d*d then true else if p%d=0 then false else trial p fuel (d+1)

/-- The kernel can expose the next prime without evaluating the whole cutoff sieve. -/
def lazyPrimes : Nat → Nat → List Nat
  | 0, _ => []
  | fuel+1, p =>
    if trial p p 2 then p :: lazyPrimes fuel (p+1) else lazyPrimes fuel (p+1)

end FiniteCover

