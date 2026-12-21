import Std

namespace NodalSections

def rows (lo : Nat) : Nat → List (List Nat)
  | 0 => [[]]
  | n + 1 => (List.range 5).flatMap fun j =>
    if lo ≤ j then (rows j n).map (fun xs => j :: xs) else []

def pureRow (xs : List Nat) : Bool :=
  (List.range 6).all fun k =>
    let ys := xs.map fun x => (x + k) % 6
    ys.contains 5 || ys.sum == 12

set_option maxHeartbeats 4000000 in
theorem patterns : (rows 0 6).filter pureRow =
    [[0,0,1,3,4,4], [0,0,2,2,4,4], [0,0,2,3,3,4],
     [0,1,1,2,4,4], [0,1,1,3,3,4], [0,1,2,2,3,4]] := by
  decide +kernel

def fact : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*fact n

def orbitSize (xs : List Nat) : Nat :=
  fact xs.length / ((List.range 5).map fun i => fact (xs.count i)).prod

theorem tally : (((rows 0 6).filter pureRow).map orbitSize).sum = 1170 := by
  rw [patterns]
  decide +kernel

theorem bound (u v w d : Nat) (hu : 1 ≤ u) (hv : u ≤ v)
    (hw : v ≤ w) (hd : 2 * w ≤ d) :
    2 * max d ((d-u)+(d-v)) - ((d-u)+(d-v)+(d-w)) ≤ d + d/2 - 2 := by
  omega

theorem budget : 1 + 360 * 4 + 90 * 5 + 360 * 5 + 360 * 6 = 5851 := by
  decide

end NodalSections

#print axioms NodalSections.tally

#print axioms NodalSections.patterns
#print axioms NodalSections.bound
#print axioms NodalSections.budget
