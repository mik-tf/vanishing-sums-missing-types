import VanishingSums.Data
/-!
The Galois / rotation obstruction of Lemma 5 and Theorem 6, as exact computation.

Terms are exponents k mod 210 of epsilon = nu_210.  By CRT, k <-> (a, b) with
epsilon^k = nu_7^a * nu_30^b, a = 4k mod 7, b = 13k mod 30.  The seven groups
G_a = {b : a(k) = a} are the subsidiary sums f_a of Lemma 2 (up to a rotation).
-/
namespace VanishingSums

def rot (r : Nat) (ks : List Nat) : List Nat := ks.map (fun k => (k + r) % 210)
def sig (a : Nat) (ks : List Nat) : List Nat := ks.map (fun k => (a * k) % 210)

def insertSorted (x : Nat) : List Nat → List Nat
  | [] => [x]
  | y :: ys => if x ≤ y then x :: y :: ys else y :: insertSorted x ys

def isort : List Nat → List Nat
  | [] => []
  | x :: xs => insertSorted x (isort xs)

/-- Equality up to rotation by a 210-th root of unity. -/
def RotEquiv (S T : List Nat) : Bool :=
  (List.range 210).any fun r => isort (rot r S) == isort T

def ca (k : Nat) : Nat := (4 * k) % 7
def cb (k : Nat) : Nat := (13 * k) % 30

/-- CRT sanity: (a, b) determines k, i.e. k = 30 a + 7 b mod 210. -/
theorem crt_ok : ∀ k : Fin 210, (30 * ca k + 7 * cb k) % 210 = k := by decide +kernel

def group (S : List Nat) (a : Nat) : List Nat := isort ((S.filter (fun k => ca k == a)).map cb)

def sizes (S : List Nat) : List Nat := isort ((List.range 7).map fun a => (group S a).length)

/-- Label of a pair {b1, b2} in Z/30 modulo +-1. -/
def nrm (d : Nat) : Nat := min (d % 30) (30 - d % 30)

def deltas (S : List Nat) : List Nat :=
  isort <| (List.range 7).filterMap fun a =>
    match group S a with
    | [b1, b2] => some (nrm (b2 - b1))
    | _ => none

/-- Weight partition (2^6, 5) over the seven nu_7-classes, and all six pairs carry the label k. -/
def HasType (S : List Nat) (k : Nat) : Bool :=
  sizes S == [2, 2, 2, 2, 2, 2, 5] && deltas S == List.replicate 6 (nrm k)

/-- The nine types T_k of the [CDK] weight 17 table of shape (R_7 : 1 + nu_30^k : (R_5 : 2 R_3)). -/
def cdkListed : List Nat := [1, 4, 6, 7, 10, 11, 12, 13, 14]

def units30 : List Nat := (List.range 30).filter fun a => Nat.gcd a 30 == 1
def units210 : List Nat := (List.range 210).filter fun a => Nat.gcd a 210 == 1

def orbit (k : Nat) : List Nat := isort ((units30.map fun a => nrm (a * k)).eraseDups)

end VanishingSums
