"""Wave 54 (agent G3): InterpolateHermite: t*t as the inline's local and the value difference as a common subexpression (swaps their allocator indices)."""
R = "InterpolateHermite__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey"
SCORE = [R]
H = """    float dv = v1 - v0;
    return v0 + (d * in * t + ((-2.0f * dv + d * (in + out)) * (t * t * t) +
                               (3.0f * dv - d * (2.0f * in + out)) * (t * t)));"""
def V(decl, a, b, c):
    return [(H, decl + "    return v0 + (%s + ((-2.0f * (v1 - v0) + d * (in + out)) * %s +\n (3.0f * (v1 - v0) - d * (2.0f * in + out)) * %s));" % (a, b, c))]
REPL = {"base": []}
A = ["d * in * t", "t * (d * in)"]
B = ["(t2 * t)", "(t * t2)", "(t * t * t)"]
for i, a in enumerate(A):
    for j, b in enumerate(B):
        REPL["a%db%d" % (i, j)] = V("    float t2 = t * t;\n", a, b, "t2")
        REPL["n%db%d" % (i, j)] = V("", a, b.replace("t2", "(t * t)"), "(t * t)")
