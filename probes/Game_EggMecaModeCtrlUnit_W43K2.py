"""Wave 43 (k2): the HeavyDog0510ModeCtrlUnit lever here. With the mode units' Tick and destructor
(and the helpers their Ticks call) inline, every mode vtable is a weak one; GC/2.7 writes weak
vtables in the reverse order of their first use (the constructors behind CreateMode, DEATH's
first) with their inline virtuals, so the bombs' control block, first used by its constructor
behind ATK_BOMB's, falls between ATK_MOVE's and ATK_BOMB's as in retail, and stays the primary
template (its get_deleter and typeid(D) are instantiated last). Compared by section order (each
object's symbols read back, weak copies that fold elsewhere left out), the winner by a flip.

  inl          every function order and .sdata in place; .data differs only by base lists the
               link drops; WAIT's Tick calls shared_ptr<CharInfo>'s operator bool out of line
               (3 rows, plus a weak copy no unit has: .text 0x20 long in the relink)
  inl_keep     + DestroyBombCount kept: the block destructor follows it (26 functions out of place)
  inl_nohelp   helpers not inline: they stay at their definitions (34 out of place)
  inl_opb_end, inl_opb_top   + an unused function testing a shared_ptr<CharInfo>: 0 rows
  inl_cls      WAIT's Tick defined in the class instead: 0 rows, and the relink is byte-identical
               (kept; built only while the source still has the out-of-class Tick)"""
MODES = ["WAIT", "EDIT", "GET_COMBO", "GET_ATK", "MOVE", "DASH", "ATK_HAMMER", "ATK_SHOOT",
         "ATK_MOVE", "ATK_BOMB", "ATK_LASER", "ATK_JUMP", "START", "BELOW_HALF", "DEATH"]
HELPERS = ["\nint EggMecaModeCtrlUnit_WAIT::Tick310() {", "\nbool EggMecaModeCtrlUnit_WAIT::IsFacing2() {",
           "\nbool EggMecaModeCtrlUnit_WAIT::IsFacing() {", "\nbool EggMecaModeCtrlUnit_WAIT::CanShoot() {",
           "\nint EggMecaModeCtrlUnit_WAIT::Tick511() {", "\nvoid EggMecaModeCtrlUnit_DASH::Check() {",
           "\nvoid EggMecaModeCtrlUnit_MOVE::Check() {", "\nbool EggMecaModeCtrlUnit_ATK_JUMP::CalcJump("]
STANDIN = """/* Not called anywhere: the linker strips it. Retail emits the bombs' control block destructor
 * here, between ATK_MOVE's destructor and ATK_BOMB's Tick, and calling it from an out-of-line
 * function at this point of the file makes GC/2.7 emit it in the same place (name inferred). */
void DestroyBombCount(BombCount *count) {
    count->~BombCount();
}
"""


def inl(dt=True, tick=True, helpers=True):
    out = []
    for m in MODES:
        c = "EggMecaModeCtrlUnit_" + m
        if dt:
            out.append(("\n%s::~%s()" % (c, c), "\ninline %s::~%s()" % (c, c)))
        if tick:
            out.append(("\nint %s::Tick(float dt) {" % c, "\ninline int %s::Tick(float dt) {" % c))
    if helpers:
        out += [(h, h.replace("\n", "\ninline ", 1)) for h in HELPERS]
    return out


REPL = {
    "base": [],
    "inl": inl() + [(STANDIN, "")],
    "inl_keep": inl(),
    "inl_nohelp": inl(helpers=False) + [(STANDIN, "")],
}

# Round 2: under "inl" WAIT's Tick calls shared_ptr<CharInfo>'s operator bool out of line (3 rows,
# and a weak copy no other unit has: .text grows by 0x20). A class template member that only an
# inline function's body references has no body yet when that function is generated.
UNUSED_BOOL = """
/* (Not original; never called.) */
bool UnusedCharaTest(const boost::shared_ptr<CharInfo> &chara) {
    return chara;
}
"""
LAST = "int EggMecaModeCtrlUnit::Tick(float dt) {\n    return BossModeCtrlUnit::Tick(dt);\n}\n"
FIRSTDEF = "SIZE_ASSERT(EggMecaModeCtrlUnit_DEATH, 0x28);\n"
# inl_cls moves WAIT's Tick into its class; it is built from the source as it stood before the
# variant was kept (the kept source already has it, and then the round-1 anchors are gone too).
_src = open("src/Game/EggMecaModeCtrlUnit.cpp", encoding="utf-8").read()
_hdr = "int EggMecaModeCtrlUnit_WAIT::Tick(float dt) {\n"
if _hdr in _src:
    _a = _src.index(_hdr)
    _b = _src.index("BossCtrlUnit *EggMecaModeCtrlUnit::CreateMode(int mode) {")
    _tick = _src[_a:_b]
    _body = _tick[len(_hdr):].rstrip()
    _incls = ("    virtual int Tick(float dt) {\n" + "\n".join(("    " + l) if l else l for l in _body.split("\n"))
              + "\n")
else:
    _tick = _incls = None
REPL["inl_opb_end"] = REPL["inl"] + [(LAST, LAST + UNUSED_BOOL)]
REPL["inl_opb_top"] = [(FIRSTDEF, FIRSTDEF + UNUSED_BOOL)] + REPL["inl"]
if _tick is not None:
    REPL["inl_cls"] = [(_tick, ""), ("    virtual ~EggMecaModeCtrlUnit_WAIT();\n    virtual int Tick(float dt);\n    int Tick310();",
                                    "    virtual ~EggMecaModeCtrlUnit_WAIT();\n" + _incls + "    int Tick310();")] + \
        [p for p in REPL["inl"] if "WAIT::Tick(float" not in p[0]]
