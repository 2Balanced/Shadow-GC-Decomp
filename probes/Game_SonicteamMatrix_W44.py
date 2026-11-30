"""Wave 44: fn_8040BCD4 (the in-place inverse). Retail shares the determinant's first and third
cofactors with m00 and m20 but computes the middle one's products again for m10, where
fn_8040BEF8 (same compiler, same file) shares those products across the test."""
SCORE = ['fn_8040BCD4']
SRC = open('src/Game/SonicteamMatrix.cpp', encoding="utf-8").read()
a = SRC.index('void fn_8040BCD4(Mtx34f *m) {')
b = SRC.index('#undef m00', a)
TEXT = SRC[a:b]
REPL = {"base": []}
def v(name, new):
    REPL[name] = [(TEXT, new)]
ARGS = """inv * (m11 * m22 - m12 * m21), inv * -(m01 * m22 - m02 * m21), inv * (m01 * m12 - m02 * m11),
              inv * -(m01 * m12 * m23 + m02 * m13 * m21 + m03 * m11 * m22 - m03 * m12 * m21 - m02 * m11 * m23 - m01 * m13 * m22),
              inv * -(m10 * m22 - m12 * m20), inv * (m00 * m22 - m02 * m20), inv * -(m00 * m12 - m02 * m10),
              inv * (m00 * m12 * m23 + m02 * m13 * m20 + m03 * m10 * m22 - m03 * m12 * m20 - m02 * m10 * m23 - m00 * m13 * m22),
              inv * (m10 * m21 - m11 * m20), inv * -(m00 * m21 - m01 * m20), inv * (m00 * m11 - m01 * m10),
              inv * -(m00 * m11 * m23 + m01 * m13 * m20 + m03 * m10 * m21 - m03 * m11 * m20 - m01 * m10 * m23 - m00 * m13 * m21)"""
assert ARGS in TEXT
# m10's products with their operands the other way round
v("swap_ops", TEXT.replace("inv * -(m10 * m22 - m12 * m20)", "inv * -(m22 * m10 - m20 * m12)"))
# the determinant's middle cofactor with its operands the other way round
DET = "    float det = m00 * (m11 * m22 - m12 * m21) + m01 * (m20 * m12 - m22 * m10) + m02 * (m10 * m21 - m11 * m20);\n"
v("det_swapped", TEXT.replace("    float det = Determinant(m);\n", DET))
# named cofactors
COF = """    float c0 = m11 * m22 - m12 * m21;
    float c1 = m12 * m20 - m10 * m22;
    float c2 = m10 * m21 - m11 * m20;
    float det = m00 * c0 + m01 * c1 + m02 * c2;
"""
v("cof_locals", TEXT.replace("    float det = Determinant(m);\n", COF).replace("inv * (m11 * m22 - m12 * m21),", "inv * c0,").replace("inv * (m10 * m21 - m11 * m20),", "inv * c2,"))
v("cof_locals_neg", TEXT.replace("    float det = Determinant(m);\n", COF).replace("inv * (m11 * m22 - m12 * m21),", "inv * c0,").replace("inv * (m10 * m21 - m11 * m20),", "inv * c2,").replace("inv * -(m10 * m22 - m12 * m20)", "inv * -c1"))
# twelve locals
LOC = "".join("    float a%d%d = m%d%d;\n" % (r, c, r, c) for r in range(3) for c in range(4))
import re
def loc(t):
    head, rest = t.split("{\n", 1)
    return head + "{\n" + LOC + re.sub(r"\bm(\d\d)\b", r"a\1", rest)
