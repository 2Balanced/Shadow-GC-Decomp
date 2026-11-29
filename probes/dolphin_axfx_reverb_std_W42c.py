"""Wave 42: ReverbSTDCreate - a no-op cast of the work pointer gives it r31 (as retail); which uses
need it."""
import re
SCORE = ["fn_80387898"]
SRC = open("src/dolphin/axfx/reverb_std.c", encoding="utf-8").read()
s = SRC.index("int ReverbSTDCreate(AXFX_REVSTD_WORK *rv,")
e = SRC.index("static const f32 value0_3")
FN = SRC[s:e]
body_start = FN.index("    memset(rv, 0, sizeof(AXFX_REVSTD_WORK));")
HEAD = FN[:body_start]
BODY = FN[body_start:]
# regions by anchor text
R = {
 "A": ("    memset(rv, 0, sizeof(AXFX_REVSTD_WORK));\n", "    for (i = 0; i < 3; i++) {\n        for (k = 0; k < 2; k++) {\n            if (!DLcreate(&rv->C"),
 "B": ("        for (k = 0; k < 2; k++) {\n            if (!DLcreate(&rv->C", "        for (k = 0; k < 2; k++) {\n            if (!DLcreate(&rv->AP"),
 "C": ("        for (k = 0; k < 2; k++) {\n            if (!DLcreate(&rv->AP", "        rv->lpLastout[i] = 0.0f;\n"),
 "E": ("        rv->lpLastout[i] = 0.0f;\n", "    rv->allPassCoeff = coloration;\n"),
 "F": ("    rv->allPassCoeff = coloration;\n", "    if (preDelay != 0.0f) {\n"),
 "G": ("    if (preDelay != 0.0f) {\n", "    return TRUE;\n}\n"),
}
def cast_regions(regs):
    text = BODY
    order = ['A', 'B', 'C', 'E', 'F', 'G']
    starts = []
    pos = 0
    for k in order:
        i = text.index(R[k][0], pos)
        starts.append(i)
        pos = i + 1
    end = text.index('    return TRUE;' + chr(10) + '}' + chr(10), starts[-1])
    starts.append(end)
    res = text[:starts[0]]
    for n, k in enumerate(order):
        seg = text[starts[n]:starts[n + 1]]
        if k in regs:
            seg = re.sub(r'\brv\b', 'RV_', seg)
        res += seg
    return res + text[end:]
SIG = "int ReverbSTDCreate(AXFX_REVSTD_WORK *rv,"
REPL = {}
DEF = "#define RV_ ((AXFX_REVSTD_WORK *)rv)\n"
for k in ["A", "B", "C", "E", "F", "G"]:
    REPL["only_" + k] = [(FN, DEF + HEAD + cast_regions([k]) + "#undef RV_\n")]
    REPL["all_but_" + k] = [(FN, DEF + HEAD + cast_regions([x for x in "ABCEFG" if x != k]) + "#undef RV_\n")]
REPL["all"] = [(FN, DEF + HEAD + cast_regions(list("ABCEFG")) + "#undef RV_\n")]
import itertools
REPL2 = {}
for n in range(0, 5):
    for combo in itertools.combinations("ABCF", n):
        regs = list(combo) + ["E", "G"]
        REPL2["eg_" + "".join(combo)] = [(FN, DEF + HEAD + cast_regions(regs) + "#undef RV_\n")]
REPL = REPL2
