import Std

namespace TerminalShell
set_option maxRecDepth 100000
set_option maxHeartbeats 0

/-- The six digits give independent multiplicities on 01,02,03,12,13,23.
    Internal loops are forced by degree three. -/
def digit (g i : Nat) := g / 4^i % 4
def degrees (g : Nat) : List Nat :=
  let a := digit g 0; let b := digit g 1; let c := digit g 2
  let d := digit g 3; let e := digit g 4; let f := digit g 5
  [a+b+c,a+d+e,b+d+f,c+e+f]
def cubic (g : Nat) : Bool := (degrees g).all fun t => t==1 || t==3

/-- All six bounded multiplicities have one of the codes checked below. -/
def pack (a b c d e f : Fin 4) : Fin 4096 :=
  ⟨a.val+4*b.val+16*c.val+64*d.val+256*e.val+1024*f.val,by omega⟩

theorem pack_digits (a b c d e f : Fin 4) :
    let g := (pack a b c d e f).val
    [digit g 0,digit g 1,digit g 2,digit g 3,digit g 4,digit g 5] =
      [a.val,b.val,c.val,d.val,e.val,f.val] := by
  dsimp [pack,digit]
  simp only [List.cons.injEq, and_true]
  repeat' constructor <;> omega

/-- No singleton is isolated in a cubic graph on four vertices: a loop has degree two.
    Only the three cuts into two pairs remain. -/
def connected (g : Nat) : Bool :=
  let a := digit g 0; let b := digit g 1; let c := digit g 2
  let d := digit g 3; let e := digit g 4; let f := digit g 5
  b+c+d+e > 0 && a+c+d+f > 0 && a+b+e+f > 0

def edges (g : Nat) : List (Nat × Nat) :=
  let pairs : List (Nat × Nat) := [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
  let nonloops := pairs.zipIdx.flatMap fun (p,i) => List.replicate (digit g i) p
  nonloops ++ (degrees g).zipIdx.filterMap fun (deg,i) => if deg==1 then some (i,i) else none

/-- Identify each incidence by 3 times its vertex plus its local index in 0,1,2.
    Each consecutive pair in the flattened edge list is an edge of the shell. -/
def mate (g : Nat) : List Nat :=
  let ends := (edges g).flatMap fun (v,w) => [v,w]
  let ports := ends.zipIdx.map fun (v,i) => 3*v+((ends.take i).count v)
  (List.range 12).map fun p => ports[Nat.xor (ports.idxOf p) 1]!

/-- Port 0 is the terminal and local ports 1,2,3 face the shell. -/
def walk (m : List Nat) (s : Nat) : Nat → Nat → Nat → Nat × Nat
  | 0,_,_ => (4,0)
  | fuel+1,v,p =>
    let q := Nat.xor p ((s / 3^v)%3+1)
    if q==0 then (v,1) else
      let e := m[3*v+q-1]!
      let r := walk m s fuel (e/3) (e%3+1)
      (r.1,r.2+1)

def endpoint (m : List Nat) (s : Nat) : Nat :=
  let r := walk m s 8 0 0
  let t := walk m s 8 (if r.1==1 then 2 else 1) 0
  if r.1<4 && t.1<4 && r.2+t.2==8 then r.1 else 0

def histogram (m : List Nat) : List Nat :=
  let out := (List.range 81).map (endpoint m)
  [out.count 1,out.count 2,out.count 3]

def patterns : List (List Nat) :=
  [[8,8,16],[8,8,8],[12,12,20],[16,20,24],[22,22,22]]
def shellCodes := (List.range 4096).filter cubic

-- No external graph or signature table is imported.
theorem numberCubic : shellCodes.length = 47 := by rfl
theorem numberConnected : (shellCodes.filter connected).length = 35 := by rfl

def ins (x : Nat) : List Nat → List Nat
  | [] => [x]
  | y::t => if x≤y then x::y::t else y::ins x t

def order (xs : List Nat) := xs.foldr ins []
def sortedHist (g : Nat) := order (histogram (mate g))
def check (g : Nat) : Bool :=
  let h := histogram (mate g)
  if connected g then
    patterns.contains (order h) && h.all (fun x => decide (h.sum ≤ 4*x))
  else (h.filter (fun x => x != 0)).length==1

theorem check_all : shellCodes.all check = true := by rfl

theorem classification (g : Fin 4096) (hg : cubic g = true) :
    check g = true := by
  apply List.all_eq_true.mp check_all
  exact List.mem_filter.mpr ⟨List.mem_range.mpr g.isLt,hg⟩

theorem connected_signature (g : Fin 4096) (hg : cubic g = true) (hc : connected g = true) :
    sortedHist g ∈ patterns ∧
      ∀ k ∈ histogram (mate g), (histogram (mate g)).sum ≤ 4*k := by
  have h := classification g hg
  simpa [check,hc,Bool.and_eq_true,List.all_eq_true,sortedHist] using h

theorem disconnected_pure (g : Fin 4096) (hg : cubic g = true) (hc : connected g = false) :
    ((histogram (mate g)).filter (fun x => x != 0)).length=1 := by
  have h := classification g hg
  simpa [check,hc] using h

def allPatterns : List (List Nat) := patterns ++ [[0,0,16],[0,0,24],[0,0,36]]

/-- Each entry counts labelled multiplicity matrices, not individual port labelings. -/
theorem exactCensus : allPatterns.map ((shellCodes.map sortedHist).count) =
    [12,4,12,6,1,3,6,3] := by rfl

/-- Independent local numbering of the three shell ports at each vertex. -/
def factorial : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*factorial n
def portNumberings (g : Nat) : Nat :=
  1296 / (2^((degrees g).count 1) * ((List.range 6).map (fun i => factorial (digit g i))).prod)
theorem numberPortPairings : (shellCodes.map portNumberings).sum = 10395 := by rfl

#print axioms pack_digits
#print axioms numberPortPairings
#print axioms exactCensus
#print axioms connected_signature
#print axioms disconnected_pure
end TerminalShell



