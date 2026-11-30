import IndexedReplay
import ResidualAcceleration

namespace SmallPassRuntime
open Rather.FiniteVerifier

def mask : ByteArray := (include_str "finite-proof-data"/"small-pass.txt").toUTF8
def bit (slot : Nat) : Bool := (ResidualIndex.digit mask (slot/6)).testBit (slot%6)

def accept (n : Nat) (F : List FastOrders.Factor) := cachedAutomatic n F false

def smallPoint (slot n : Nat) : Bool :=
  !bit slot || IndexedReplay.withFactors accept n (IndexedReplay.proposal n)

def checkPages (count : Nat) : Bool := (List.range count).all (PageTraversal.checkPage smallPoint)

theorem point_sound (slot n : Nat) (chosen : bit slot = true) (pass : smallPoint slot n = true) :
    ZeroDivisors.Unimodal (ZeroDivisors.coefficients n) := by
  refine IndexedReplay.withFactors_sound accept ?_ n (IndexedReplay.proposal n) ?_
  · intro m hm F prod pr sort ok
    apply automatically_sound hm F prod pr sort
    simpa only [accept,cachedAutomatic_eq,Bool.false_eq_true,if_false] using ok
  · simpa [smallPoint,chosen] using pass

end SmallPassRuntime
