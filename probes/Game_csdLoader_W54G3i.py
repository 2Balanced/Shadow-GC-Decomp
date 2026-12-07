"""Wave 54 (agent G3): InterpolateHermite written out with the weights as locals (v0, in, d, out first): t*t and the value difference."""
R = "InterpolateHermite__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey"
SCORE = [R]
OLD = """    float t = KeyRatio(frame, k0, k1);
    CValue v;
    v.m_float = Hermite(t, k0->m_value.m_float, k0->m_tangentIn, (float)(k1->m_frame - k0->m_frame),
                        k0->m_tangentOut, k1->m_value.m_float);"""
import itertools
REPL = {"base": []}
T = "    float t = KeyRatio(frame, k0, k1);\n"
L = {"v0": "    float v0 = k0->m_value.m_float;\n", "in": "    float in = k0->m_tangentIn;\n",
     "d": "    float d = (float)(k1->m_frame - k0->m_frame);\n", "out": "    float tout = k0->m_tangentOut;\n",
     "dv": "    float dv = k1->m_value.m_float - v0;\n", "t2": "    float t2 = t * t;\n",
     "di": "    float di = d * in;\n",
     "a": "    float a = -2.0f * DV + d * (in + tout);\n",
     "b": "    float b = 3.0f * DV - d * (2.0f * in + tout);\n"}
RET = "    CValue v;\n    v.m_float = v0 + (di * t + (a * (T2 * t) + b * T2));"
n = 0
for usedv in (0, 1):
    for uset2 in (0, 1):
        rest = ["di", "a", "b"] + (["dv"] if usedv else []) + (["t2"] if uset2 else [])
        for perm in itertools.permutations(rest):
            if usedv and perm.index("dv") > min(perm.index("a"), perm.index("b")):
                continue
            body = T + L["v0"] + L["in"] + L["d"] + L["out"] + "".join(L[p] for p in perm) + RET
            body = body.replace("DV", "dv" if usedv else "(k1->m_value.m_float - v0)").replace("T2", "t2" if uset2 else "(t * t)")
            REPL["y%d%d_" % (usedv, uset2) + "_".join(perm)] = [(OLD, body)]
# the cube's spelling, dv a local, t*t an expression
REPL2 = {}
for k, v in list(REPL.items()):
    if k.startswith("y10_"):
        for ci, cube in enumerate(["(t * (t * t))", "(t * t * t)"]):
            REPL2[k + "_c%d" % ci] = [(v[0][0], v[0][1].replace("a * ((t * t) * t)", "a * " + cube))]
REPL.update(REPL2)
