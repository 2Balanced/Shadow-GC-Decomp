"""Wave 44, RenderWare/RpUVAnimKeyFrame: fn_8045345C, structural shapes (which operand the
determinant test puts first)."""
SYMBOLS = {"fn_8045345C": "void fn_8045345C(float *out, float *from)\n{"}
TAIL = """    out[6] = out[6] - from[6];
    out[7] = out[7] - from[7];
"""
B = {}
B["nodet"] = """    float upperRight, inverse, m10, m00, m11, m01, lowerRight, lowerLeft;
    if (from[2] * from[5] - from[3] * from[4] != 0.0f) {
        inverse = 1.0f / (from[2] * from[5] - from[3] * from[4]);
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
""" + TAIL
B["early_ret"] = """    float upperRight, inverse, m10, m00, determinant, m11, m01, lowerRight, lowerLeft;
    determinant = from[2] * from[5] - from[3] * from[4];
    if (determinant == 0.0f) goto done;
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
done:
""" + TAIL
B["det_reuse"] = """    float upperRight, m10, m00, determinant, m11, m01, lowerRight, lowerLeft;
    determinant = from[2] * from[5] - from[3] * from[4];
    if (determinant != 0.0f) {
        determinant = 1.0f / determinant;
        upperRight = -from[3] * determinant;
        lowerLeft = -from[4] * determinant;
        lowerRight = from[5] * determinant;
        m10 = out[4];
        m11 = out[5];
        m00 = out[2];
        m01 = out[3];
        out[2] = lowerRight * m00 + upperRight * m10;
        out[3] = lowerRight * m01 + upperRight * m11;
        out[4] = lowerLeft * m00 + lowerLeft * m10;
        out[5] = lowerLeft * m01 + lowerLeft * m11;
    }
""" + TAIL
B["block_locals"] = """    float determinant = from[2] * from[5] - from[3] * from[4];
    if (determinant != 0.0f) {
        float inverse = 1.0f / determinant;
        float upperRight = -from[3] * inverse;
        float lowerLeft = -from[4] * inverse;
        float lowerRight = from[5] * inverse;
        float m10 = out[4];
        float m11 = out[5];
        float m00 = out[2];
        float m01 = out[3];
        out[2] = lowerRight * m00 + upperRight * m10;
        out[3] = lowerRight * m01 + upperRight * m11;
        out[4] = lowerLeft * m00 + lowerLeft * m10;
        out[5] = lowerLeft * m01 + lowerLeft * m11;
    }
""" + TAIL
B["noout_locals"] = """    float determinant = from[2] * from[5] - from[3] * from[4];
    if (determinant != 0.0f) {
        float inverse = 1.0f / determinant;
        float upperRight = -from[3] * inverse;
        float lowerLeft = -from[4] * inverse;
        float lowerRight = from[5] * inverse;
        float r0 = lowerRight * out[2] + upperRight * out[4];
        float r1 = lowerRight * out[3] + upperRight * out[5];
        float r2 = lowerLeft * out[2] + lowerLeft * out[4];
        float r3 = lowerLeft * out[3] + lowerLeft * out[5];
        out[2] = r0;
        out[3] = r1;
        out[4] = r2;
        out[5] = r3;
    }
""" + TAIL
B["struct_inv"] = """    struct { float a, b, c, d; } inv;
    float determinant = from[2] * from[5] - from[3] * from[4];
    if (determinant != 0.0f) {
        float inverse = 1.0f / determinant;
        float m10, m11, m00, m01;
        inv.b = -from[3] * inverse;
        inv.c = -from[4] * inverse;
        inv.a = from[5] * inverse;
        m10 = out[4];
        m11 = out[5];
        m00 = out[2];
        m01 = out[3];
        out[2] = inv.a * m00 + inv.b * m10;
        out[3] = inv.a * m01 + inv.b * m11;
        out[4] = inv.c * m00 + inv.c * m10;
        out[5] = inv.c * m01 + inv.c * m11;
    }
""" + TAIL
BODIES = {"fn_8045345C": B}
