import BudgetTail
import FactoredGrowth

namespace Rather.FiniteVerifier
open Finset ZeroDivisors

private def fiberContribution (w : ℕ → ℕ) (n m s : ℕ) : ℚ :=
  ((if s*s∣n then w s else 1 : ℕ):ℚ)*(decay m+decay (m-blockSize w n s))

private def directFiber (w : ℕ → ℕ) (n x : ℕ) : ℚ :=
  let y := n/x
  let m := max (blockSize w n x) (blockSize w n y)
  decay m + (if x=y then fiberContribution w n m x
    else fiberContribution w n m x + fiberContribution w n m y)

/-- Each full complementary pair is visited once, from its smaller member. -/
def directTiltBound (w : ℕ → ℕ) (n : ℕ) (L : List ℕ) : ℚ :=
  ((L.filter (fun x => decide (x≤n/x))).map (directFiber w n)).prod

private theorem complement_mem {n L w} (tab : OrderTableOK n L w) (hn : 0<n)
    {x : ℕ} (hx : x∈L) : n/x∈L := by
  obtain ⟨dvd,lo,hi⟩ := tab.valid x hx
  apply (tab.mem_iff _).mpr
  have pos : 1<n/x := by
    by_contra! bad
    have h := Nat.mul_le_mul_left x bad
    rw [Nat.mul_div_cancel' dvd,mul_one] at h
    omega
  simp [properOrders,Nat.div_lt_self hn lo,pos,Nat.div_dvd_of_dvd dvd]

private theorem fiber_members {n L w} (tab : OrderTableOK n L w) (hn : 0<n)
    {x : ℕ} (hx : x∈L) (le : x≤n/x) :
    L.toFinset.filter (fun s => pairKey n s=x) = {x,n/x} := by
  ext s
  simp only [Finset.mem_filter,List.mem_toFinset,Finset.mem_insert,Finset.mem_singleton]
  constructor
  · rintro ⟨hs,key⟩
    rcases min_choice s (n/s) with a|a
    · exact Or.inl (a.symm.trans key)
    · have e := a.symm.trans key
      rw [← e,Nat.div_div_self (tab.valid s hs).1 hn.ne']
      exact Or.inr rfl
  · rintro (rfl|rfl)
    · exact ⟨hx,min_eq_left le⟩
    · exact ⟨complement_mem tab hn hx,by simp [pairKey,Nat.div_div_self (tab.valid x hx).1 hn.ne', min_eq_right le]⟩

private theorem matchFiber {n L w} (tab : OrderTableOK n L w) (hn : 0<n)
    {x : ℕ} (hx : x∈L) (le : x≤n/x) : normalizedFiber w n L x = directFiber w n x := by
  let y := n/x
  let m := max (blockSize w n x) (blockSize w n y)
  have members := fiber_members tab hn hx le
  have hy : y∈L := complement_mem tab hn hx
  have ky : pairKey n y=x := by simp [pairKey,y,Nat.div_div_self (tab.valid x hx).1 hn.ne',min_eq_right le]
  have kx : pairKey n x=x := min_eq_left le
  have cap : keyCap w n L x=m := by
    apply Nat.le_antisymm
    · apply Finset.sup_le
      intro s hs
      by_cases e : pairKey n s=x
      · rw [if_pos e]
        have h : s∈L.toFinset.filter (fun t => pairKey n t=x) := Finset.mem_filter.mpr ⟨hs,e⟩
        rw [members] at h
        simp only [Finset.mem_insert,Finset.mem_singleton] at h
        rcases h with rfl|rfl
        · exact le_max_left .. 
        · exact le_max_right .. 
      · simp [e]
    · apply max_le
      · simpa [kx,keyCap] using Finset.le_sup (f:=fun s => if pairKey n s=x then blockSize w n s else 0)
          (List.mem_toFinset.mpr hx)
      · simpa [ky,keyCap] using Finset.le_sup (f:=fun s => if pairKey n s=x then blockSize w n s else 0)
          (List.mem_toFinset.mpr hy)
  unfold normalizedFiber
  rw [cap]
  change decay m + (L.map (fun s => if pairKey n s=x then fiberContribution w n m s else 0)).sum = _
  rw [← List.sum_toFinset _ tab.nodup,← Finset.sum_filter,members]
  by_cases e : x=n/x
  · unfold directFiber
    dsimp only
    rw [if_pos e,← e]
    simp [m,y,←e]
  · simp [directFiber,m,y,e]

theorem directTiltBound_eq {n L w} (tab : OrderTableOK n L w) (hn : 0<n) :
    directTiltBound w n L = tiltedBound w n L := by
  let reps := L.filter (fun x => decide (x≤n/x))
  have eq : reps.toFinset = pairClasses n L := by
    ext x
    constructor
    · intro h
      obtain ⟨hx,le⟩ := List.mem_filter.mp (List.mem_toFinset.mp h)
      exact Finset.mem_image.mpr ⟨x,List.mem_toFinset.mpr hx,min_eq_left (of_decide_eq_true le)⟩
    · intro h
      obtain ⟨s,hs,rfl⟩ := Finset.mem_image.mp h
      have hit := List.mem_toFinset.mp hs
      apply List.mem_toFinset.mpr
      apply List.mem_filter.mpr
      by_cases le : s≤n/s
      · simpa [pairKey,min_eq_left le] using And.intro hit (decide_eq_true le)
      · have lt : n/s≤s := by omega
        simp [pairKey,Nat.div_div_self (tab.valid s hit).1 hn.ne',lt,complement_mem tab hn hit]
  change (reps.map (directFiber w n)).prod = _
  rw [← List.prod_toFinset _ (tab.nodup.filter _)]
  unfold tiltedBound
  rw [← eq]
  apply Finset.prod_congr rfl
  intro x hx
  obtain ⟨hit,le⟩ := List.mem_filter.mp (List.mem_toFinset.mp hx)
  exact (matchFiber tab hn hit (of_decide_eq_true le)).symm
def directError (w : ℕ → ℕ) (n : ℕ) (L : List ℕ) (A cut : ℕ) : ℚ :=
  directTiltBound w n L * ((2*A+1:ℕ):ℚ) * decay (A-cut)

theorem directError_eq {n L w} (tab : OrderTableOK n L w) (hn : 0<n) (A cut : ℕ) :
    directError w n L A cut = weightedError w n L A cut := by
  simp only [directError,weightedError,directTiltBound_eq tab hn]

end Rather.FiniteVerifier

