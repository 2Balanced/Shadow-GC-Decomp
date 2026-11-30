"""Wave 44, RenderWare/RpUVAnim: fn_80454294 (stream size) and fn_80453E24 (stream write) at
optimization level 1, which keeps the pointer steps of the hand-unrolled interpolator loop."""
import os
SCORE = ["fn_80454294", "fn_80453E24"]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "RenderWare", "RpUVAnim.c"), encoding="utf-8").read()
def fn(sig):
    a = _src.index(sig); e = _src.index("\n}\n", a) + 3
    return _src[a:e]
def lvl(f, n):
    return "#pragma push\n#pragma optimization_level %d\n" % n + f + "#pragma pop\n"
F1 = fn("u32 fn_80454294(u32 *object) {")
REPL = {"cur": []}
for n in (1, 2):
    REPL["size_O%d" % n] = [(F1, lvl(F1, n))]
    REPL["size_O%d_step" % n] = [(F1, lvl(F1.replace("        size += 32;\n    }\n    goto success;", "        size += 32;\n    }\n    entry++;\n    goto success;"), n))]
# the draft had nine tests; retail has eight
ONE = "    entry++;\n    if (entry[2] != 0) {\n        size += 32;\n    }\n"
assert F1.count(ONE) == 8
F8 = F1.replace(ONE, "", 1)
REPL["size8"] = [(F1, F8)]
for n in (1,):
    REPL["size8_O%d" % n] = [(F1, lvl(F8, n))]
    REPL["size8_O%d_step" % n] = [(F1, lvl(F8.replace("        size += 32;\n    }\n    goto success;", "        size += 32;\n    }\n    entry++;\n    goto success;"), n))]
    REPL["size8_O%d_plus" % n] = [(F1, lvl(F8.replace("        size = 48;\n", "        size += 32;\n"), n))]
