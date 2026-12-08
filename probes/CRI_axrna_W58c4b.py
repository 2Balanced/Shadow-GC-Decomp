# Wave 58 (C4): fn_803CEA60's expanded pan setters: the pan parameter left unmodified (so the
# inliner substitutes the constant argument itself) and the clamp kept in new locals.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
A = SRC.index("void fn_803CDBA0(AxrnaHn *hn, int ch, int pan) {\n")
E = SRC.index("/* Sets the volume of every voice.")
FN = SRC[A:E]
def mk(decl, clamp, v="p"):
    return """void fn_803CDBA0(AxrnaHn *hn, int ch, int pan) {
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

""" % (decl, clamp, v, v, v)
REPL = {
    "p_nest": [(FN, mk("    int p;\n", "    p = MAX(MIN(pan, 15), -15);\n"))],
    "tp": [(FN, mk("    int t;\n    int p;\n", "    t = MIN(pan, 15);\n    p = MAX(t, -15);\n"))],
    "pt": [(FN, mk("    int p;\n    int t;\n", "    t = MIN(pan, 15);\n    p = MAX(t, -15);\n"))],
    "p_two": [(FN, mk("    int p;\n", "    p = MIN(pan, 15);\n    p = MAX(p, -15);\n"))],
    "t_pan": [(FN, mk("    int t;\n", "    t = MIN(pan, 15);\n    pan = MAX(t, -15);\n", "pan"))],
}
SCORE = ["fn_803CDBA0", "fn_803CEA60"]
