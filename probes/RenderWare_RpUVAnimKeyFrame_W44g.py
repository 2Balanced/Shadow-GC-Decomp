"""Wave 44, RenderWare/RpUVAnimKeyFrame: fn_8045345C, where the fourth matrix word's local is
assigned (W44f's best order has retail's registers with the load one instruction early)."""
SYMBOLS = {"fn_8045345C": "void fn_8045345C(float *out, float *from)\n{"}
DECL = "".join("    float %s;\n" % x for x in "determinant,upperRight,inverse,m10,m00,m01,m11,lowerRight,lowerLeft,zero = 0.0f,d".split(","))
def body(pre, det, inblock="", lr="d * inverse", dead="    inverse = zero;\n"):
    return DECL + "\n" + dead + pre + """    determinant = %s;
    if (determinant != zero) {
%s        inverse = 1.0f / determinant;
        upperRight = -from[3] * inverse;
        lowerLeft = -from[4] * inverse;
        lowerRight = %s;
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
""" % (det, inblock, lr)
B = {}
B["pre"] = body("    d = from[5];\n", "from[2] * d - from[3] * from[4]")
B["embed"] = body("", "from[2] * (d = from[5]) - from[3] * from[4]")
B["after"] = body("", "from[2] * from[5] - from[3] * from[4];\n    d = from[5]")
B["inblock"] = body("", "from[2] * from[5] - from[3] * from[4]", "        d = from[5];\n")
B["inblock2"] = body("", "from[2] * from[5] - from[3] * from[4]", "", "from[5];\n        lowerRight *= inverse")
B["neg_first"] = body("", "-(from[3] * from[4]) + from[2] * (d = from[5])")
B["bc_var"] = body("    d = from[3] * from[4];\n", "from[2] * from[5] - d", "", "from[5] * inverse")
BODIES = {"fn_8045345C": B}
# the off-diagonal product as a statement of its own, so that the load stands between two statements
for holder in ("upperRight", "inverse", "m10", "m00", "m01", "m11", "lowerRight", "lowerLeft", "determinant"):
    B["stmt_" + holder] = body("    %s = from[3] * from[4];\n    d = from[5];\n" % holder, "from[2] * d - %s" % holder)
B["stmt_new"] = body("    cross = from[3] * from[4];\n    d = from[5];\n", "from[2] * d - cross").replace("    float d;\n", "    float d;\n    float cross;\n")
B["stmt_new1"] = body("    cross = from[3] * from[4];\n    d = from[5];\n", "from[2] * d - cross").replace("    float determinant;\n", "    float cross;\n    float determinant;\n")
