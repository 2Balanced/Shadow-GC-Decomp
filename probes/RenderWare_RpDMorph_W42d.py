"""Wave 42, RenderWare/RpDMorph.c: fn_80443A74, the run loops' starts (retail copies the zeroed run
counter into the point counter in three of the four loops)."""
import os
SCORE = ["fn_80443A74"]
NL = chr(10)
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "RenderWare", "RpDMorph.c"), encoding="utf-8").read()
I = "                    "
OLD = I + "u32 run;" + NL + I + "u32 point = 0;" + NL + I + "u32 k = 0;" + NL + I + "for (run = 0; run < target->m_runsSize; run++) {" + NL
A = I + "u32 run;" + NL + I + "u32 point;" + NL + I + "u32 k = 0;" + NL + I + "for (point = run = 0; run < target->m_runsSize; run++) {" + NL
B = I + "u32 run;" + NL + I + "u32 point;" + NL + I + "u32 k;" + NL + I + "for (point = k = run = 0; run < target->m_runsSize; run++) {" + NL
C = I + "u32 run;" + NL + I + "u32 point;" + NL + I + "u32 k = 0;" + NL + I + "point = run = 0;" + NL + I + "for (; run < target->m_runsSize; run++) {" + NL
D = I + "u32 run;" + NL + I + "u32 point;" + NL + I + "u32 k;" + NL + I + "run = point = k = 0;" + NL + I + "for (; run < target->m_runsSize; run++) {" + NL
def nth_replace(text, old, new, which):
    out = []
    idx = 0
    n = 0
    while True:
        j = text.find(old, idx)
        if j < 0:
            out.append(text[idx:]); break
        out.append(text[idx:j])
        out.append(new if n in which else old)
        idx = j + len(old); n += 1
    return "".join(out)
REPL = {"base": []}
for name, new in (("A", A), ("B", B), ("C", C), ("D", D)):
    for which, wn in (((1, 2, 3), "123"), ((0, 1, 2, 3), "all")):
        REPL[name + wn] = [(src, nth_replace(src, OLD, new, which))]
