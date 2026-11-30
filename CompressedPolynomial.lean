import BlockPolynomial
import DivisorClasses
namespace ZeroDivisors
open Polynomial Finset
@[simp] theorem blockPoly_empty (n : ℕ) : blockPoly n ∅ = 1 := by
  have h : allGraphSets n ∅ = {∅} := by ext s; simp [allGraphSets]; grind
  simp [blockPoly,h]

@[simp] theorem blockPoly_single (n a : ℕ) : blockPoly n {a} = 1 + X := by
  have e : allGraphSets n {a} = {∅, {a}} := by
    ext S
    simp only [allGraphSets, mem_filter, mem_powerset, mem_insert, mem_singleton]
    constructor
    · intro ⟨h,_⟩
      by_cases ha : a ∈ S
      · exact Or.inr (Subset.antisymm h (singleton_subset_iff.mpr ha))
      · left; apply eq_empty_iff_forall_notMem.mpr
        intro x hx; exact ha (mem_singleton.mp (h hx) ▸ hx)
    · rintro (rfl | rfl) <;> simp
  simp [blockPoly, e]

theorem blockPoly_free (n : ℕ) (V : Finset ℕ)
    (free : ∀ a ∈ V, ∀ b ∈ V, a ≠ b → (a*b)%n ≠ 0) :
    blockPoly n V = (1+X)^V.card := by
  classical
  induction V using Finset.induction_on with
  | empty => simp
  | @insert a V ha ih =>
    have d := blockPoly_delete n {a} V ∅
      (Finset.disjoint_singleton_left.mpr ha) (by simp)
      (by simpa using fun b (hb : b ∈ V) => free a (by simp) b (by simp [hb]) (fun e => ha (e ▸ hb)))
      (by simp)
    simp only [union_empty, singleton_union, blockPoly_single] at d
    rw [d, ih (fun u hu v hv => free u (by simp [hu]) v (by simp [hv])), card_insert_of_notMem ha, pow_succ]
    ring

theorem blockPoly_clique (n : ℕ) (V : Finset ℕ)
    (edge : ∀ a ∈ V, ∀ b ∈ V, a ≠ b → (a*b)%n = 0) :
    blockPoly n V = 1 + (V.card : ℤ) • X := by
  classical
  induction V using Finset.induction_on with
  | empty => simp
  | @insert a V ha ih =>
    have d := blockPoly_delete n {a} ∅ V (by simp)
      (Finset.disjoint_singleton_left.mpr ha) (by simp)
      (by simpa using fun b (hb : b ∈ V) => edge a (by simp) b (by simp [hb]) (fun e => ha (e ▸ hb)))
    simp only [union_empty, empty_union, singleton_union, blockPoly_single, blockPoly_empty, mul_one] at d
    rw [d, ih (fun u hu v hv => edge u (by simp [hu]) v (by simp [hv])), card_insert_of_notMem ha]
    simp [add_smul]
    ring
end ZeroDivisors

namespace ZeroDivisors
open Finset Polynomial
def classUnion (n : ℕ) (L : List ℕ) :=
  (vertices n).toFinset.filter (fun a => orderClass n a ∈ L)

def validOrder (n s : ℕ) := s ∣ n ∧ 1 < s ∧ s < n

