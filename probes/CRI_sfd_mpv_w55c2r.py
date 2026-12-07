SCORE = ["fn_803F7368"]
C4 = """            SFD_MPV_FIND(*si, 4, tmp4, pos, c, t, n1, n2, lim, p, i, found4)
            if (pos == NULL || pos == q) {"""
C4N = """            SFD_MPV_FIND(*si, 4, tmp4, %s, c, t, n1, n2, lim, p, i, found4)
            if (%s == NULL || %s == q) {"""
D = ["u32 c;", "u32 t;", "u8 *pos;", "s32 n1;", "s32 n2;", "s32 lim;", "u8 *p;", "s32 i;"]
DB = "".join("    %s\n" % d for d in D)
REPL = {}
for pos in range(len(D) + 1):
    d = D[:pos] + ["u8 *pos2;"] + D[pos:]
    REPL["p%d" % pos] = [(C4, C4N % ("pos2", "pos2", "pos2")), ("    u8 tmp4[8];\n" + DB, "    u8 tmp4[8];\n" + "".join("    %s\n" % x for x in d))]
