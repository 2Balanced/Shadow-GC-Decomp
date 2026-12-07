SCORE = ["fn_803F42F4"]
L0 = """    q = si.c1.data;
    for (i = 0; i < ((skip < 3) ? skip : 3); i++, q++) {
        if (*(s8 *)SfdMpvAt(&si, i, q) != 0) {
"""
V = {
 "x1": """    for (i = 0; i < ((skip < 3) ? skip : 3); i++) {
        if (*(s8 *)SfdMpvAt(&si, i, si.c1.data + i) != 0) {
""",
 "x2": """    for (i = 0; i < ((skip < 3) ? skip : 3); i++) {
        if (*(s8 *)SfdMpvAt(&si, i, &si.c1.data[i]) != 0) {
""",
 "x3": """    q = si.c1.data;
    for (i = 0; i < ((skip < 3) ? skip : 3); i++) {
        if (*(s8 *)SfdMpvAt(&si, i, q + i) != 0) {
""",
 "x4": """    q = si.c1.data;
    for (i = 0; i < ((skip < 3) ? skip : 3); i++) {
        if (*(s8 *)SfdMpvAt(&si, i, &q[i]) != 0) {
""",
}
REPL = {k: [(L0, v)] for k, v in V.items()}
X1 = V["x1"]
N0 = "    fn_803EF558(hn, hn->x1FC8, skip);\n    nz = 0;\n" + L0
REPL = {
 "y1": [(N0, "    nz = 0;\n    fn_803EF558(hn, hn->x1FC8, skip);\n" + X1)],
 "y2": [(N0, "    fn_803EF558(hn, hn->x1FC8, skip);\n" + X1.replace("for (i = 0;", "for (nz = 0, i = 0;"))],
 "y3": [(N0, "    fn_803EF558(hn, hn->x1FC8, skip);\n" + X1.replace("for (i = 0;", "for (i = 0, nz = 0;"))],
 "y4": [(N0, "    fn_803EF558(hn, hn->x1FC8, skip);\n" + "    i = 0;\n    nz = 0;\n" + X1.replace("for (i = 0;", "for (;"))],
 "y5": [(N0, "    fn_803EF558(hn, hn->x1FC8, skip);\n    nz = 0;\n" + X1)],
}
Y3 = REPL["y3"]
DO = """    s32 nz;
    u8 *q;
    s32 skip;
    s32 i;
"""
REPL = {
 "z1": Y3 + [(DO, "    u8 *q;\n    s32 skip;\n    s32 i;\n    s32 nz;\n")],
 "z2": Y3 + [(DO, "    s32 i;\n    s32 nz;\n    u8 *q;\n    s32 skip;\n")],
 "z3": Y3 + [(DO, "    s32 nz;\n    s32 skip;\n    s32 i;\n")],
 "z4": Y3 + [(DO, "    s32 skip;\n    s32 i;\n    s32 nz;\n")],
}
LOOP = Y3[0][1]
def kloop(var):
    return LOOP.replace("for (i = 0, nz = 0; i < ((skip < 3) ? skip : 3); i++)", "for (%s = 0, nz = 0; %s < ((skip < 3) ? skip : 3); %s++)" % (var, var, var)).replace("SfdMpvAt(&si, i, si.c1.data + i)", "SfdMpvAt(&si, %s, si.c1.data + %s)" % (var, var))
REPL = {
 "k1": [(Y3[0][0], kloop("k")), (DO, DO + "    s32 k;\n")],
 "k2": [(Y3[0][0], kloop("k")), (DO, "    s32 k;\n" + DO)],
 "k3": [(Y3[0][0], kloop("lim"))],
 "k4": [(Y3[0][0], kloop("n1"))],
 "k5": [(Y3[0][0], kloop("n2"))],
}
K1 = REPL["k1"]
KL = K1[0][1]
def kv(new_head):
    return [(K1[0][0], KL.replace("    fn_803EF558(hn, hn->x1FC8, skip);\n    for (k = 0, nz = 0;", new_head)), K1[1]]
REPL = {
 "m1": kv("    fn_803EF558(hn, hn->x1FC8, skip);\n    nz = 0;\n    for (k = 0;"),
 "m2": kv("    fn_803EF558(hn, hn->x1FC8, skip);\n    for (nz = 0, k = 0;"),
 "m3": kv("    fn_803EF558(hn, hn->x1FC8, skip);\n    k = 0;\n    nz = 0;\n    for (;"),
 "m4": kv("    fn_803EF558(hn, hn->x1FC8, skip);\n    nz = 0;\n    k = 0;\n    for (;"),
 "m5": kv("    nz = 0;\n    fn_803EF558(hn, hn->x1FC8, skip);\n    for (k = 0;"),
 "m6": kv("    fn_803EF558(hn, hn->x1FC8, skip);\n    for (k = 0, nz = 0;"),
}
