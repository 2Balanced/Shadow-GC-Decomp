"""Wave 43: fn_80471300 (the wide map): the fill loop bounded by the count (retail tests num, r31),
and declaration orders (retail: num r31, lowest r30, font r29, the globals r28, range r27)."""
import os
import itertools

SCORE = ["fn_80471300"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("Rt2dFont *fn_80471300(Rt2dFont *font) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
F0 = "        for (i = 0; i < range + 1; i++) {\n"
assert F0 in FN
L = {"l": "    s32 lowest;\n", "n": "    s32 num;\n", "g": "    Rt2dGlobals *globals;\n", "h": "    s32 highest;\n",
     "f": "    s32 found;\n", "r": "    s32 range;\n", "t": "    s16 *table;\n", "c": "    s32 *codes;\n", "i": "    s32 i;\n"}
DECL = "".join(L[k] for k in "lnghfrtci")
assert DECL in FN


def v(o, bound=True):
    fn = FN.replace(DECL, "".join(L[k] for k in o), 1)
    if bound:
        fn = fn.replace(F0, "        for (i = 0; i < num; i++) {\n", 1)
    return [(FN, fn)]


REPL = {"cur": [], "bound": v("lnghfrtci")}
for o in ["nlghfrtci", "nlhgfrtci", "nlfghrtci", "nlhfgrtci", "nlgrhftci", "nlhfrgtci", "nlghfrtic", "nhlgfrtci",
          "nlhgrftci"]:
    REPL["o_" + o] = v(o)

# round 2: no count variable (range + 1 everywhere, one common subexpression)
N0 = "        num = range + 1;\n        table = (s16 *)RwMalloc(num * 2, 0x30190);\n"
W0 = "        font->wideCount = num;\n"
assert N0 in FN and W0 in FN


def nonum(o):
    fn = FN.replace(DECL, "".join(L[k] for k in o), 1)
    fn = fn.replace(N0, "        table = (s16 *)RwMalloc((range + 1) * 2, 0x30190);\n", 1)
    fn = fn.replace(W0, "        font->wideCount = range + 1;\n", 1)
    return [(FN, fn)]


REPL2 = {"nonum": nonum("lghfrtci")}
for o in ["lghfrtci", "glhfrtci", "lhgfrtci", "lgfhrtci", "rlghftci", "lghfrtic"]:
    REPL2["nn_" + o] = nonum(o)
if os.environ.get("ROUND2"):
    REPL = REPL2
