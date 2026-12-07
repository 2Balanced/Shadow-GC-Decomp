"""Wave 54 (G2): fn_8040BCD4's row 0 as caller locals declared without initialisers ahead of the
results and assigned just before the determinant (the PSMH Load lever: declaration numbers the
node, the assignment places the load)."""
SCORE = ["fn_8040BCD4"]
NL = chr(10)
DECL = "void fn_8040BCD4(Mtx34f *m) {" + NL + "    float r00;" + NL
DET = "    float r23;" + NL + "    float det = Determinant(m);" + NL + "    if (det == 0.0f) {"
COF = "(M(m, 1, 1) * M(m, 2, 2) - M(m, 1, 2) * M(m, 2, 1)) + {b} * (M(m, 1, 2) * M(m, 2, 0) - M(m, 1, 0) * M(m, 2, 2)) + {c} * (M(m, 1, 0) * M(m, 2, 1) - M(m, 1, 1) * M(m, 2, 0))"
def det(a, b, c):
    return "    float r23;" + NL + "    float det = " + a + " * " + COF.format(b=b, c=c) + ";" + NL + "    if (det == 0.0f) {"
REPL = {}
import itertools
names = {"a": "M(m, 0, 0)", "b": "M(m, 0, 1)", "c": "M(m, 0, 2)"}
for decl in itertools.permutations("abc"):
    for asg in [("a", "b", "c"), ("c", "b", "a"), ("b", "a", "c")]:
        d = "".join("    float x%s;" % k + NL for k in decl)
        s = "".join("    x%s = %s;" % (k, names[k]) + NL for k in asg)
        REPL["d%s_a%s" % ("".join(decl), "".join(asg))] = [(DECL, "void fn_8040BCD4(Mtx34f *m) {" + NL + d + "    float r00;" + NL), (DET, s + det("xa", "xb", "xc"))]
# declared after the results
for decl in [("a", "b", "c"), ("c", "b", "a")]:
    d = "".join("    float x%s;" % k + NL for k in decl)
    s = "".join("    x%s = %s;" % (k, names[k]) + NL for k in ("a", "b", "c"))
    REPL["late_%s" % "".join(decl)] = [(DET, "    float r23;" + NL + d + s + det("xa", "xb", "xc"))]
import os
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "Game", "SonicteamMatrix.cpp")).read().replace(chr(13), "")
_i = _src.index("    const Mtx34f *c = m;" + NL + "    float inv = 1.0f / det;")
RES = _src[_i:_src.index("    SetValues(m, r00", _i)]
# step 2: the determinant left in its inline; row 0 loaded into the locals ahead of it and used by
# the results (the back end's value numbering can merge the inline's loads with them)
DET2 = "    float r23;" + NL + "    float det = Determinant(m);" + NL
for decl in [("a", "b", "c"), ("c", "b", "a"), ("b", "a", "c")]:
    for asg in [("a", "b", "c"), ("c", "b", "a")]:
        for where in ["top", "late"]:
            d = "".join("    float x%s;" % k + NL for k in decl)
            s = "".join("    x%s = %s;" % (k, names[k]) + NL for k in asg)
            r = []
            if where == "top":
                r.append((DECL, "void fn_8040BCD4(Mtx34f *m) {" + NL + d + "    float r00;" + NL))
                r.append((DET2, "    float r23;" + NL + s + "    float det = Determinant(m);" + NL))
            else:
                r.append((DET2, "    float r23;" + NL + d + s + "    float det = Determinant(m);" + NL))
            nb = RES
            for k, col in (("a", 0), ("b", 1), ("c", 2)):
                nb = nb.replace("M(c, 0, %d)" % col, "x" + k)
            r.append((RES, nb))
            REPL["v_%s_%s_%s" % ("".join(decl), "".join(asg), where)] = r
