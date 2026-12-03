exec(open("probes/CRI_sfd_hn_C4f.py").read())
W1 = """    case 1:
        switch (hn->f_004C) {
        case 2:
        case 3:
        case 4:
        case 6:
            n = 2;
            break;
        }
        break;
"""
W2 = """    case 1:
        n = SfdHnStepWait(hn, hn->f_0048);
        break;
"""
W3 = """    case 1:
        n = SfdHnStepWait(hn, st);
        break;
"""
REPL = {}
for nm, w in (("w1", W1), ("w2", W2), ("w3", W3)):
    REPL[nm + "_p4"] = S(w, C2, C3, C4, C0, C5, C6, D)
    REPL[nm + "_p0"] = S(C0, w, C2, C3, C4, C5, C6, D)
