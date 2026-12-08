# Wave 58 (C4): fn_803CEA60's expanded pan setters. GC/2.7's optimizer does not fold a comparison
# of long (CRI's Sint32) values, while the frontend folds a conditional whose operands are both
# literals after inline substitution. So: the pan parameter unmodified (substituted by the inliner),
# MIN into a long local (folded by the frontend), MAX on that local (its test kept, its arms
# propagated as literals): retail's COND(t > -15, K, -15).
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
A = SRC.index("void fn_803CDBA0(AxrnaHn *hn, int ch, int pan) {\n")
E = SRC.index("/* Sets the volume of every voice.")
FN = SRC[A:E]
def mk(sig, decl, clamp, v="p"):
    return """void fn_803CDBA0(%s) {
%s    if (hn == 0) {
        return;
    }
    if (ch >= hn->nch) {
        return;
    }
%s    if (%s == hn->pan[ch]) {
        return;
    }
    hn->pan[ch] = %s;
    fn_803CDB50();
    if (hn->vc[ch] != 0) {
        fn_8038A380(hn->vc[ch], lbl_80568F7C[%s + 15]);
    }
    fn_803CDB30();
}

""" % (sig, decl, clamp, v, v, v)
S1 = "AxrnaHn *hn, int ch, long pan"
S2 = "AxrnaHn *hn, long ch, long pan"
REPL = {
    "tp_l": [(FN, mk(S1, "    long t;\n    long p;\n", "    t = MIN(pan, 15);\n    p = MAX(t, -15);\n"))],
    "pt_l": [(FN, mk(S1, "    long p;\n    long t;\n", "    t = MIN(pan, 15);\n    p = MAX(t, -15);\n"))],
    "tp_l2": [(FN, mk(S2, "    long t;\n    long p;\n", "    t = MIN(pan, 15);\n    p = MAX(t, -15);\n"))],
    "p_two_l": [(FN, mk(S1, "    long p;\n", "    p = MIN(pan, 15);\n    p = MAX(p, -15);\n"))],
    "t_pan_l": [(FN, mk(S1, "    long t;\n", "    t = MIN(pan, 15);\n    pan = MAX(t, -15);\n", "pan"))],
    "pan_l": [(FN, mk(S1, "", "    pan = MIN(pan, 15);\n    pan = MAX(pan, -15);\n", "pan"))],
}
SCORE = ["fn_803CDBA0", "fn_803CEA60"]
REPL["p_two_l2"] = [(FN, mk(S2, "    long p;\n", "    p = MIN(pan, 15);\n    p = MAX(p, -15);\n"))]
