"""Wave 51 (M1): fn_804175C8 (n, idx kept): the do-while's second loop with its own counter (m)
and/or index (ix), and the last loop's layer (cur), in every declaration slot."""
import re
SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
s = SRC.index('extern "C" void fn_804175C8(MotionPlayWork *work) {')
e = SRC.index(chr(10) + "}" + chr(10), s) + 3
FN = SRC[s:e]
FOR = "for (i = 0; i < work->m_layerCount; i++) {"
starts = [m.start() for m in re.finditer(re.escape(FOR), FN)]
L3s = starts[2]; L3e = FN.index("        } while (again);", L3s)
def ren(text, pairs):
    for a, b in pairs:
        text = re.sub(r"\b%s\b" % a, b, text)
    return text
BLOCK_START = FN.index("{\n") + 2
BLOCK_END = FN.index("    Vec3f baseRoot;\n")
decls = FN[BLOCK_START:BLOCK_END].splitlines(True)
L4s2 = FN.index("for (n = 0; n < work->m_layerCount; n++) {")
L4e2 = FN.index("        fn_8040C244(lbl_805F13A8);\n    }\n    fn_8040C244", L4s2)
REPL = {}
def mk(pairs, decl, slot, region):
    a, b = region
    f = FN[:a] + ren(FN[a:b], pairs) + FN[b:]
    d = list(decls); d.insert(slot, decl)
    bs = f.index("{\n") + 2; be = f.index("    Vec3f baseRoot;\n")
    return f[:bs] + "".join(d) + f[be:]
for slot in range(len(decls) + 1):
    REPL["m%02d" % slot] = [(FN, mk([("i", "m")], "    int m;\n", slot, (L3s, L3e)))]
    REPL["ix%02d" % slot] = [(FN, mk([("index", "ix")], "    int ix;\n", slot, (L3s, L3e)))]
    REPL["cur%02d" % slot] = [(FN, mk([("layer", "cur")], "    MotionLayer *cur;\n", slot, (L4s2, L4e2)))]
SCORE = ["fn_804175C8"]
