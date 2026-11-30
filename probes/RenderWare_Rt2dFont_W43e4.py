"""Wave 43: fn_804737E4 (the default font reader), declaration orders. Retail: font r31, file r28,
the path cursor r27, the path r26, the name r25, the character and the result r24."""
import os
import itertools
import random

SCORE = ["fn_804737E4"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("Rt2dFont *fn_804737E4(const RwChar *name) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
HEAD = "    Rt2dFont *font = FontCreate();\n    RwChar line[0x100];\n    RwChar buffer[0x80];\n"
L = {"p": "    const RwChar *p;\n", "f": "    void *file;\n", "i": "    s32 i;\n", "c": "    s32 c;\n",
     "r": "    Rt2dFont *result;\n", "P": "    RwChar *path;\n", "l": "    s32 length;\n"}
DECL = HEAD + "".join(L[k] for k in "pficrPl")
assert DECL in FN


def order(o):
    return [(FN, FN.replace(DECL, HEAD + "".join(L[k] for k in o), 1))]


REPL = {"cur": []}
rnd = random.Random(43)
perms = ["".join(x) for x in itertools.permutations("pficrPl")]
pick = [o for o in perms if o.index("f") < o.index("p") < o.index("P")]
rnd.shuffle(pick)
for o in pick[:60]:
    REPL["o_" + o] = order(o)
