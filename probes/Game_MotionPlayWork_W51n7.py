"""Wave 51 (M1): fn_804175C8 (n/idx + two StackTop()): the first layer loop with its own counter
and/or index (one @-number less each), paid back by StackTop() at other sites."""
import re, itertools
CUR = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
s = CUR.index('extern "C" void fn_804175C8(MotionPlayWork *work) {'); e = CUR.index(chr(10) + "}" + chr(10), s) + 3
F = CUR[s:e]
def ren(text, pairs):
    for x, y in pairs:
        text = re.sub(r"\b%s\b" % x, y, text)
    return text
A = F.index("    for (i = 0; i < work->m_layerCount; i++) {"); B = F.index("    if (moved) {", A)
S = "fn_80411700(lbl_805F13A8)"
def addst(f, ws):
    out, pos, k = [], 0, 0
    while True:
        i = f.find(S, pos)
        if i < 0: break
        out.append(f[pos:i]); out.append("StackTop()" if k in ws else S); pos = i + len(S); k += 1
    out.append(f[pos:]); return "".join(out)
REPL = {}
for combo in (("f",), ("fi",), ("f", "fi")):
    pairs = [{"f": ("i", "f"), "fi": ("index", "fi")}[c] for c in combo]
    g = F[:A] + ren(F[A:B], pairs) + F[B:]
    for slot in ("top", "end"):
        d = "".join("    int %s;\n" % c for c in combo)
        if slot == "top":
            h = g.replace("{\n", "{\n" + d, 1)
        else:
            h = g.replace("    Mtx34f *top;\n", "    Mtx34f *top;\n" + d, 1)
        nst = h.count(S)
        for ws in itertools.combinations(range(nst), len(combo)):
            REPL["%s_%s_%s" % ("".join(combo), slot, "".join(map(str, ws)))] = [(F, addst(h, set(ws)))]
SCORE = ["fn_804175C8"]
