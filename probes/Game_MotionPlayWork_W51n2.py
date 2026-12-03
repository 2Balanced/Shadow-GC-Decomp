"""Wave 51 (M1): fn_804175C8 with UnitM(0) / StackTop() (what moved fn_8041DBD4), in subsets."""
import itertools
SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
s = SRC.index('extern "C" void fn_804175C8(MotionPlayWork *work) {')
e = SRC.index("\n}\n", s) + 3
FN = SRC[s:e]
U = "fn_8040B6F8(TopMatrix());"
UT = "            top = TopMatrix();\n            fn_8040B6F8(top);\n"
S = "fn_80411700(lbl_805F13A8)"
def nth_replace(text, old, new, which):
    out, k, pos = [], 0, 0
    while True:
        i = text.find(old, pos)
        if i < 0: break
        out.append(text[pos:i]); out.append(new if k in which else old); pos = i + len(old); k += 1
    out.append(text[pos:]); return "".join(out)
nu, ns = FN.count(U), FN.count(S)
REPL = {}
def add(name, f):
    if f != FN: REPL[name] = [(FN, f)]
for k in range(nu):
    add("u%d" % k, nth_replace(FN, U, "UnitM(0);", {k}))
add("uall", FN.replace(U, "UnitM(0);"))
add("ut", FN.replace(UT, "            UnitM(0);\n"))
add("uall_ut", FN.replace(U, "UnitM(0);").replace(UT, "            UnitM(0);\n"))
for k in range(ns):
    add("s%d" % k, nth_replace(FN, S, "StackTop()", {k}))
add("sall", FN.replace(S, "StackTop()"))
add("uall_sall", FN.replace(U, "UnitM(0);").replace(S, "StackTop()"))
add("uall_ut_sall", FN.replace(U, "UnitM(0);").replace(UT, "            UnitM(0);\n").replace(S, "StackTop()"))
SCORE = ["fn_804175C8"]
if __import__("os").environ.get("W51SUB"):
    REPL = {}
    for mask in range(1 << ns):
        ws = {k for k in range(ns) if mask >> k & 1}
        add("m%03x" % mask, nth_replace(FN, S, "StackTop()", ws))
