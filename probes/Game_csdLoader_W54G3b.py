"""Wave 54 (agent G3): InterpolateHermite with t*t as the inline's local: product operands reversed."""
R = "InterpolateHermite__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey"
SCORE = [R]
H = """    float dv = v1 - v0;
    return v0 + (d * in * t + ((-2.0f * dv + d * (in + out)) * (t * t * t) +
                               (3.0f * dv - d * (2.0f * in + out)) * (t * t)));"""
REPL = {"base": []}
import itertools
P1 = ["d * in * t", "t * (d * in)"]
P2 = ["(-2.0f * (v1 - v0) + d * (in + out)) * (t2 * t)", "(t2 * t) * (-2.0f * (v1 - v0) + d * (in + out))"]
P3 = ["(3.0f * (v1 - v0) - d * (2.0f * in + out)) * t2", "t2 * (3.0f * (v1 - v0) - d * (2.0f * in + out))"]
for i, j, k in itertools.product(range(2), range(2), range(2)):
    for o in range(2):
        s = (P2[j] + " + " + P3[k]) if o == 0 else (P3[k] + " + " + P2[j])
        REPL["p%d%d%d%d" % (i, j, k, o)] = [(H, "    float t2 = t * t;\n    return v0 + (%s + (%s));" % (P1[i], s))]
