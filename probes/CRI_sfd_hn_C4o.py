exec(open("probes/CRI_sfd_hn_C4f.py").read())
SR = """static inline s32 SfdHnStepReady(SfdHn *hn, s32 st) {
    s32 n = st;

    switch (hn->f_004C) {
    case 2:
        n = 2;
        break;
    case 3:
        n = 3;
        break;
    case 4:
    case 6:
        if (SfdHnCanStart(hn)) {
            fn_803FDD44(hn, 7, 6, 0, 0);
            n = 4;
        }
        break;
    }
    return n;
}"""
SR2 = """static inline s32 SfdHnStepReady(SfdHn *hn, s32 st) {
    switch (hn->f_004C) {
    case 2:
        st = 2;
        break;
    case 3:
        st = 3;
        break;
    case 4:
    case 6:
        if (SfdHnCanStart(hn)) {
            fn_803FDD44(hn, 7, 6, 0, 0);
            st = 4;
        }
        break;
    }
    return st;
}"""
SR3 = """static inline s32 SfdHnStepReady(SfdHn *hn, s32 st) {
    switch (hn->f_004C) {
    case 2:
        return 2;
    case 3:
        return 3;
    case 4:
    case 6:
        if (SfdHnCanStart(hn)) {
            fn_803FDD44(hn, 7, 6, 0, 0);
            return 4;
        }
        break;
    }
    return st;
}"""
P7 = S(C1, C2, C3, C4, C5, C6, D, C0)
P3 = S(C1, C2, C3, C0, C4, C5, C6, D)
REPL = {"sr2_p7": P7 + [(SR, SR2)], "sr3_p7": P7 + [(SR, SR3)], "sr2_p3": P3 + [(SR, SR2)], "sr3_p3": P3 + [(SR, SR3)], "sr2_p0": [(SR, SR2)], "sr3_p0": [(SR, SR3)]}
