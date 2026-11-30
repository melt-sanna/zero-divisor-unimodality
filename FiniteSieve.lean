import OrientedClasses
import FastOrders
import FiniteCover
import SmoothingArithmetic

namespace FiniteSieve
open ZeroDivisors Finset

/-- This check operates only on an explicit divisor list and a weight table. -/
def smoothTest (n : ℕ) (D : List ℕ) (w : ℕ → ℕ) (select : ℕ → Bool) :=
  let inside := D.filter select
  let outside := D.filter (fun s => !select s)
  let mass := ((outside.map fun s => w (n/s)).sum)
  inside.all (fun s => inside.all fun t => decide (¬n∣s*t)) &&
    outside.all fun t => decide (3*mass+2 ≤
      ((inside.filter (fun s => decide (n∣s*t))).map fun s => w (n/s)).sum)

theorem smoothTest_sound (n : ℕ) (hn : 0<n) (D : List ℕ) (nd : D.Nodup)
    (eq : D.toFinset=properClasses n) (w : ℕ → ℕ)
    (weights : ∀ s∈D, w (n/s)=(n/s).totient) (select : ℕ → Bool)
    (check : smoothTest n D w select=true) : Unimodal (coefficients n) := by
  let I := D.filter select
  let O := D.filter fun s => !select s
  have sub : I.toFinset ⊆ properClasses n := by
    rw [←eq]; intro s hs; exact List.mem_toFinset.mpr (List.mem_filter.mp (List.mem_toFinset.mp hs)).1
  have complement : properClasses n \ I.toFinset = O.toFinset := by
    ext s
    rw [←eq]
    simp [I,O]; tauto
  have sums (R : List ℕ) (nr : R.Nodup) (inD : ∀ s∈R, s∈D) :
      (∑ s∈R.toFinset,(n/s).totient) = (R.map fun s => w (n/s)).sum := by
    rw [← List.sum_toFinset _ nr]
    apply congrArg List.sum
    apply List.map_congr_left
    exact fun s hs => (weights s (inD s (by simpa using hs))).symm
  simp only [smoothTest,Bool.and_eq_true,List.all_eq_true,decide_eq_true_eq] at check
  apply class_certificate_unimodal n hn I.toFinset sub
  · exact fun s hs t ht => check.1 s (List.mem_toFinset.mp hs) t (List.mem_toFinset.mp ht)
  · intro t ht
    rw [complement] at ht ⊢
    have h := check.2 t (List.mem_toFinset.mp ht)
    have same : I.toFinset.filter (fun s => n∣s*t) =
        (I.filter (fun s => decide (n∣s*t))).toFinset := by ext s; simp
    rw [same,sums O (nd.filter _) (fun s hs => (List.mem_filter.mp hs).1),
      sums _ ((nd.filter _).filter _) (fun s hs => (List.mem_filter.mp (List.mem_filter.mp hs).1).1)]
    exact h

def oriented (n : ℕ) (w : ℕ → ℕ) (s : ℕ) :=
  decide (w (n/s) < w s ∨ (w (n/s) = w s ∧ n/s < s))

def orientedWeight (n : ℕ) (D : List ℕ) (w : ℕ → ℕ) :=
  ((D.filter (oriented n w)).map w).sum + (if D.any (fun s => decide (n/s=s)) then 1 else 0)

theorem orientedWeight_le (n : ℕ) (hn : 0<n) (D : List ℕ) (nd : D.Nodup)
    (v : ∀ s ∈ D, validOrder n s) (w : ℕ → ℕ)
    (weights : ∀ s∈D, w s=s.totient ∧ w (n/s)=(n/s).totient) :
    orientedWeight n D w ≤ graphAlpha n := by
  have flt : D.filter (oriented n w) = D.filter (chooseOrder n) := by
    apply List.filter_congr
    intro s hs; simp [oriented,chooseOrder,(weights s hs).1,(weights s hs).2]
  have m : (D.filter (chooseOrder n)).map w = (D.filter (chooseOrder n)).map Nat.totient := by
    apply List.map_congr_left; intro s hs; exact (weights s (List.mem_filter.mp hs).1).1
  simpa [orientedWeight,flt,m,List.any_eq_true] using oriented_size_le n hn D nd v

/-- Count the powers of listed factors dividing g. Used only to propose an
independent set; smoothTest validates the proposal for every actual pair. -/
def rank (F : List FastOrders.Factor) (g : ℕ) :=
  (F.map fun t => ((List.range t.2).countP fun j => decide (t.1^(j+1)∣g))).sum

def pass (F : List FastOrders.Factor) (n : ℕ) :=
  let D := FastOrders.orderList n F
  let w := FastOrders.weight F
  let H := D.length+2+3*FiniteCover.ceilBits n+12
  let A := orientedWeight n D w
  decide (50≤H ∧ 144*H^2≤A ∧ 576*n≤A^2) ||
    smoothTest n D w (fun g => decide (2*rank F g < (F.map Prod.snd).sum)) ||
    smoothTest n D w (fun g => oriented n w (n/g))

theorem pass_sound (F : List FastOrders.Factor) (n : ℕ) (hn : 0<n)
    (eq : FastOrders.value F=n) (pr : ∀ t∈F,t.1.Prime)
    (sort : (F.map Prod.fst).Pairwise (· < ·)) (h : pass F n=true) :
    Unimodal (coefficients n) := by
  let D := FastOrders.orderList n F
  let w := FastOrders.weight F
  have nd : D.Nodup := List.nodup_dedup _
  have spec (s : ℕ) : s∈D ↔ s∈properOrders n := FastOrders.correct_list n F eq pr s
  have valid (s : ℕ) (hs : s∈D) : validOrder n s := by
    have := (spec s).mp hs
    simpa [validOrder,properOrders,and_comm,and_left_comm,and_assoc] using this
  have seteq : D.toFinset = properClasses n := by
    ext s
    simp [spec,properClasses,properOrders,hn.ne',and_comm,and_left_comm]
  have weights (s : ℕ) (hs : s∈D) : w s=s.totient ∧ w (n/s)=(n/s).totient := by
    refine ⟨FastOrders.weight_on n F eq pr sort s hs,FastOrders.weight_of_dvd F pr sort _ ?_⟩
    rw [eq]; exact Nat.div_dvd_of_dvd (valid s hs).1
  simp only [pass,Bool.or_eq_true,decide_eq_true_eq] at h
  rcases h with (size | smooth) | smooth
  · let H := D.length+2+3*FiniteCover.ceilBits n+12
    have len : (properOrders n).length=D.length :=
      (List.perm_ext_iff_of_nodup (List.nodup_range.filter _) nd).mpr (fun s => (spec s).symm) |>.length_eq
    obtain ⟨hH,hA,hs⟩ := size
    have a := orientedWeight_le n hn D nd valid w weights
    have sq := Nat.sqrt_le n
    apply sufficient n (FiniteCover.ceilBits n) H hn (FiniteCover.ceilBits_bound n) (by dsimp [H]; omega)
      hH (le_trans hA a)
    have hroot : 24*n.sqrt ≤ orientedWeight n D w := by
      change 576*n ≤ (orientedWeight n D w)^2 at hs
      nlinarith only [sq,hs]
    exact hroot.trans a
  · exact smoothTest_sound n hn D nd seteq w (fun s hs => (weights s hs).2) _ smooth
  · exact smoothTest_sound n hn D nd seteq w (fun s hs => (weights s hs).2) _ smooth

end FiniteSieve
