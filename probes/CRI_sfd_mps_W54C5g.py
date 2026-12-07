SCORE = ["fn_803F2BB8"]
A0 = """    s32 cnt;
    *skip = 0;
    if (len >= hn->x028 + 3 && SfdMpsAllZero(p, hn->x028) != 0) {
        *skip = hn->x028;
        return;
    }
"""
REPL = {"base": []}
REPL["n1"] = [(A0, """    s32 n;
    s32 cnt;
    *skip = 0;
    n = hn->x028;
    if (len >= n + 3 && SfdMpsAllZero(p, n) != 0) {
        *skip = n;
        return;
    }
""")]
REPL["n2"] = [(A0, """    s32 cnt;
    s32 n;
    *skip = 0;
    n = hn->x028;
    if (len >= n + 3 && SfdMpsAllZero(p, n) != 0) {
        *skip = n;
        return;
    }
""")]
REPL["n3"] = [(A0, """    s32 cnt;
    s32 n;
    *skip = 0;
    if (len >= (n = hn->x028) + 3 && SfdMpsAllZero(p, n) != 0) {
        *skip = n;
        return;
    }
""")]
REPL["n4"] = [(A0, """    s32 cnt;
    *skip = 0;
    if (len >= hn->x028 + 3 && SfdMpsAllZero(p, hn->x028) != 0) {
        *skip = hn->x028;
        return;
    }
""".replace("s32 cnt;\n", "s32 cnt;\n    s32 n = hn->x028;\n").replace("hn->x028 + 3 && SfdMpsAllZero(p, hn->x028)", "n + 3 && SfdMpsAllZero(p, n)").replace("*skip = hn->x028;", "*skip = n;"))]
AZ = """static inline s32 SfdMpsAllZero(u8 *p, s32 n) {
    s32 i;"""
REPL["z1"] = [(AZ, """static inline s32 SfdMpsAllZero(u8 *q, s32 n) {
    u8 *p = q;
    s32 i;""")]
REPL["z2"] = [(AZ, """static inline s32 SfdMpsAllZero(u8 *q, s32 n) {
    s32 i;
    u8 *p = q;""")]
