"""Wave 43 (k2): the mode units' Tick and destructor inline (weak vtables). Compared by section order
(each variant's object read back, weak copies that fold elsewhere left out), the winner by a flip.

  base       strong mode vtables: the base's weak vtable ahead of them; thunks out of order
  inl_all    every .text, .data and .sdata object in retail's place; the relink is byte-identical
             (kept: the anchors below are the source as it stood before)
  inl_dt     destructors only: Tick stays the key function, strong vtables, 22 functions out of place
  inl_tick   Ticks only: the destructor is the key function, 49 functions out of place"""
MODES = ["WAIT", "EDIT", "CHASE", "ESCAPE", "GET_ATK", "START", "BELOW_HALF", "DESTROY",
         "ATK_ROCKET", "ATK_BARRIER", "ATK_MINE", "MOVETEST"]
def inl(kinds, modes=MODES):
    out = []
    for m in modes:
        c = "HeavyDog0510ModeCtrlUnit_" + m
        if "dt" in kinds:
            out.append(("\n%s::~%s() {" % (c, c), "\ninline %s::~%s() {" % (c, c)))
        if "tick" in kinds:
            out.append(("\nint %s::Tick(float dt) {" % c, "\ninline int %s::Tick(float dt) {" % c))
    return out
REPL = {
    "base": [],
    "inl_all": inl(["dt", "tick"]),
    "inl_dt": inl(["dt"]),
    "inl_tick": inl(["tick"]),
}
