import FiniteCoverCore
namespace FiniteSieveNative
abbrev Factor := FiniteCover.Factor
abbrev Row := Nat × Nat
def removeDuplicates : List Nat → List Nat
  | [] => []
  | a::t =>
    let tail := removeDuplicates t
    if a ∈ tail then tail else a::tail
def powerPhi (p : Nat) : Nat → Nat
  | 0 => 1
  | k+1 => p^k*(p-1)

def rows : List Factor → List Row
  | [] => [(1,1)]
  | (p,e)::F =>
    let tail := rows F
    (List.range (e+1)).flatMap fun i =>
      tail.map fun r => (p^i*r.1,powerPhi p i*r.2)

def proper (n : Nat) (F : List Factor) := (rows F).filter (fun r => decide (1<r.1 ∧ r.1<n))

def orderList (n : Nat) (F : List Factor) := removeDuplicates ((proper n F).map Prod.fst)

def weight (F : List Factor) (s : Nat) := ((rows F).lookup s).getD 0

def smoothTest (n : Nat) (D : List Nat) (w : Nat → Nat) (select : Nat → Bool) :=
  let inside := D.filter select
  let outside := D.filter (fun s => !select s)
  let mass := ((outside.map fun s => w (n/s)).sum)
  inside.all (fun s => inside.all fun t => decide (¬n∣s*t)) &&
    outside.all fun t => decide (3*mass+2 ≤
      ((inside.filter (fun s => decide (n∣s*t))).map fun s => w (n/s)).sum)

def oriented (n : Nat) (w : Nat → Nat) (s : Nat) :=
  decide (w (n/s) < w s ∨ (w (n/s) = w s ∧ n/s < s))

def orientedWeight (n : Nat) (D : List Nat) (w : Nat → Nat) :=
  ((D.filter (oriented n w)).map w).sum + (if D.any (fun s => decide (n/s=s)) then 1 else 0)

def rank (F : List Factor) (g : Nat) :=
  (F.map fun t => ((List.range t.2).countP fun j => decide (t.1^(j+1)∣g))).sum

def pass (F : List Factor) (n : Nat) :=
  let D := orderList n F
  let table := rows F
  let w := fun s => (table.lookup s).getD 0
  let H := D.length+2+3*FiniteCover.ceilBits n+12
  let A := orientedWeight n D w
  decide (50≤H ∧ 144*H^2≤A ∧ 576*n≤A^2) ||
    smoothTest n D w (fun g => decide (2*rank F g < (F.map Prod.snd).sum)) ||
    smoothTest n D w (fun g => oriented n w (n/g))
def cheap (F : List Factor) (n : Nat) : Bool :=
  match F with
  | [] => false
  | x::xs =>
    let p := x.1
    let q := ((x::xs).getLast (by simp)).1
    let m := n/p
    let A := m-m/q
    let H := FiniteCover.tauShape (FiniteCover.shape (x::xs))+3*FiniteCover.ceilBits n+12
    decide (p∣n ∧ q∣m ∧ (q≠p ∨ p^3∣n) ∧ 50≤H ∧ 144*H^2≤A ∧ 576*n≤A^2)
end FiniteSieveNative

