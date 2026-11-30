import EasyLeaf
import FiniteSieveNative
namespace FiniteSieveNative

theorem pass_eq (F : List FastOrders.Factor) (n : Nat) : FiniteSieveNative.pass F n = FiniteSieve.pass F n := by
  have ph (p e : Nat) : FiniteSieveNative.powerPhi p e = FastOrders.powerPhi p e := by cases e <;> rfl
  have rows (f : List FastOrders.Factor) : FiniteSieveNative.rows f = FastOrders.rows f := by
    induction f with
    | nil => rfl
    | cons a f ih => rcases a with ⟨p,e⟩; simp only [FiniteSieveNative.rows,FastOrders.rows,ih,ph]
  have de (l : List Nat) : FiniteSieveNative.removeDuplicates l = l.dedup := by
    induction l with
    | nil => rfl
    | cons a t ih => rw [FiniteSieveNative.removeDuplicates,ih,List.dedup_cons']
  have oe : FiniteSieveNative.orderList n F = FastOrders.orderList n F := by
    unfold FiniteSieveNative.orderList FastOrders.orderList
    simp only [de,FiniteSieveNative.proper,FastOrders.proper,rows]
  unfold FiniteSieveNative.pass FiniteSieve.pass
  simp only [oe,rows]
  rfl
theorem cheap_eq (F : List FastOrders.Factor) (n : Nat) : cheap F n = FiniteSieve.cheap F n := by
  cases F <;> rfl

end FiniteSieveNative


