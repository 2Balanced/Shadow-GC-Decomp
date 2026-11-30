"""Wave 43: fn_804737E4, the loop's set-up (retail: file = 0 copied from the counter's zero, the
path cursor loaded into the register of the globals' base)."""
import os
import itertools

SCORE = ["fn_804737E4"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("Rt2dFont *fn_804737E4(const RwChar *name) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
S = {"i": "        i = 0;\n", "p": "        p = lbl_805E1950.fontPath;\n", "f": "        file = 0;\n"}
BASE = "".join(S[k] for k in "ipf")
assert BASE in FN


def v(*pairs):
    fn = FN
    for old, new in pairs:
        assert old in fn, old
        fn = fn.replace(old, new, 1)
    return [(FN, fn)]


REPL = {"cur": []}
for o in itertools.permutations("ipf"):
    o = "".join(o)
    REPL["o_" + o] = v((BASE, "".join(S[k] for k in o)))
REPL["chain"] = v((BASE, "        file = 0;\n        i = 0;\n        p = lbl_805E1950.fontPath;\n".replace("        file = 0;\n        i = 0;\n", "        file = (void *)(i = 0);\n")))
REPL["fi"] = v((BASE, "        i = 0;\n        p = lbl_805E1950.fontPath;\n        file = (void *)i;\n"))
REPL["null"] = v((BASE, "        i = 0;\n        p = lbl_805E1950.fontPath;\n        file = NULL;\n"))
REPL["decl"] = v((BASE, "        i = 0;\n        p = lbl_805E1950.fontPath;\n"), ("    void *file;\n", "    void *file = 0;\n"))