v("locals_det_out", loc(TEXT.replace("    float det = Determinant(m);\n", "    float det = m00 * (m11 * m22 - m12 * m21) + m01 * (m12 * m20 - m10 * m22) + m02 * (m10 * m21 - m11 * m20);\n")))
v("locals_cof", loc(REPL["cof_locals"][0][1]))
# direct stores, row by row, from twelve locals
ST = ["m%d%d = %s;" % (i // 4, i % 4, e.strip().rstrip(",")) for i, e in enumerate(re.split(r",\s*\n?\s*(?=inv)", ARGS))]
assert len(ST) == 12, len(ST)
def stores(det):
    body = "void fn_8040BCD4(Mtx34f *m) {\n" + LOC + re.sub(r"\bm(\d\d)\b", r"a\1", det) + "    if (det == 0.0f) {\n        return;\n    }\n    float inv = 1.0f / det;\n"
    for s in ST:
        lhs, rhs = s.split(" = ", 1)
        body += "    " + lhs + " = " + re.sub(r"\bm(\d\d)\b", r"a\1", rhs) + "\n"
    return body + "}\n"
v("stores_locals", stores("    float det = m00 * (m11 * m22 - m12 * m21) + m01 * (m12 * m20 - m10 * m22) + m02 * (m10 * m21 - m11 * m20);\n"))
v("stores_locals_cof", stores(COF).replace("inv * (a11 * a22 - a12 * a21);", "inv * c0;").replace("inv * (a10 * a21 - a11 * a20);", "inv * c2;"))

# --- second round: who reads through what -------------------------------------------------------
DETFN = """inline float DeterminantNC(Mtx34f *m) {
    return m00 * (m11 * m22 - m12 * m21) + m01 * (m12 * m20 - m10 * m22) + m02 * (m10 * m21 - m11 * m20);
}
inline float DeterminantRef(const Mtx34f &r) {
    const Mtx34f *m = &r;
    return m00 * (m11 * m22 - m12 * m21) + m01 * (m12 * m20 - m10 * m22) + m02 * (m10 * m21 - m11 * m20);
}

"""
def body(det, test_wrap=False, reader="m"):
    args = re.sub(r"\bm(\d\d)\b", lambda mo: "M(%s, %s, %s)" % (reader, mo.group(1)[0], mo.group(1)[1]), ARGS)
    s = "void fn_8040BCD4(Mtx34f *m) {\n"
    if reader != "m":
        s += "    const Mtx34f *%s = m;\n" % reader
    s += "    float det = %s;\n" % det
    if test_wrap:
        s += "    if (det != 0.0f) {\n        float inv = 1.0f / det;\n        SetValues(m, " + args + ");\n    }\n}\n"
    else:
        s += "    if (det == 0.0f) {\n        return;\n    }\n    float inv = 1.0f / det;\n    SetValues(m, " + args + ");\n}\n"
    return DETFN + s
v("r2_base", body("Determinant(m)"))
v("r2_wrap", body("Determinant(m)", True))
v("r2_nc", body("DeterminantNC(m)"))
v("r2_nc_wrap", body("DeterminantNC(m)", True))
v("r2_ref", body("DeterminantRef(*m)"))
v("r2_ref_wrap", body("DeterminantRef(*m)", True))
v("r2_c_all", body("Determinant(c)", False, "c"))
v("r2_c_all_wrap", body("Determinant(c)", True, "c"))
v("r2_c_entries", body("Determinant(m)", False, "c"))
v("r2_c_entries_nc", body("DeterminantNC(m)", False, "c"))

# --- third round: r2_c_entries has retail's structure (the determinant through the inline's const
# parameter, the twelve results from a const alias of m, stored through m: loads and whole
# cofactors shared across the test, the middle cofactor's products not) but saves f21 too.
def body3(alias, where="top", det="Determinant(m)", wrap=False, store="SetValues(m, %s);", reader="c", pre=""):
    args = re.sub(r"\bm(\d\d)\b", lambda mo: "M(%s, %s, %s)" % (reader, mo.group(1)[0], mo.group(1)[1]), ARGS)
    s = pre + "void fn_8040BCD4(Mtx34f *m) {\n"
    if where == "top":
        s += alias
    s += "    float det = %s;\n" % det
    if where == "afterdet":
        s += alias
    st = store % args
    if wrap:
        s += "    if (det != 0.0f) {\n" + (alias if where == "late" else "") + "        float inv = 1.0f / det;\n        " + st + "\n    }\n}\n"
    else:
        s += "    if (det == 0.0f) {\n        return;\n    }\n" + (alias if where == "late" else "") + "    float inv = 1.0f / det;\n" + (alias if where == "afterinv" else "") + "    " + st + "\n}\n"
    return s
P = "    const Mtx34f *c = m;\n"
PC = "    const Mtx34f *const c = m;\n"
R = "    const Mtx34f &r = *m;\n    const Mtx34f *c = &r;\n"
for nm, al in (("p", P), ("pc", PC), ("r", R)):
    for wh in ("top", "afterdet", "late", "afterinv"):
        v("r3_%s_%s" % (nm, wh), body3(al, wh))
    v("r3_%s_wrap" % nm, body3(al, "late", wrap=True))
# reading through a cast, no alias
v("r3_cast", body3("", reader="((const Mtx34f *)m)"))
# an inline that takes the source matrix const and the destination
INV = "inline void StoreInverse(Mtx34f *m, const Mtx34f *c, float inv) {\n    SetValues(m, " + re.sub(r"\bm(\d\d)\b", lambda mo: "M(c, %s, %s)" % (mo.group(1)[0], mo.group(1)[1]), ARGS) + ");\n}\n"
v("r3_inl", INV + "void fn_8040BCD4(Mtx34f *m) {\n    float det = Determinant(m);\n    if (det == 0.0f) {\n        return;\n    }\n    StoreInverse(m, m, 1.0f / det);\n}\n")
v("r3_inl_inv", INV + "void fn_8040BCD4(Mtx34f *m) {\n    float det = Determinant(m);\n    if (det == 0.0f) {\n        return;\n    }\n    float inv = 1.0f / det;\n    StoreInverse(m, m, inv);\n}\n")
