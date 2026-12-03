import re
src = open('src/CRI/mpv_vlctbl.c', newline='').read().replace('\r\n', '\n')
a = src.index("void fn_803DD014(void) {")
b = src.index("\n}\n", a) + 3
F = src[a:b]
FN = "void fn_803DD014(void) {"
END = "\nvoid fn_803DD3F0(void) {"
LT = [(FN, "#pragma opt_lifetimes off\n" + FN), (END, "\n#pragma opt_lifetimes reset\n" + END)]
def split_var(F, v, pat):
    n = [0]
    def rep(m):
        n[0] += 1
        return m.group(0).replace(v, "%s%d" % (v, n[0]))
    body = F
    # number each for-loop of variable v
    out = re.sub(pat, rep, body)
    decl = "".join("    s32 %s%d;\n" % (v, k) for k in range(1, n[0] + 1))
    return out.replace("    s32 %s;\n" % v, "    s32 %s;\n" % v + decl), n[0]
Fj, nj = split_var(F, "j", r"for \(j = 0; j < \d+; j\+\+\)")
# replace j uses: loops are "for (jN = 0; jN < n; jN++)"
Fj = re.sub(r"for \(j(\d+) = 0; j < (\d+); j\+\+\)", r"for (j\1 = 0; j\1 < \2; j\1++)", Fj)
def split_i(F):
    parts = F.split("    for (i = ")
    out = parts[0]
    for k, pt in enumerate(parts[1:], 1):
        end = pt.index("\n    }\n")
        seg = pt[:end].replace("i", "i%d" % k) if False else re.sub(r"\bi\b", "i%d" % k, pt[:end])
        out += "    for (i%d = " % k + seg + pt[end:]
    decl = "".join("    s32 i%d;\n" % k for k in range(1, len(parts)))
    return out.replace("    s32 i;\n", "    s32 i;\n" + decl)
Fi = split_i(F)
REPL = {"L": LT, "Lj": [(F, Fj)] + LT, "Li": [(F, Fi)] + LT, "j": [(F, Fj)], "i": [(F, Fi)]}
SCORE = ["fn_803DD014"]
def split_c(F):
    parts = F.split("        c = ")
    out = parts[0]
    for k, pt in enumerate(parts[1:], 1):
        end = pt.index("*p++ = c;")
        out += "        c%d = " % k + pt[:end] + "*p++ = c%d;" % k + pt[end + len("*p++ = c;"):]
    decl = "".join("    s16 c%d;\n" % k for k in range(1, len(parts)))
    return out.replace("    s16 c;\n", "    s16 c;\n" + decl)
Fc = split_c(F)
REPL = {"Lc": [(F, Fc)] + LT, "c": [(F, Fc)], "ic": [(F, split_i(Fc))], "Lic": [(F, split_i(Fc))] + LT}
Fi2 = split_i(F)
REPL = {"i": [(F, Fi2)], "i_c32": [(F, Fi2.replace("    s16 c;\n", "    s32 c;\n"))],
        "i_j": [(F, split_i(Fj))], "i_j_c32": [(F, split_i(Fj).replace("    s16 c;\n", "    s32 c;\n"))]}
