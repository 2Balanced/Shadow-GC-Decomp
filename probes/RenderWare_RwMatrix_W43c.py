# Wave 43: the orthonormalise worker (fn_8047E298) with the vector helpers (R5LengthSq, R5Dot):
# the absolute dot products as ternaries, through an inline absolute value, or as the if/else.
SCORE = ["fn_8047E298"]
SQ = {
 "right": """    {
        RwV3d sq;

        sq.x = right.x * right.x;
        sq.y = right.y * right.y;
        sq.z = right.z * right.z;
        rightScale = fn_80482394(sq.x + sq.y + sq.z);
    }
""",
 "up": """    {
        RwV3d sq;

        sq.x = up.x * up.x;
        sq.y = up.y * up.y;
        sq.z = up.z * up.z;
        upScale = fn_80482394(sq.x + sq.y + sq.z);
    }
""",
 "at": """    {
        RwV3d sq;

        sq.x = at.x * at.x;
        sq.y = at.y * at.y;
        sq.z = at.z * at.z;
        atScale = fn_80482394(sq.x + sq.y + sq.z);
    }
""",
}
SQNEW = {k: "    %sScale = fn_80482394(R5LengthSq(&%s));\n" % (k, k) for k in SQ}
DOTS_OLD = """                upAt = up.x * at.x + up.y * at.y + up.z * at.z;
                if (upAt >= 0.0f) {
                } else {
                    upAt = -upAt;
                }
                atRight = at.x * right.x + at.y * right.y + at.z * right.z;
                if (atRight >= 0.0f) {
                } else {
                    atRight = -atRight;
                }
                rightUp = right.x * up.x + right.y * up.y + right.z * up.z;
                if (rightUp >= 0.0f) {
                } else {
                    rightUp = -rightUp;
                }
"""
DOTS = {
 "ifelse": DOTS_OLD.replace("up.x * at.x + up.y * at.y + up.z * at.z", "R5Dot(&up, &at)").replace(
     "at.x * right.x + at.y * right.y + at.z * right.z", "R5Dot(&at, &right)").replace(
     "right.x * up.x + right.y * up.y + right.z * up.z", "R5Dot(&right, &up)"),
 "tern": """                upAt = R5Dot(&up, &at);
                upAt = (upAt >= 0.0f) ? upAt : -upAt;
                atRight = R5Dot(&at, &right);
                atRight = (atRight >= 0.0f) ? atRight : -atRight;
                rightUp = R5Dot(&right, &up);
                rightUp = (rightUp >= 0.0f) ? rightUp : -rightUp;
""",
 "abs": """                upAt = R5Abs(R5Dot(&up, &at));
                atRight = R5Abs(R5Dot(&at, &right));
                rightUp = R5Abs(R5Dot(&right, &up));
""",
 "tern2": """                upAt = (R5Dot(&up, &at) >= 0.0f) ? R5Dot(&up, &at) : -R5Dot(&up, &at);
                atRight = (R5Dot(&at, &right) >= 0.0f) ? R5Dot(&at, &right) : -R5Dot(&at, &right);
                rightUp = (R5Dot(&right, &up) >= 0.0f) ? R5Dot(&right, &up) : -R5Dot(&right, &up);
""",
}
ABS = """/* The absolute value of a real. */
static inline f32 R5Abs(f32 x) {
    return (x >= 0.0f) ? x : -x;
}

/* Orthonormalises a matrix"""
REPL = {}
for sk in ("old", "new"):
    for dk, d in DOTS.items():
        rep = [(DOTS_OLD, d), ("/* Orthonormalises a matrix", ABS)]
        if sk == "new":
            rep += [(SQ[k], SQNEW[k]) for k in SQ]
        REPL["%s_%s" % (sk, dk)] = rep
PLAIN = {
 "ptern": """                upAt = up.x * at.x + up.y * at.y + up.z * at.z;
                upAt = (upAt >= 0.0f) ? upAt : -upAt;
                atRight = at.x * right.x + at.y * right.y + at.z * right.z;
                atRight = (atRight >= 0.0f) ? atRight : -atRight;
                rightUp = right.x * up.x + right.y * up.y + right.z * up.z;
                rightUp = (rightUp >= 0.0f) ? rightUp : -rightUp;
""",
 "pabs": """                upAt = R5Abs(up.x * at.x + up.y * at.y + up.z * at.z);
                atRight = R5Abs(at.x * right.x + at.y * right.y + at.z * right.z);
                rightUp = R5Abs(right.x * up.x + right.y * up.y + right.z * up.z);
""",
 "pabs2": """                upAt = up.x * at.x + up.y * at.y + up.z * at.z;
                upAt = R5Abs(upAt);
                atRight = at.x * right.x + at.y * right.y + at.z * right.z;
                atRight = R5Abs(atRight);
                rightUp = right.x * up.x + right.y * up.y + right.z * up.z;
                rightUp = R5Abs(rightUp);
""",
 "pif2": """                upAt = up.x * at.x + up.y * at.y + up.z * at.z;
                if (upAt < 0.0f) {
                    upAt = -upAt;
                }
                atRight = at.x * right.x + at.y * right.y + at.z * right.z;
                if (atRight < 0.0f) {
                    atRight = -atRight;
                }
                rightUp = right.x * up.x + right.y * up.y + right.z * up.z;
                if (rightUp < 0.0f) {
                    rightUp = -rightUp;
                }
""",
 "pifself": """                upAt = up.x * at.x + up.y * at.y + up.z * at.z;
                if (upAt >= 0.0f) {
                    upAt = upAt;
                } else {
                    upAt = -upAt;
                }
                atRight = at.x * right.x + at.y * right.y + at.z * right.z;
                if (atRight >= 0.0f) {
                    atRight = atRight;
                } else {
                    atRight = -atRight;
                }
                rightUp = right.x * up.x + right.y * up.y + right.z * up.z;
                if (rightUp >= 0.0f) {
                    rightUp = rightUp;
                } else {
                    rightUp = -rightUp;
                }
""",
}
for k, v in PLAIN.items():
    REPL[k] = [(DOTS_OLD, v), ("/* Orthonormalises a matrix", ABS)]
import itertools
DECL_OLD = """                f32 upAt;
                f32 atRight;
                f32 rightUp;
"""
DD = {"u": "                f32 upAt;\n", "a": "                f32 atRight;\n", "r": "                f32 rightUp;\n"}
for perm in itertools.permutations("uar"):
    for k in ("ptern", "pabs"):
        REPL["%s_%s" % (k, "".join(perm))] = [(DOTS_OLD, PLAIN[k]), ("/* Orthonormalises a matrix", ABS), (DECL_OLD, "".join(DD[x] for x in perm))]
# function-scope declarations
FS_OLD = """    f32 rightScale;
    f32 upScale;
    f32 atScale;
"""
for perm in itertools.permutations("uar"):
    for pos in ("before", "after"):
        fd = "".join(DD[x].replace("                ", "    ") for x in perm)
        new_fs = (fd + FS_OLD) if pos == "before" else (FS_OLD + fd)
        REPL["fs_%s_%s" % (pos, "".join(perm))] = [(DOTS_OLD, PLAIN["ptern"]), ("/* Orthonormalises a matrix", ABS), (DECL_OLD, ""), (FS_OLD, new_fs)]
