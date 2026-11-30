import FiniteSieve

namespace FiniteSieve
open ZeroDivisors

/-- An exact independent set of size n/p - n/p/q in a certified shape. -/
theorem simple_alpha (n p q : ℕ) (hn : 0<n) (pp : p.Prime) (qp : q.Prime)
    (pd : p∣n) (qd : q∣n/p) (sep : q≠p ∨ p^3∣n) :
    n/p - n/p/q ≤ graphAlpha n := by
  let m := n/p
  have e : p*m=n := Nat.mul_div_cancel' pd
  have pos : 0<m := Nat.div_pos (Nat.le_of_dvd hn pd) pp.pos
  have obstruct (x y : ℕ) (d : p*m ∣ (p*x)*(p*y)) : q∣x*y := by
    rcases sep with ne | h
    · have neq : ¬q∣p := fun bad => ne (((Nat.dvd_prime pp).mp bad).resolve_left qp.ne_one)
      have h₁ := qd.trans ((dvd_mul_left m p).trans d)
      rw [show p*x*(p*y)=p*(p*(x*y)) by ring] at h₁
      exact (qp.dvd_mul.mp ((qp.dvd_mul.mp h₁).resolve_left neq)).resolve_left neq
    · by_cases eq : q=p
      · subst q
        have hh : (p*p)*p ∣ (p*p)*(x*y) := by
          rw [show p*p*p=p^3 by ring,show p*p*(x*y)=(p*x)*(p*y) by ring]
          exact (e ▸ h).trans d
        exact Nat.dvd_of_mul_dvd_mul_left (Nat.mul_pos pp.pos pp.pos) hh
      · have ne : ¬q∣p := fun bad => eq (((Nat.dvd_prime pp).mp bad).resolve_left qp.ne_one)
        have h₁ := qd.trans ((dvd_mul_left m p).trans d)
        rw [show p*x*(p*y)=p*(p*(x*y)) by ring] at h₁
        exact (qp.dvd_mul.mp ((qp.dvd_mul.mp h₁).resolve_left ne)).resolve_left ne
  obtain ⟨S,hS,sz⟩ := multiple_witness_exact p m q pp qp pos qd obstruct
  rw [e] at hS
  obtain ⟨sub,ok⟩ := Finset.mem_filter.mp hS
  have all : S∈allGraphSets n (vertices n).toFinset :=
    Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr (Finset.mem_powersetCard.mp sub).1,ok⟩
  change m-m/q ≤ graphAlpha n
  rw [← sz]
  exact Finset.le_sup (f:=Finset.card) all

def cheap (F : List FastOrders.Factor) (n : ℕ) : Bool :=
  match F with
  | [] => false
  | x::xs =>
    let p := x.1
    let q := ((x::xs).getLast (by simp)).1
    let m := n/p
    let A := m-m/q
    let H := FiniteCover.tauShape (FiniteCover.shape (x::xs))+3*FiniteCover.ceilBits n+12
    decide (p∣n ∧ q∣m ∧ (q≠p ∨ p^3∣n) ∧ 50≤H ∧ 144*H^2≤A ∧ 576*n≤A^2)

theorem cheap_sound (n : ℕ) (hn : 2≤n) (yes : cheap (FiniteCover.factors n) n=true) :
    Unimodal (coefficients n) := by
  have tau := FiniteCover.canonical_tau n (by omega)
  cases eq : FiniteCover.factors n with
  | nil => simp [eq,cheap] at yes
  | cons x xs =>
    let q := ((x::xs).getLast (by simp)).1
    let H := FiniteCover.tauShape (FiniteCover.shape (x::xs))+3*FiniteCover.ceilBits n+12
    rw [eq] at tau yes
    change decide (_ ∧ _ ∧ (_ ∨ _) ∧ 50≤H ∧ _ ∧ _) = true at yes
    obtain ⟨pd,qd,sep,hH,ha,hs⟩ := of_decide_eq_true yes
    have front := (FiniteCover.factors_valid n x (by simp [eq])).1
    have hm : (x::xs).getLast (by simp) ∈ FiniteCover.factors n := by rw [eq]; exact List.getLast_mem _
    have back : q.Prime := (FiniteCover.factors_valid n _ hm).1
    have a := simple_alpha n x.1 q (by omega) front back pd qd sep
    have ord := orders_le_divisors n (by omega)
    apply sufficient n (FiniteCover.ceilBits n) H (by omega) (FiniteCover.ceilBits_bound n)
      (by dsimp [H]; omega) hH (ha.trans a)
    have rt := Nat.sqrt_le n
    apply le_trans _ a
    nlinarith only [rt,hs]

end FiniteSieve
