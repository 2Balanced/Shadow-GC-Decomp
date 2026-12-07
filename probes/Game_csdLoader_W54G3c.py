"""Wave 54 (agent G3): InterpolateHermite: the Hermite weights as the inline's locals (operand order of the products)."""
R = "InterpolateHermite__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey"
SCORE = [R]
H = """    float dv = v1 - v0;
    return v0 + (d * in * t + ((-2.0f * dv + d * (in + out)) * (t * t * t) +
                               (3.0f * dv - d * (2.0f * in + out)) * (t * t)));"""
REPL = {"base": []}
import itertools
DA = "    float a = -2.0f * (v1 - v0) + d * (in + out);\n"
DB = "    float b = 3.0f * (v1 - v0) - d * (2.0f * in + out);\n"
DT = "    float t2 = t * t;\n"
DI = "    float di = d * in;\n"
n = 0
for perm in itertools.permutations([DA, DB, DT]):
    for di in (0, 1, 2):
        decl = "".join(perm)
        if di == 1:
            decl = DI + decl
        elif di == 2:
            decl = decl + DI
        P1 = "di * t" if di else "d * in * t"
        for e in range(2):
            ex = ["v0 + (%s + (a * (t2 * t) + b * t2))", "v0 + (%s + a * (t2 * t) + b * t2)"][e] % P1
            REPL["w%d" % n] = [(H, decl + "    return " + ex + ";")]
            n += 1
