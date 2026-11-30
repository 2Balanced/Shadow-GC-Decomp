"""Wave 44, RenderWare/RpUVAnimKeyFrame: fn_8045345C, the determinant test and the inverse as a
local 2x2 matrix."""
SYMBOLS = {"fn_8045345C": "void fn_8045345C(float *out, float *from)\n{"}
DECL = """    float upperRight;
    float inverse;
    float m10;
    float m00;
    float determinant;
    float m11;
    float m01;
    float lowerRight;
    float lowerLeft;

"""
def body(cond="determinant != 0.0f", det="determinant = from[2] * from[5] - from[3] * from[4];", decl=DECL):
    return decl + """    %s
    if (%s) {
        inverse = 1.0f / determinant;
        upperRight = -from[3] * inverse;
        lowerLeft = -from[4] * inverse;
        lowerRight = from[5] * inverse;
        m10 = out[4];
        m11 = out[5];
        m00 = out[2];
        m01 = out[3];
        out[2] = lowerRight * m00 + upperRight * m10;
        out[3] = lowerRight * m01 + upperRight * m11;
        out[4] = lowerLeft * m00 + lowerLeft * m10;
        out[5] = lowerLeft * m01 + lowerLeft * m11;
    }
    out[6] = out[6] - from[6];
    out[7] = out[7] - from[7];
""" % (det, cond)
B = {}
B["base"] = body()
B["rev"] = body("0.0f != determinant")
B["notnot"] = body("!(determinant == 0.0f)")
B["zero_var"] = body("determinant != zero", decl=DECL + "    float zero = 0.0f;\n")
B["zero_const"] = body("determinant != zero", decl=DECL + "    const float zero = 0.0f;\n")
B["dbl"] = body("determinant != 0.0")
B["int0"] = body("determinant != 0")
B["truth"] = body("determinant")
# inverse as a local array
ARR = """    float inv[4];
    float m[4];
    float det;

    det = from[2] * from[5] - from[3] * from[4];
    if (det != 0.0f) {
        det = 1.0f / det;
        inv[1] = -from[3] * det;
        inv[2] = -from[4] * det;
        inv[0] = from[5] * det;
        inv[3] = inv[2];
        m[2] = out[4];
        m[3] = out[5];
        m[0] = out[2];
        m[1] = out[3];
        out[2] = inv[0] * m[0] + inv[1] * m[2];
        out[3] = inv[0] * m[1] + inv[1] * m[3];
        out[4] = inv[2] * m[0] + inv[3] * m[2];
        out[5] = inv[2] * m[1] + inv[3] * m[3];
    }
    out[6] = out[6] - from[6];
    out[7] = out[7] - from[7];
"""
B["arr"] = ARR
BODIES = {"fn_8045345C": B}
