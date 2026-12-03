"""Wave 51 (M1): fn_804175C8 with n/idx (own counter and index of the last root loop: -2 @-numbers)
and exactly two StackTop() expansions (+2), so the unit's @N constants keep retail's numbers."""
import itertools
CUR = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
s = CUR.index('extern "C" void fn_804175C8(MotionPlayWork *work) {'); e = CUR.index(chr(10) + "}" + chr(10), s) + 3
F = CUR[s:e]
plain = F.replace("StackTop()", "fn_80411700(lbl_805F13A8)")
S = "fn_80411700(lbl_805F13A8)"
n = plain.count(S)
def pick(ws):
    out, pos, k = [], 0, 0
    while True:
        i = plain.find(S, pos)
        if i < 0: break
        out.append(plain[pos:i]); out.append("StackTop()" if k in ws else S); pos = i + len(S); k += 1
    out.append(plain[pos:]); return "".join(out)
REPL = {}
for c in itertools.combinations(range(n), 2):
    REPL["p%d%d" % c] = [(F, pick(set(c)))]
for c in range(n):
    REPL["p%d" % c] = [(F, pick({c}))]
REPL["p_none"] = [(F, plain)]
SCORE = ["fn_804175C8"]
