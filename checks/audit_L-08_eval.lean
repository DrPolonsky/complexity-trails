import ComplexityTrails
open ComplexityTrails.CFI.Hypercube

/-! Audit of L-08: evaluate the Lean definition `inputGraph t` for n = 2 (all 16 charges) and
n = 3 (all 256 charges). For every ordered pair of vertices (atoms and gadget vertices, both
kinds, all pairs) the adjacency is decided with the library's instance and each adjacent pair
is printed. Encoding (as in `checks/A-04_hypercube_dp.py`): a vertex `v` is the integer with bit
`k` equal to `v k`; an atom is `A b j c` (edge with low end `b`, direction `j`, label `c`); a
gadget vertex is `G v X` with bit `j` of `X` equal to `g j`. Run from `lean/`. -/

def decV (n m : ℕ) : Vertex n := fun k => (((m >>> k.val) % 2 : ℕ) : ZMod 2)
def encV {n : ℕ} (v : Vertex n) : ℕ := ∑ k : Fin n, (v k).val * 2 ^ k.val
def chg (n m : ℕ) : Charge n := fun v => (((m >>> encV v) % 2 : ℕ) : ZMod 2)

def atomsL (n : ℕ) : List (Atom n) :=
  (List.range (2 ^ n)).flatMap fun b => (List.finRange n).flatMap fun j =>
    if h : decV n b j = 0 then
      [((⟨(j, decV n b), h⟩ : Edge n), (0 : ZMod 2)), ((⟨(j, decV n b), h⟩ : Edge n), (1 : ZMod 2))]
    else []

def gadL (n : ℕ) (t : Charge n) : List (GadgetVertex t) :=
  (List.range (2 ^ n)).flatMap fun v => (List.range (2 ^ n)).flatMap fun X =>
    if h : ∑ j, decV n X j = t (decV n v) then [⟨(decV n v, decV n X), h⟩] else []

def encU {n : ℕ} {t : Charge n} : Atom n ⊕ GadgetVertex t → String
  | .inl a => s!"A {encV a.1.low} {a.1.dir.val} {a.2.val}"
  | .inr x => s!"G {encV x.1.1} {encV x.1.2}"

def report (n m : ℕ) : String :=
  let t := chg n m
  let vs : List (Atom n ⊕ GadgetVertex t) := (atomsL n).map Sum.inl ++ (gadL n t).map Sum.inr
  let es := vs.flatMap fun u => vs.filterMap fun w =>
    if decide ((inputGraph t).Adj u w) then some s!"{encU u}|{encU w}" else none
  s!"n={n} m={m} vertices={vs.length} atoms={(atomsL n).length} gadgets={(gadL n t).length} " ++
    s!"card_type={Fintype.card (Atom n ⊕ GadgetVertex t)} adjacent_ordered_pairs={es.length} :: " ++
    String.intercalate ";" es

#eval IO.println (String.intercalate "\n" ((List.range 16).map fun m => report 2 m))
#eval IO.println (String.intercalate "\n" ((List.range 256).map fun m => report 3 m))
