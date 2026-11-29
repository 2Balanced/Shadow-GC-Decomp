"""Wave 42, RenderWare/RpDMorph.c: fn_80443A74, in-place run loops with the point counter started
from the run counter."""
import os
SCORE = ["fn_80443A74"]
NL = chr(10)
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "RenderWare", "RpDMorph.c"), encoding="utf-8").read()
I = "                    "
OLD = I + "u32 run;" + NL + I + "u32 point = 0;" + NL + I + "u32 k = 0;" + NL + I + "for (run = 0; run < target->m_runsSize; run++) {" + NL
V = {
 "a": I + "u32 run;" + NL + I + "u32 point;" + NL + I + "u32 k = 0;" + NL + I + "for (run = 0, point = run; run < target->m_runsSize; run++) {" + NL,
 "b": I + "u32 run;" + NL + I + "u32 point;" + NL + I + "u32 k = 0;" + NL + I + "run = 0;" + NL + I + "point = run;" + NL + I + "for (; run < target->m_runsSize; run++) {" + NL,
 "c": I + "u32 run = 0;" + NL + I + "u32 point = run;" + NL + I + "u32 k = 0;" + NL + I + "for (; run < target->m_runsSize; run++) {" + NL,
 "d": I + "u32 run;" + NL + I + "u32 point;" + NL + I + "u32 k;" + NL + I + "for (run = 0, point = run, k = run; run < target->m_runsSize; run++) {" + NL,
 "e": I + "u32 k = 0;" + NL + I + "u32 run = 0;" + NL + I + "u32 point = run;" + NL + I + "for (; run < target->m_runsSize; run++) {" + NL,
}
def nth_replace(text, old, new, which):
    out = []; idx = 0; n = 0
    while True:
        j = text.find(old, idx)
        if j < 0:
            out.append(text[idx:]); break
        out.append(text[idx:j]); out.append(new if n in which else old)
        idx = j + len(old); n += 1
    return "".join(out)
REPL = {"base": []}
for name, new in V.items():
    REPL[name + "123"] = [(src, nth_replace(src, OLD, new, (1, 2, 3)))]
    REPL[name + "all"] = [(src, nth_replace(src, OLD, new, (0, 1, 2, 3)))]
