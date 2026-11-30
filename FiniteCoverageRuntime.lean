import FiniteSieveNative
import ResidualIndex

namespace FiniteCoverageRuntime
open FiniteCover

def accepted (F : List Factor) (n : Nat) : Bool :=
  FiniteSieveNative.cheap F n || ResidualIndex.mem n || FiniteSieveNative.pass F n

def checkAll : Bool :=
  let pool := lazyPrimes 227023 2
  (shapes 33 33 2 (2^34-1)).all fun es =>
    (fastBlock (missed accepted) pool (2^34-1) es).isEmpty

end FiniteCoverageRuntime
