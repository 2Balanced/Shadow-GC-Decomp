import re
src = open('src/CRI/mpv_vlctbl.c', newline='').read().replace('\r\n', '\n')
a = src.index("void fn_803DD014(void) {")
b = src.index("\n}\n", a) + 3
F = src[a:b]
G1 = ["10", "7", "4"]
G2 = ["2", "1", "0"]
def chain(F, starts):
    for s in starts:
        F = F.replace("    for (i = %s; i > " % s, "    for (; i > ", 1)
    return F
FN = "void fn_803DD014(void) {"
END = "\nvoid fn_803DD3F0(void) {"
LT = [(FN, "#pragma opt_lifetimes off\n" + FN), (END, "\n#pragma opt_lifetimes reset\n" + END)]
REPL = {
  "c1": [(F, chain(F, G1))],
  "c2": [(F, chain(F, G2))],
  "c12": [(F, chain(F, G1 + G2))],
  "c12a": [(F, chain(F, G1 + G2 + ["3"]))],
}
for k in list(REPL):
    REPL[k + "L"] = REPL[k] + LT
SCORE = ["fn_803DD014"]
