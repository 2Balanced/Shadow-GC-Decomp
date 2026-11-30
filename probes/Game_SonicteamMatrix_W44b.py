"""Wave 44, fn_8040BCD4, fourth round: the structure is settled (probes/Game_SonicteamMatrix_W44.py:
the determinant through the inline's const parameter, the results from a const alias of m); this
table varies how the twelve results are stored and in which order they are formed, for the
float register allocation (retail saves f22-f31, the SetValues form f21-f31)."""
import re
SCORE = ['fn_8040BCD4']
SRC = open('src/Game/SonicteamMatrix.cpp', encoding="utf-8").read()
a = SRC.index('void fn_8040BCD4(Mtx34f *m) {')
b = SRC.index('#undef m00', a)
TEXT = SRC[a:b]
E = [
 "inv * (m11 * m22 - m12 * m21)", "inv * -(m01 * m22 - m02 * m21)", "inv * (m01 * m12 - m02 * m11)",
 "inv * -(m01 * m12 * m23 + m02 * m13 * m21 + m03 * m11 * m22 - m03 * m12 * m21 - m02 * m11 * m23 - m01 * m13 * m22)",
 "inv * -(m10 * m22 - m12 * m20)", "inv * (m00 * m22 - m02 * m20)", "inv * -(m00 * m12 - m02 * m10)",
 "inv * (m00 * m12 * m23 + m02 * m13 * m20 + m03 * m10 * m22 - m03 * m12 * m20 - m02 * m10 * m23 - m00 * m13 * m22)",
 "inv * (m10 * m21 - m11 * m20)", "inv * -(m00 * m21 - m01 * m20)", "inv * (m00 * m11 - m01 * m10)",
 "inv * -(m00 * m11 * m23 + m01 * m13 * m20 + m03 * m10 * m21 - m03 * m11 * m20 - m01 * m10 * m23 - m00 * m13 * m21)"]
def rd(e, reader="c"):
    return re.sub(r"\bm(\d\d)\b", lambda mo: "M(%s, %s, %s)" % (reader, mo.group(1)[0], mo.group(1)[1]), e)
HEAD = "void fn_8040BCD4(Mtx34f *m) {\n    float det = Determinant(m);\n    if (det == 0.0f) {\n        return;\n    }\n"
REPL = {"base": []}
def v(name, new, pre=""):
    REPL[name] = [(TEXT, pre + new)]
ALIAS = "    const Mtx34f *c = m;\n"
INV = "    float inv = 1.0f / det;\n"
# direct stores in row order
def direct(order=range(12), alias=ALIAS, inv=INV, reader="c"):
    return HEAD + alias + inv + "".join("    M(m, %d, %d) = %s;\n" % (i // 4, i % 4, rd(E[i], reader)) for i in order) + "}\n"
v("direct", direct())
v("direct_inv_first", HEAD + INV + ALIAS + "".join("    M(m, %d, %d) = %s;\n" % (i // 4, i % 4, rd(E[i])) for i in range(12)) + "}\n")
v("direct_rev", direct(range(11, -1, -1)))
# twelve named results, then the stores
def named(order=range(12), store=range(12)):
    return HEAD + ALIAS + INV + "".join("    float r%d%d = %s;\n" % (i // 4, i % 4, rd(E[i])) for i in order) + \
        "".join("    M(m, %d, %d) = r%d%d;\n" % (i // 4, i % 4, i // 4, i % 4) for i in store) + "}\n"
v("named", named())
v("named_rev", named(range(11, -1, -1)))
v("named_setvalues", HEAD + ALIAS + INV + "".join("    float r%d%d = %s;\n" % (i // 4, i % 4, rd(E[i])) for i in range(12)) +
  "    SetValues(m, " + ", ".join("r%d%d" % (i // 4, i % 4) for i in range(12)) + ");\n}\n")
v("named_rev_setvalues", HEAD + ALIAS + INV + "".join("    float r%d%d = %s;\n" % (i // 4, i % 4, rd(E[i])) for i in range(11, -1, -1)) +
  "    SetValues(m, " + ", ".join("r%d%d" % (i // 4, i % 4) for i in range(12)) + ");\n}\n")
# the twelve-value constructor's body as an inline taking the destination last
SV2 = """inline void SetValuesLast(float v00, float v01, float v02, float v03, float v10, float v11, float v12,
                          float v13, float v20, float v21, float v22, float v23, Mtx34f *m) {
    M(m, 0, 0) = v00; M(m, 0, 1) = v01; M(m, 0, 2) = v02; M(m, 0, 3) = v03;
    M(m, 1, 0) = v10; M(m, 1, 1) = v11; M(m, 1, 2) = v12; M(m, 1, 3) = v13;
    M(m, 2, 0) = v20; M(m, 2, 1) = v21; M(m, 2, 2) = v22; M(m, 2, 3) = v23;
}
"""
v("setvalues_last", HEAD + ALIAS + INV + "    SetValuesLast(" + ", ".join(rd(e) for e in E) + ", m);\n}\n", SV2)
# without a named reciprocal
v("no_inv", HEAD + ALIAS + "    SetValues(m, " + ", ".join(rd(e).replace("inv *", "(1.0f / det) *") for e in E) + ");\n}\n")
# division instead of the reciprocal? (retail multiplies; kept out)
# the alias as a reference used directly
RM = lambda e: re.sub(r"\bm(\d\d)\b", lambda mo: "r.values[%s][%s]" % (mo.group(1)[0], mo.group(1)[1]), e)
v("ref_direct", HEAD + "    const Mtx34f &r = *m;\n" + INV + "    SetValues(m, " + ", ".join(RM(e) for e in E) + ");\n}\n")
# the matrix read as a flat const float array
FM = lambda e: re.sub(r"\bm(\d)(\d)\b", lambda mo: "f[%d]" % (int(mo.group(1)) * 4 + int(mo.group(2))), e)
v("flat", HEAD + "    const float *f = &M(m, 0, 0);\n" + INV + "    SetValues(m, " + ", ".join(FM(e) for e in E) + ");\n}\n")
v("flat_direct", HEAD + "    const float *f = &M(m, 0, 0);\n" + INV + "".join("    M(m, %d, %d) = %s;\n" % (i // 4, i % 4, FM(E[i])) for i in range(12)) + "}\n")
