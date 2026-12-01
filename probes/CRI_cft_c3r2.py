SYMBOLS = {"fn_8040A4A8": "void fn_8040A4A8(Float32 *m, Float32 *o) {"}
L = """    Float32 a = m[0], b = m[1], c = m[2];
    Float32 d = m[3], e = m[4], f = m[5];
    Float32 g = m[6], h = m[7], i = m[8];
    Float32 det;
    Float32 r0, r1, r2, r3, r4, r5, r6, r7, r8;
    det = a * e * i + b * f * g + c * d * h - (a * f * h + b * d * i + c * e * g);
    r0 = (e * i - f * h) / det;
    r1 = (c * h - b * i) / det;
    r2 = (b * f - c * e) / det;
    r3 = (f * g - d * i) / det;
    r4 = (a * i - c * g) / det;
    r5 = -(a * f - c * d) / det;
    r6 = (d * h - e * g) / det;
    r7 = (b * g - a * h) / det;
    r8 = (a * e - b * d) / det;
"""
S = "".join("    o[%d] = %s;\n" % (k, "%s") for k in range(9))
V = {}
V["one"] = L + "".join("    o[%d] = 1.0f * r%d;\n" % (k, k) for k in range(9))
V["sc"] = L.replace("    Float32 det;\n", "    Float32 det;\n    Float32 s = 1.0f;\n") + "".join("    o[%d] = s * r%d;\n" % (k, k) for k in range(9))
V["plain"] = L + "".join("    o[%d] = r%d;\n" % (k, k) for k in range(9))
BODIES = {"fn_8040A4A8": V}
