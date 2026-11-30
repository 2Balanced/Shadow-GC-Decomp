"""Wave 44 (g1), second table: fn_800201D4 after the stack and float fixes of the first table
(_W44.py) were kept.  What is left is the saved-register order (retail: shape r31, triangle r30,
intersection r29).  GC/2.7's simplifygraph, replayed on its own interference graph, shows
`intersection` one neighbour over the limit (29 registers: 12 physical + 15 coalesced copies +
triangle + shape) in the pass that pushes `triangle` and `shape`, so it is pushed a pass later and
coloured first.  The coalesced copies are the call-result temporaries (MR vT, r3; MR var, vT) and
the address of the up vector."""
import os
SCORE = ["fn_800201D4", "fn_8001EE0C"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "UnkCollisionQuery_80020D40.cpp"), encoding="utf-8").read()
_i = _src.index('extern "C" void fn_800201D4(CollisionQuery *query, RpIntersection *intersection, RpWorldSector *sector,\n                            RpCollisionTriangle *triangle, float distance) {')
_j = _src.index("/* The triangle pool's destructor. */", _i)
FN = _src[_i:_j]
REPL = {"base": []}
def add(name, pairs, pre="", whole=()):
    """pairs: replacements inside the function; whole: replacements in the rest of the file."""
    b = FN
    for o, n in pairs:
        if o not in b:
            return
        b = b.replace(o, n)
    for o, n in whole:
        if o not in _src:
            return
    REPL[name] = list(whole) + [(FN, pre + b)]

# CollisionResult::operator new out of line (not an inline wrapper round fn_80026518): the
# wrapper's return value is one more coalesced copy per new expression.  KEPT (fn_800201D4 = 0
# rows); "wrap" puts the inline wrapper back for comparison.
_NWDECL = "using SonicteamUSA::System::Collision::CollisionResultList;\n"
REPL["wrap"] = [(_NWDECL, _NWDECL + 'extern "C" void *fn_80026518(u32 size);\ninline void *CollisionResult::operator new(size_t size) {\n    return fn_80026518(size);\n}\n')]
