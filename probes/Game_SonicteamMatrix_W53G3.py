# Wave 53 (agent G3): fn_8040BCD4 row-0 values as locals of the determinant inline (inline locals
# are numbered below the optimizer's common subexpressions), declared in several orders.
NL = "\n"
OLD = "    float det = Determinant(m);" + NL + "    if (det == 0.0f) {" + NL + "        return;"
ANCH = "void fn_8040BCD4(Mtx34f *m) {" + NL + "    float r00;"
def D(name, decl, expr="a0 * (m11 * m22 - m12 * m21) + a1 * (m12 * m20 - m10 * m22) + a2 * (m10 * m21 - m11 * m20)"):
    return ("inline float " + name + "(const Mtx34f *m) {" + NL + decl + "    return " + expr + ";" + NL + "}" + NL + NL)
def v(name, decl, **k):
    return [(ANCH, D(name, decl, **k) + ANCH), (OLD, "    float det = " + name + "(m);" + NL + "    if (det == 0.0f) {" + NL + "        return;")]
L = lambda *xs: "".join("    " + x + NL for x in xs)
REPL = {
    "i012": v("DetA", L("float a0 = m00;", "float a1 = m01;", "float a2 = m02;")),
    "i210": v("DetB", L("float a2 = m02;", "float a1 = m01;", "float a0 = m00;")),
    "i102": v("DetC", L("float a1 = m01;", "float a0 = m00;", "float a2 = m02;")),
    "d210": v("DetD", L("float a2;", "float a1;", "float a0;", "a2 = m02;", "a1 = m01;", "a0 = m00;")),
    "r210": v("DetE", L("float det;", "float a2 = m02;", "float a1 = m01;", "float a0 = m00;", "det = a0 * (m11 * m22 - m12 * m21) + a1 * (m12 * m20 - m10 * m22) + a2 * (m10 * m21 - m11 * m20);"), expr="det"),
}
SCORE = ["fn_8040BCD4"]
