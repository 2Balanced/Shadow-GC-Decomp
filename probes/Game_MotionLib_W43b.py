"""Wave 43: fn_804210E4 with '#pragma opt_pointer_analysis on' around it (alone: 16 rows; it gives
retail's two addic. tests of r1+8 and keeps r1+10 in r6), over the wave 40 shapes of the inlined
swap (probes/Game_MotionLib_R2.py, _R3.py)."""
import os
_d = os.path.dirname(__file__)
NL = chr(10)


def _load(n):
    ns = {"__file__": os.path.join(_d, n)}
    exec(compile(open(os.path.join(_d, n), encoding="utf-8").read(), n, "exec"), ns)
    return ns


SIG = "void fn_804210E4(u16 *dst, const u16 *src, int count) {" + NL
NXT = NL + "UnkMotionNameList_80420C74 *fn_804210AC(void) {"
PRAG = [(SIG, "#pragma opt_pointer_analysis on" + NL + SIG),
        (NXT, NL + "#pragma opt_pointer_analysis reset" + NXT)]
REPL = {"pa": PRAG}
for tn in ("Game_MotionLib_R2.py", "Game_MotionLib_R3.py"):
    for k, v in _load(tn)["REPL"].items():
        REPL["pa_" + k] = list(v) + PRAG
SCORE = ["fn_804210E4"]
