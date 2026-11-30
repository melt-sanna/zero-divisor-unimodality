import ResidualIndex

namespace PageTraversal

/-- Reconstruct one modulus from its sorted-table page and within-page offset. -/
def modulusAt (page offset : Nat) :=
  2048*page + ResidualIndex.lowAt (ResidualIndex.pageStart page + offset)

def pageSize (page : Nat) := ResidualIndex.pageStart (page+1) - ResidualIndex.pageStart page

/-- The checker may use the table slot to retrieve untrusted hints. -/
def checkPage (check : Nat → Nat → Bool) (page : Nat) :=
  (List.range (pageSize page)).all fun offset =>
    check (ResidualIndex.pageStart page + offset) (modulusAt page offset)

/-- Group pages into shards so replay may be distributed. -/
def checkShard (check : Nat → Nat → Bool) (width shard : Nat) :=
  (List.range (min width (117628-shard*width))).all fun off => checkPage check (shard*width+off)

attribute [local irreducible] ResidualIndex.pageStart ResidualIndex.lowAt

theorem from_pages (check : Nat → Nat → Bool) {P : Nat → Prop}
    (sound : ∀ i n, check i n=true → P n)
    (pages : ∀ p<117628, checkPage check p=true) :
    ∀ n, ResidualIndex.mem n=true → P n := by
  intro n hn
  have bound := ResidualIndex.mem_page_bound n hn
  obtain ⟨i,lo,hi,eq⟩ := ResidualIndex.mem_witness n hn
  have h := List.all_eq_true.mp (pages (n/2048) bound) (i-ResidualIndex.pageStart (n/2048))
    (List.mem_range.mpr (show _ < pageSize _ by unfold pageSize; omega))
  apply sound i n
  simpa only [modulusAt, Nat.add_sub_of_le lo,←eq] using h

theorem from_shards (check : Nat → Nat → Bool) {P : Nat → Prop}
    (width count : Nat) (pos : 0<width) (enough : 117628≤count*width)
    (sound : ∀ i n, check i n=true → P n)
    (ok : (List.range count).all (fun j => checkShard check width j) = true) :
    ∀ n, ResidualIndex.mem n=true → P n := by
  apply from_pages check sound
  intro p hp
  have bound : p/width < count := (Nat.div_lt_iff_lt_mul pos).mpr (by omega)
  have each := List.all_eq_true.mp ok _ (List.mem_range.mpr bound)
  have eq : p/width*width+p%width=p := by simpa only [Nat.mul_comm width] using Nat.div_add_mod p width
  have rem := Nat.mod_lt p pos
  have h := List.all_eq_true.mp each (p%width) (List.mem_range.mpr (by omega))
  simpa only [eq] using h

end PageTraversal
