# Wave 53 (agent G3): fn_8040BCD4 row 0 as declared locals used by the determinant AND the results
# (so they are neither forwarded nor reloaded), declared m00 first (highest index).
NL = "\n"
OLD = "    float det = Determinant(m);" + NL + "    if (det == 0.0f) {" + NL + "        return;"
ANCH = "void fn_8040BCD4(Mtx34f *m) {" + NL + "    float r00;"
DR = ("inline float DetRow(const Mtx34f *m, float a0, float a1, float a2) {" + NL +
      "    return a0 * (m11 * m22 - m12 * m21) + a1 * (m12 * m20 - m10 * m22) + a2 * (m10 * m21 - m11 * m20);" + NL + "}" + NL + NL)
def row(src, names):
    for k, n in zip(("M(c, 0, 0)", "M(c, 0, 1)", "M(c, 0, 2)"), names):
        src = src.replace(k, n)
    return src
SUBS = [("M(c, 0, 0)", "a00"), ("M(c, 0, 1)", "a01"), ("M(c, 0, 2)", "a02")]
def v(decl, det, pre=""):
    return [(ANCH, pre + ANCH), (OLD, decl + "    float det = " + det + ";" + NL + "    if (det == 0.0f) {" + NL + "        return;")] + SUBS
L = lambda *xs: "".join("    " + x + NL for x in xs)
E = "a00 * (m11 * m22 - m12 * m21) + a01 * (m12 * m20 - m10 * m22) + a02 * (m10 * m21 - m11 * m20)"
REPL = {
  "l012": v(L("float a00 = m00;", "float a01 = m01;", "float a02 = m02;"), "DetRow(m, a00, a01, a02)", DR),
  "l210": v(L("float a02 = m02;", "float a01 = m01;", "float a00 = m00;"), "DetRow(m, a00, a01, a02)", DR),
  "e012": v(L("float a00 = m00;", "float a01 = m01;", "float a02 = m02;"), E),
  "e210": v(L("float a02 = m02;", "float a01 = m01;", "float a00 = m00;"), E),
  "c012": v(L("const Mtx34f *cm = m;", "float a00 = M(cm, 0, 0);", "float a01 = M(cm, 0, 1);", "float a02 = M(cm, 0, 2);"), "DetRow(m, a00, a01, a02)", DR),
}
SCORE = ["fn_8040BCD4"]
