SCORE = ["fn_803F2528"]
U0 = "static inline void SfdMpsUpdNum(SfdMpsHn *hn) {"
U1 = "static inline s32 SfdMpsUpdNum(SfdMpsHn *hn) {"
E0 = "    w->x08 = n8;\n    w->x04 = n4;\n}\n"
E1 = "    w->x08 = n8;\n    w->x04 = n4;\n    return w->x04;\n}\n"
C0 = """            SfdMpsUpdNum(hn);
            if (hn->work->x04 >= 2) {"""
C1 = """            if (SfdMpsUpdNum(hn) >= 2) {"""
S0 = """        case 1:
            v = a;
            break;
        case 2:"""
S1 = """        case 2:"""
S1b = """        default:
            v = a;
            break;
        case 1:
            v = a;
            break;
"""
REPL = {}
REPL["r"] = [(U0, U1), (E0, E1), (C0, C1)]
REPL["sw"] = [(S0, S1)]
REPL["rsw"] = REPL["r"] + [(S0, S1)]
SW0 = """        switch (fn_803FC0D8(hn, 0x3B)) {
        case 1:
            v = a;
            break;
        case 2:
            SfdMpsUpdNum(hn);
            if (hn->work->x04 >= 2) {
                v = 2;
            } else {
                v = a;
            }
            break;
        default:
            v = a;
            break;
        }"""
SW1 = """        switch (fn_803FC0D8(hn, 0x3B)) {
        case 1:
            v = a;
            break;
        case 2:
            if (SfdMpsUpdNum(hn) >= 2) {
                v = 2;
            } else {
                v = a;
            }
            break;
        case 0:
        default:
            v = a;
            break;
        }"""
BASE = [(U0, U1), (E0, E1), (SW0, SW1)]
REPL["b0"] = BASE
Q0 = """    if (p[3] == 0xB3) {
        return 1;
    }
    return p[3] == 0xB8;"""
REPL["b1"] = BASE + [(Q0, """    if (p[3] == 0xB3) {
        return 1;
    }
    return (u8)p[3] == 0xB8;""")]
REPL["b2"] = BASE + [(Q0, """    if (p[3] == 0xB3) {
        return 1;
    }
    return (p[3] & 0xFF) == 0xB8;""")]
REPL["b3"] = BASE + [(Q0, """    c = p[3];
    if (c == 0xB3) {
        return 1;
    }
    return c == 0xB8;"""), ("static inline s32 SfdMpsIsSeqTop(u8 *p, s32 n) {\n", "static inline s32 SfdMpsIsSeqTop(u8 *p, s32 n) {\n    s32 c;\n")]
REPL["b4"] = BASE + [(Q0, """    c = p[3];
    if (c == 0xB3) {
        return 1;
    }
    return c == 0xB8;"""), ("static inline s32 SfdMpsIsSeqTop(u8 *p, s32 n) {\n", "static inline s32 SfdMpsIsSeqTop(u8 *p, s32 n) {\n    u8 c;\n")]
for nm, typ, last in (("b5", "s32", "(u8)c == 0xB8"), ("b6", "u32", "(u8)c == 0xB8"), ("b7", "s32", "(c & 0xFF) == 0xB8"), ("b8", "u16", "(u8)c == 0xB8"), ("b9", "s8", "(u8)c == 0xB8")):
    REPL[nm] = BASE + [(Q0, """    c = p[3];
    if (c == 0xB3) {
        return 1;
    }
    return %s;""" % last), ("static inline s32 SfdMpsIsSeqTop(u8 *p, s32 n) {\n", "static inline s32 SfdMpsIsSeqTop(u8 *p, s32 n) {\n    %s c;\n" % typ)]
GB = "static inline u8 SfdMpsByte(u8 *p, s32 i) {\n    return p[i];\n}\n\nstatic inline s32 SfdMpsIsSeqTop(u8 *p, s32 n) {\n"
H0 = "static inline s32 SfdMpsIsSeqTop(u8 *p, s32 n) {\n"
REPL["c1"] = BASE + [(H0, GB), (Q0, Q0.replace("return p[3] == 0xB8;", "return SfdMpsByte(p, 3) == 0xB8;"))]
REPL["c2"] = BASE + [(H0, GB), (Q0, Q0.replace("p[3]", "SfdMpsByte(p, 3)"))]
REPL["c3"] = BASE + [(Q0, """    switch (p[3]) {
    case 0xB3:
        return 1;
    }
    return p[3] == 0xB8;""")]
REPL["c4"] = BASE + [(Q0, """    if (p[3] == 0xB3) {
        return 1;
    }
    return (u8)(p[3] - 0xB8) == 0;""")]
GC = "static inline s32 SfdMpsIsCode(u8 c) {\n    if (c == 0xB3) {\n        return 1;\n    }\n    return c == 0xB8;\n}\n\nstatic inline s32 SfdMpsIsSeqTop(u8 *p, s32 n) {\n"
REPL["d1"] = BASE + [(H0, GB.replace("{\n\n", "{\n    u8 c;\n\n", 0) + "    u8 c;\n"), (Q0, """    c = SfdMpsByte(p, 3);
    if (c == 0xB3) {
        return 1;
    }
    return c == 0xB8;""")]
REPL["d3"] = BASE + [(H0, GC), (Q0, "    return SfdMpsIsCode(p[3]);")]
REPL["d4"] = BASE + [(H0, GC.replace("(u8 c)", "(s32 c)")), (Q0, "    return SfdMpsIsCode(p[3]);")]
REPL["e1"] = [(Q0, "    return (p[3] == 0xB3) ? 1 : (p[3] == 0xB8);")]
REPL["e2"] = [(Q0, "    if (p[3] != 0xB3) {\n        return p[3] == 0xB8;\n    }\n    return 1;")]
REPL["e3"] = [(Q0, "    return p[3] == 0xB3 || p[3] == 0xB8;")]
REPL["e5"] = [(Q0, "    if (p[3] == 0xB3) {\n        return 1;\n    }\n    return p[3] == 0xB8 ? 1 : 0;")]
REPL["e6"] = [(Q0, "    if (p[3] == 0xB3) {\n        return 1;\n    }\n    if (p[3] == 0xB8) {\n        return 1;\n    }\n    return 0;")]
for nm, typ, f, l in (("f1", "s32", "(u8)c == 0xB3", "(u8)c == 0xB8"), ("f2", "s32", "(u32)c == 0xB3", "(u8)c == 0xB8"), ("f3", "u8", "c == 0xB3", "(u8)(s32)c == 0xB8"), ("f4", "s16", "(u8)c == 0xB3", "(u8)c == 0xB8"), ("f5", "u16", "c == 0xB3", "(u8)c == 0xB8")):
    REPL[nm] = [(Q0, """    c = p[3];
    if (%s) {
        return 1;
    }
    return %s;""" % (f, l)), ("static inline s32 SfdMpsIsSeqTop(u8 *p, s32 n) {\n", "static inline s32 SfdMpsIsSeqTop(u8 *p, s32 n) {\n    %s c;\n" % typ)]
