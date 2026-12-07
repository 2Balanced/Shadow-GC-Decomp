SCORE = ["fn_803F42F4"]
N1 = "        n1 = (si.c1.len < 3) ? si.c1.len : 3;\n"
N2 = "        n2 = SfdMpvMin3(si.c2.len);\n"
N2T = "        n2 = (si.c2.len < 3) ? si.c2.len : 3;\n"
N1IF = "        if (si.c1.len < 3) {\n            n1 = si.c1.len;\n        } else {\n            n1 = 3;\n        }\n"
CHK = "    if (si.c1.len == 0) {\n        return 0;\n    }\n    pos = fn_803D7038(si.c1.data, si.c1.len, mask);\n"
def chk(v):
    return "    %s = si.c1.len;\n    if (%s == 0) {\n        return 0;\n    }\n    pos = fn_803D7038(si.c1.data, %s, mask);\n" % (v, v, v)
def chk2(v):
    return "    if ((%s = si.c1.len) == 0) {\n        return 0;\n    }\n    pos = fn_803D7038(si.c1.data, si.c1.len, mask);\n" % (v,)
REPL = {}
for v in ("n1", "i", "n2", "lim", "k"):
    REPL["s1" + v] = [(N2, N2T), (N1, N1IF), (CHK, chk(v))]
    REPL["s2" + v] = [(N2, N2T), (CHK, chk(v))]
    REPL["s3" + v] = [(N2, N2T), (N1, N1IF), (CHK, chk2(v))]
    REPL["s4" + v] = [(N2, N2T), (CHK, chk2(v))]
