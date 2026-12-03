import Std

namespace EndpointWitness

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

/-- Divided-power coefficients with the factor 256^(2r) cleared.
The entry k multiplies t^(2+3r+k)/(2+3r+k)!. -/
def coeff : Nat → Array Int
  | 0 => #[1]
  | r + 1 => Id.run do
    let old := coeff r
    let mut next := Array.replicate (old.size + 2) (0 : Int)
    for k in [:old.size] do
      let j : Int := (2 + 3*r + k : Nat)
      let c := old[k]!
      next := next.modify k (fun x => x + 255*c)
      next := next.modify (k+1) (fun x => x + 254^2*(j+1)*c)
      next := next.modify (k+2) (fun x => x - 254^2*(j+1)*(j+2)*c)
    return next

def scaledMoment (r : Nat) : Int := Id.run do
  let terms := coeff r
  let mut answer := 0
  for k in [:terms.size] do
    let ratio := fact (5*r+6) / fact (2+3*r+k)
    answer := answer + terms[k]! * (ratio : Int)
  return answer

def polynomial : Array Int := #[1, -15, 63, -98, 62, -15, 1]
def base : Int := 1200 * 256^5
def denominator : Int := 360 * base^12

/-- Numerator of the quadratic form at endpoints 1/256 and 255/256. -/
def numerator : Int := Id.run do
  let ms := ((List.range 13).map scaledMoment).toArray
  let mut answer := 0
  for i in [:7] do
    for j in [:7] do
      let r := i+j
      answer := answer + polynomial[i]! * polynomial[j]! * ms[r]!
        * (254^3)^r * base^(12-r)
  return answer

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem inner_interval_bounds :
    -denominator < 10000 * numerator ∧ 100000 * numerator < -9 * denominator := by
  decide +kernel

#print axioms inner_interval_bounds

end EndpointWitness
