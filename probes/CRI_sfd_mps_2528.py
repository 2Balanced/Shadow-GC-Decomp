U0 = """static inline void SfdMpsUpdNum(SfdMpsHn *hn) {"""
U1 = """static inline s32 SfdMpsUpdNum(SfdMpsHn *hn) {"""
R0 = """    w->x08 = n8;
    w->x04 = n4;
}"""
R1 = """    w->x08 = n8;
    w->x04 = n4;
    return w->x04;
}"""
S0 = """        switch (fn_803FC0D8(hn, 0x3B)) {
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
S1 = """        switch (fn_803FC0D8(hn, 0x3B)) {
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
        default:
            v = a;
            break;
        }"""
S2 = """        switch (fn_803FC0D8(hn, 0x3B)) {
        case 2:
            if (SfdMpsUpdNum(hn) >= 2) {
                v = 2;
            } else {
                v = a;
            }
            break;
        case 1:
            v = a;
            break;
        default:
            v = a;
            break;
        }"""
S3 = """        switch (fn_803FC0D8(hn, 0x3B)) {
        case 0:
        default:
            v = a;
            break;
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
        }"""
S4 = """        switch (fn_803FC0D8(hn, 0x3B)) {
        case 1:
            v = a;
            break;
        case 2:
            v = (SfdMpsUpdNum(hn) >= 2) ? 2 : a;
            break;
        default:
            v = a;
            break;
        }"""
SCORE = ["fn_803F2528", "fn_803F1CB0"]
REPL = {}
for k, sw in (("s1", S1), ("s2", S2), ("s3", S3), ("s4", S4)):
    REPL[k] = [(U0, U1), (R0, R1), (S0, sw)]
