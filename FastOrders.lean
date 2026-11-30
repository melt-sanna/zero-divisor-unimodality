import SmallShapes
import Mathlib.Data.Nat.Factorization.Basic

namespace FastOrders

abbrev Factor := ℕ × ℕ
abbrev Row := ℕ × ℕ

def value (F : List Factor) := (F.map fun t => t.1^t.2).prod

def powerPhi (p : ℕ) : ℕ → ℕ
  | 0 => 1
  | k+1 => p^k*(p-1)

def rows : List Factor → List Row
  | [] => [(1,1)]
  | (p,e)::F =>
    let tail := rows F
    (List.range (e+1)).flatMap fun i =>
      tail.map fun r => (p^i*r.1,powerPhi p i*r.2)

theorem row_orders (F : List Factor) (pr : ∀ t ∈ F, t.1.Prime) (s : ℕ) :
    (∃ r ∈ rows F, r.1=s) ↔ s∣value F := by
  induction F generalizing s with
  | nil => simp [rows,value,eq_comm]
  | cons t F ih =>
    rcases t with ⟨p,e⟩
    have pp := pr (p,e) (by simp)
    have tail := ih (fun t ht => pr t (by simp [ht]))
    constructor
    · rintro ⟨v,hv,rfl⟩
      obtain ⟨i,hi,h⟩ := List.mem_flatMap.mp hv
      obtain ⟨r,hrTail,rfl⟩ := List.mem_map.mp h
      have le : i≤e := by have h := List.mem_range.mp hi; omega
      exact Nat.mul_dvd_mul (pow_dvd_pow p le) ((tail _).mp ⟨r,hrTail,rfl⟩)
    · intro d
      obtain ⟨a,b,ha,hb,eq⟩ := Nat.dvd_mul.mp (show s∣p^e*value F from d)
      obtain ⟨i,hi,rfl⟩ := (Nat.dvd_prime_pow pp).mp ha
      obtain ⟨r,hr,hb'⟩ := (tail b).mpr hb
      refine ⟨_,List.mem_flatMap.mpr ⟨i,List.mem_range.mpr (by omega),List.mem_map.mpr ⟨r,hr,rfl⟩⟩,?_⟩
      simpa [hb'] using eq

private theorem prime_coprime_tail (p : ℕ) (F : List Factor) (pp : p.Prime)
    (pr : ∀ t ∈ F, t.1.Prime) (lt : ∀ t∈F, p<t.1) : p.Coprime (value F) := by
  induction F with
  | nil => simp [value]
  | cons t F ih =>
    have neq := (lt t (by simp)).ne
    have front := Nat.coprime_primes pp (pr t (by simp))
    change p.Coprime (t.1^t.2*value F)
    exact ((front.mpr neq).pow_right _).mul_right
      (ih (fun t ht => pr t (by simp [ht])) (fun t ht => lt t (by simp [ht])))

theorem row_weights (F : List Factor) (pr : ∀ t ∈ F, t.1.Prime)
    (sort : (F.map Prod.fst).Pairwise (· < ·)) (r : Row) (hr : r∈rows F) :
    r.2=r.1.totient := by
  induction F generalizing r with
  | nil => simp [rows] at hr; simp [hr]
  | cons t F ih =>
    rcases t with ⟨p,e⟩
    have pp := pr (p,e) (by simp)
    have ps : ∀ t∈F,t.1.Prime := fun t ht => pr t (by simp [ht])
    have ss := List.pairwise_cons.mp sort
    have cp := prime_coprime_tail p F pp ps (fun t ht => ss.1 _ (List.mem_map_of_mem ht))
    obtain ⟨i,_,h⟩ := List.mem_flatMap.mp hr
    obtain ⟨r,hrTail,rfl⟩ := List.mem_map.mp h
    have dv := (row_orders F ps r.1).mp ⟨_,hrTail,rfl⟩
    have cro : (p^i).Coprime r.1 := (cp.coprime_dvd_right dv).pow_left _
    simp only [Nat.totient_mul cro, ih ps ss.2 r hrTail]
    congr 1
    cases i with
    | zero => simp [powerPhi]
    | succ i => exact (Nat.totient_prime_pow_succ pp i).symm

def proper (n : ℕ) (F : List Factor) := (rows F).filter (fun r => decide (1<r.1 ∧ r.1<n))
def orderList (n : ℕ) (F : List Factor) := ((proper n F).map Prod.fst).dedup
def weight (F : List Factor) (s : ℕ) := ((rows F).lookup s).getD 0

theorem correct_list (n : ℕ) (F : List Factor) (eq : value F=n) (pr : ∀ t ∈ F, t.1.Prime)
    (a : ℕ) : a ∈ orderList n F ↔ a ∈ ZeroDivisors.properOrders n := by
  simp only [orderList,List.mem_dedup,List.mem_map,proper,List.mem_filter,decide_eq_true_eq,
    ZeroDivisors.properOrders,List.mem_range]
  constructor
  · rintro ⟨r,⟨hr,lo,hi⟩,rfl⟩
    exact ⟨hi,lo,eq ▸ (row_orders F pr r.1).mp ⟨r,hr,rfl⟩⟩
  · rintro ⟨hi,lo,dv⟩
    obtain ⟨r,hr,eq'⟩ := (row_orders F pr a).mpr (eq ▸ dv)
    exact ⟨r,⟨hr,eq' ▸ lo,eq' ▸ hi⟩,eq'⟩

private theorem lookup_totient (s : ℕ) (R : List Row) (all : ∀ r ∈ R, r.2 = r.1.totient)
    (present : ∃ r ∈ R, r.1=s) : R.lookup s = some s.totient := by
  induction R with
  | nil => simp at present
  | cons a R ih =>
    rcases a with ⟨k,w⟩
    by_cases same : s=k
    · subst k; simpa using all (s,w) (by simp)
    · simp [List.lookup_cons,show (s==k)=false by simpa using same]
      apply ih (fun r hr => all r (by simp [hr]))
      obtain ⟨r,hr,er⟩ := present
      rcases List.mem_cons.mp hr with h|h
      · subst r; exact (same er.symm).elim
      · exact ⟨r,h,er⟩

theorem weight_of_dvd (F : List Factor) (pr : ∀ t ∈ F, t.1.Prime)
    (sort : (F.map Prod.fst).Pairwise (· < ·)) (s : ℕ) (hs : s ∣ value F) :
    weight F s = s.totient := by
  simp [weight,lookup_totient s (rows F) (row_weights F pr sort) ((row_orders F pr s).mpr hs)]

theorem weight_on (n : ℕ) (F : List Factor) (eq : value F=n)
    (pr : ∀ t ∈ F, t.1.Prime) (sort : (F.map Prod.fst).Pairwise (· < ·)) :
    ∀ s ∈ orderList n F, weight F s=s.totient := by
  intro s hs
  have h := (correct_list n F eq pr s).mp hs
  simp [ZeroDivisors.properOrders] at h
  exact weight_of_dvd F pr sort s (eq ▸ h.2.2)

theorem full_rec (n : ℕ) (hn : 0<n) (F : List Factor) (eq : value F=n)
    (pr : ∀ t ∈ F, t.1.Prime) :
    ZeroDivisors.blockPoly n (ZeroDivisors.vertices n).toFinset =
       ZeroDivisors.orderRec n (Polynomial.X : Polynomial ℤ) (orderList n F) :=
  ZeroDivisors.full_on_orders n hn _ (List.nodup_dedup _) (correct_list n F eq pr)

end FastOrders
