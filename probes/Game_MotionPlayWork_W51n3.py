"""Wave 51 (M1): fn_804175C8 (StackTop() everywhere): own variables for the last root loop
(counter, index, layer) and the do-while's second loop, declared in a few places."""
import re, itertools
SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
s = SRC.index('extern "C" void fn_804175C8(MotionPlayWork *work) {')
e = SRC.index("\n}\n", s) + 3
FN = SRC[s:e]
FOR = "for (i = 0; i < work->m_layerCount; i++) {"
starts = [m.start() for m in re.finditer(re.escape(FOR), FN)]
L4s = starts[3]; L4e = FN.index("        fn_8040C244(lbl_805F13A8);\n    }\n    fn_8040C244", L4s)
L3s = starts[2]; L3e = FN.index("        } while (again);", L3s)
def ren(text, pairs):
    for a, b in pairs:
        text = re.sub(r"\b%s\b" % a, b, text)
    return text
DECL_END = "    Mtx34f *top;\n"
DECL_TOP = "extern \"C\" void fn_804175C8(MotionPlayWork *work) {\n"
VARS = {"n": ("i", "n", "int"), "idx": ("index", "idx", "int"), "cur": ("layer", "cur", "MotionLayer *")}
REPL = {}
for combo in itertools.product([None, "top", "end"], repeat=3):
    if not any(combo): continue
    pairs, decls = [], {"top": "", "end": ""}
    for (k, (old, new, t)), pos in zip(VARS.items(), combo):
        if pos:
            pairs.append((old, new)); decls[pos] += "    %s%s%s;\n" % (t, "" if t.endswith("*") else " ", new)
    f = FN[:L4s] + ren(FN[L4s:L4e], pairs) + FN[L4e:]
    f = f.replace(DECL_TOP, DECL_TOP + decls["top"], 1).replace(DECL_END, DECL_END + decls["end"], 1)
    REPL["L4_" + "_".join(str(c) for c in combo)] = [(FN, f)]
for pos in ("top", "end"):
    f = FN[:L3s] + ren(FN[L3s:L3e], [("i", "m")]) + FN[L3e:]
    f = f.replace(DECL_TOP if pos == "top" else DECL_END, (DECL_TOP if pos == "top" else DECL_END) + "    int m;\n", 1)
    REPL["L3m_" + pos] = [(FN, f)]
SCORE = ["fn_804175C8"]
