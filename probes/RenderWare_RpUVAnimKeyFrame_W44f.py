"""Wave 44, RenderWare/RpUVAnimKeyFrame: fn_8045345C with zero in a variable (W44d) and the fourth
matrix word read into a local first ($FORM: lr = lowerRight itself, d = a local of its own)."""
import os
SYMBOLS = {"fn_8045345C": "void fn_8045345C(float *out, float *from)\n{"}
form = os.environ.get("FORM", "lr")
seed = os.environ.get("SEED", "upperRight,inverse,m10,m00,determinant,m11,m01,lowerRight,lowerLeft,zero" + (",d" if form == "d" else "")).split(",")
dead = os.environ.get("DEAD", "inverse")
def body(order):
    d = "lowerRight" if form == "lr" else "d"
    return "".join("    float %s%s;\n" % (x, " = 0.0f" if x == "zero" else "") for x in order) + """
    %s = zero;
    %s = from[5];
    determinant = from[2] * %s - from[3] * from[4];
    if (determinant != zero) {
        inverse = 1.0f / determinant;
        upperRight = -from[3] * inverse;
        lowerLeft = -from[4] * inverse;
        lowerRight = %s * inverse;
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
""" % (dead, d, d, d)
moves = {tuple(seed)}
for i in range(len(seed)):
    for j in range(len(seed)):
        if i != j:
            o = list(seed); x = o.pop(i); o.insert(j, x); moves.add(tuple(o))
BODIES = {"fn_8045345C": {"h%d_%s" % (n, ",".join(o)): body(o) for n, o in enumerate(sorted(moves))}}