theorem order_size (n s : ℕ) (hn : 0 < n) (hs : validOrder n s) :
    (classUnion n [s]).card = s.totient := by
  obtain ⟨hd,hl,hh⟩ := hs
  have inv := Nat.div_div_self hd hn.ne'
  have hg : n/s ∣ n := Nat.div_dvd_of_dvd hd
  have lo : 1 < n/s := by
    have e := Nat.mul_div_cancel' hd
    by_contra! he
    have := Nat.mul_le_mul_left s he
    simp_all
    omega
  have hi : n/s < n := Nat.div_lt_self hn hl
  rw [← inv, ← class_size n (n/s) hn hg lo hi]
  congr 1
  ext a
  simp only [classUnion, mem_filter, List.mem_singleton, orderClass]
  apply and_congr_right
  intro _
  constructor
  · intro e
    rw [inv] at e
    rw [← e, Nat.div_div_self (Nat.gcd_dvd_left n a) hn.ne']
  · intro e; rw [e, inv]

def orderRec {R : Type*} [Ring R] (n : ℕ) (x : R) (L : List ℕ) : R :=
  match L with
  | [] => 1
  | s :: tail =>
    orderRec n x tail +
      (if s*s ∣ n then (s.totient : R)*x else (1+x)^s.totient - 1) *
      orderRec n x (tail.filter (fun t => decide (¬ s*t ∣ n)))
termination_by L.length
decreasing_by all_goals simp_wf; all_goals first | omega | simpa using List.length_filter_le (fun t => !decide (s*t.val ∣ n)) tail.attach
end ZeroDivisors


namespace ZeroDivisors
open Finset Polynomial
private theorem mem_classes {n a : ℕ} {L : List ℕ} :
    a ∈ classUnion n L ↔ a ∈ vertices n ∧ orderClass n a ∈ L := by simp [classUnion]

private theorem single_value (n s : ℕ) (hn : 0<n) (hs : validOrder n s) :
    blockPoly n (classUnion n [s]) - 1 =
    (if s*s ∣ n then (s.totient : Polynomial ℤ)*X else (1+X)^s.totient - 1) := by
  have eq {a : ℕ} (ha : a ∈ classUnion n [s]) : orderClass n a = s :=
    List.mem_singleton.mp (mem_classes.mp ha).2
  by_cases h : s*s ∣ n
  · rw [if_pos h, blockPoly_clique, order_size n s hn hs]
    · simp
    · intro a ha b hb _
      apply Nat.mod_eq_zero_of_dvd
      simpa [product_dvd_iff_class_product _ _ _ hn, eq ha, eq hb] using h
  · rw [if_neg h, blockPoly_free, order_size n s hn hs]
    intro a ha b hb _ he
    have := (product_dvd_iff_class_product _ _ _ hn).mp (Nat.dvd_of_mod_eq_zero he)
    exact h (by simpa [eq ha, eq hb] using this)

theorem classUnion_recurrence (n s : ℕ) (tail : List ℕ) (hn : 0<n)
    (hs : validOrder n s) (fresh : s ∉ tail) :
    blockPoly n (classUnion n (s::tail)) = blockPoly n (classUnion n tail) +
      (if s*s ∣ n then (s.totient : Polynomial ℤ)*X else (1+X)^s.totient - 1) *
      blockPoly n (classUnion n (tail.filter (fun t => decide (¬s*t ∣ n)))) := by
  let U := classUnion n [s]
  let B := classUnion n (tail.filter (fun t => decide (¬s*t ∣ n)))
  let D := classUnion n (tail.filter (fun t => decide (s*t ∣ n)))
  have bu : B ∪ D = classUnion n tail := by ext a; simp [B,D,mem_classes]; tauto
  have allc : U ∪ B ∪ D = classUnion n (s::tail) := by
    rw [union_assoc,bu]; ext a; simp [U,mem_classes]; tauto
  have disB : Disjoint U B := by
    apply Finset.disjoint_left.mpr; intro a ha hb
    simp [U,B,mem_classes] at ha hb; exact fresh (ha.2 ▸ hb.2.1)
  have disD : Disjoint U D := by
    apply Finset.disjoint_left.mpr; intro a ha hd
    simp [U,D,mem_classes] at ha hd; exact fresh (ha.2 ▸ hd.2.1)
  have d := blockPoly_delete n U B D disB disD
    (by intro a ha b hb he; simp [U,mem_classes] at ha; simp [B,mem_classes] at hb
        exact hb.2.2 (ha.2 ▸ (product_dvd_iff_class_product _ _ _ hn).mp (Nat.dvd_of_mod_eq_zero he)))
    (by intro a ha b hb; simp [U,mem_classes] at ha; simp [D,mem_classes] at hb
        apply Nat.mod_eq_zero_of_dvd
        rw [product_dvd_iff_class_product _ _ _ hn,ha.2]; exact hb.2.2)
  rw [allc,bu,single_value n s hn hs] at d
  exact d
end ZeroDivisors

namespace ZeroDivisors
open Finset Polynomial
theorem orderRec_correct (n : ℕ) (hn : 0<n) (L : List ℕ) (nd : L.Nodup)
    (valid : ∀ s ∈ L, validOrder n s) :
    blockPoly n (classUnion n L) = orderRec n (X : Polynomial ℤ) L := by
  cases hl : L with
  | nil => simp [classUnion,orderRec]
  | cons s tail =>
    subst L
    let F := tail.filter (fun t => decide (¬s*t ∣ n))
    have vt : ∀ t ∈ tail, validOrder n t := fun t ht => valid t (by simp [ht])
    have vf : ∀ t ∈ F, validOrder n t := fun t ht => vt t (List.mem_filter.mp ht).1
    rw [classUnion_recurrence n s tail hn (valid s (by simp)) (List.nodup_cons.mp nd).1,
      orderRec_correct n hn tail (List.nodup_cons.mp nd).2 vt,
      orderRec_correct n hn F ((List.nodup_cons.mp nd).2.filter _) vf, orderRec.eq_2]
termination_by L.length
decreasing_by all_goals subst_vars; all_goals simp_wf <;> exact List.length_filter_le _ _

def properOrders (n : ℕ) := (List.range n).filter (fun s => decide (1<s ∧ s ∣ n))

theorem full_orderRec (n : ℕ) (hn : 0<n) :
    blockPoly n (vertices n).toFinset = orderRec n (X : Polynomial ℤ) (properOrders n) := by
  have allv : classUnion n (properOrders n) = (vertices n).toFinset := by
    ext a
    simp only [mem_classes, List.mem_toFinset, and_iff_left_iff_imp]
    intro ha
    obtain ⟨lt,ne,hg⟩ := (vertex_iff_gcd n a hn).mp ha
    have d := Nat.gcd_dvd_left n a
    have pos := Nat.gcd_pos_of_pos_left a hn
    have gsmall : n.gcd a < n := lt_of_le_of_lt (Nat.le_of_dvd (Nat.pos_of_ne_zero ne) (Nat.gcd_dvd_right n a)) lt
    have ord : 1 < orderClass n a := by
      change 1 < n / n.gcd a
      have e := Nat.mul_div_cancel' d
      by_contra! he
      have := Nat.mul_le_mul_left (n.gcd a) he
      simp_all
      omega
    simp [properOrders,orderClass,Nat.div_lt_self hn hg,Nat.div_dvd_of_dvd d] at *
    exact ord
  rw [← allv]
  apply orderRec_correct n hn _ (List.nodup_range.filter _)
  intro s hs
  simpa [validOrder, properOrders, and_comm, and_left_comm, and_assoc] using hs
end ZeroDivisors



namespace ZeroDivisors
theorem orderRec_coeff (n k : ℕ) (hn : 0 < n) :
    (orderRec n (Polynomial.X : Polynomial ℤ) (properOrders n)).coeff k = (coefficient n k : ℤ) := by
  rw [← full_orderRec n hn, blockPoly_coeff, graphCount_eq_coefficient]
end ZeroDivisors
