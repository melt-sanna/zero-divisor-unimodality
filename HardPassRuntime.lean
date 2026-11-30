import IndexedReplay
import DispatchWithGap

namespace HardPassRuntime
open Rather.FiniteVerifier

/-- The split mask is an untrusted scheduling hint. Each chosen side proves
the same literal graph conclusion. -/
def mask : ByteArray := (include_str "finite-proof-data"/"small-pass.txt").toUTF8
def bit (slot : Nat) := (ResidualIndex.digit mask (slot/6)).testBit (slot%6)

def numeric (n : Nat) (F : List FastOrders.Factor) := dispatchWithGap F n

def point (slot n : Nat) : Bool :=
  bit slot || decide (n≤2048) || IndexedReplay.withFactors numeric n (IndexedReplay.proposal n)

def checkAll : Bool := (List.range 117628).all (PageTraversal.checkPage point)

theorem point_sound (slot n : Nat) (hbit : bit slot=false) (big : 2048<n)
    (pass : point slot n=true) : ZeroDivisors.Unimodal (ZeroDivisors.coefficients n) := by
  exact IndexedReplay.withFactors_sound numeric
    (fun m hm F eq pr sort ok => dispatchWithGap_sound F m hm eq pr sort ok)
    n (IndexedReplay.proposal n) (by simpa [point,hbit,show ¬n≤2048 by omega] using pass)

end HardPassRuntime
