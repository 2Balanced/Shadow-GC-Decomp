# wave 60 C2: fn_803F770C, FIND1 written out (no macro) as the base for FIND1-only shapes;
# x0 must equal the macro (93), s3 = FIND1's loop value as SfdMpvResult(fn_803D7224(p)) (w59: 80).
SCORE = ["fn_803F770C"]
F1 = "    SFD_MPV_FIND(si, 0xCE, tmp1, pos, code, t, n1, n2, lim, p, i, found1)\n"
FIND1 = """    pos = fn_803D7038(si.c1.data, si.c1.len, 0xCE);
    if (pos != NULL) {
        code = fn_803D7224(pos);
    } else if (si.c2.len == 0) {
        pos = NULL;
    } else {
        n1 = (si.c1.len < 3) ? si.c1.len : 3;
        n2 = (si.c2.len < 3) ? si.c2.len : 3;
        memcpy(tmp1, si.c1.data + si.c1.len - n1, n1);
        memcpy(tmp1 + n1, si.c2.data, n2);
        lim = n2 + n1 - 3;
        p = tmp1;
        for (i = 0; i < lim; p++, i++) {
            if ((t = fn_803D7224(p)) & 0xCE) {
                code = t;
                pos = si.c1.data + si.c1.len - n1 + i;
                goto found1;
            }
        }
        pos = fn_803D7038(si.c2.data, si.c2.len, 0xCE);
        if (pos != NULL) {
            code = fn_803D7224(pos);
        } else {
            pos = NULL;
        }
    }
found1:
"""


def f1(*edits, decl=None):
    """FIND1 written out with (old, new) edits applied to its text."""
    body = FIND1
    for old, new in edits:
        assert old in body, old
        body = body.replace(old, new, 1)
    r = [(F1, body)]
    if decl:
        r.append(decl)
    return r


S3 = ("(t = fn_803D7224(p))", "(t = SfdMpvResult(fn_803D7224(p)))")
REPL = {"base": [], "x0": f1(), "s3": f1(S3)}
# second round: retail's lim = n1 + n2 - 3 in FIND1 only (macro elsewhere) and in every search.
NN = ("lim = n2 + n1 - 3;", "lim = n1 + n2 - 3;")
MACNN = ("    lim = n2 + n1 - 3;  ", "    lim = n1 + n2 - 3;  ")
REPL = {"nn1": f1(NN), "nn1s3": f1(NN, S3), "nnall": f1(NN, decl=MACNN), "nnalls3": f1(NN, S3, decl=MACNN)}
