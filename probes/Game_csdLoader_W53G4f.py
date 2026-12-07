"""Wave 53 (agent G4): InterpolateHermite's polynomial inline: dv and t*t passed as parameters."""
import itertools
exec(open("probes/Game_csdLoader_W53G4c.py", encoding="utf-8").read().split("REPL = {")[0])
ARGS["dv"] = "k1->m_value.m_float - k0->m_value.m_float"
ARGS["t2"] = "t * t"
ARGS["t"] = "t"
REPL = {"base": []}
def add(name, params, body_dv, t2):
    dv = "dv" if body_dv else "(v1 - v0)"
    decl = ""
    e = "v0 + (d * in * t + ((-2.0f * %s + d * (in + out)) * %s + (3.0f * %s - d * (2.0f * in + out)) * %s))" % (dv, "(%s * t)" % t2, dv, t2)
    her = "inline float Hermite(" + ", ".join("float " + p for p in params) + ") {\n    return " + e + ";\n}\n"
    call = ("    float t = KeyRatio(frame, k0, k1);\n    CValue v;\n    v.m_float = Hermite(" + ", ".join(ARGS[p] for p in params) +
            ");\n    *out = v;\n}\n")
    REPL[name] = [(OLD, RATIO + her + HEAD + call)]
for base in (["t", "v0", "in", "d", "out", "v1"], ["t", "v0", "v1", "in", "d", "out"], ["v0", "in", "d", "out", "v1", "t"]):
    bn = "_".join(base)
    # dv param instead of v1
    b2 = [p for p in base if p != "v1"]
    for i in range(len(b2) + 1):
        add("dv%d_%s" % (i, bn), b2[:i] + ["dv"] + b2[i:], True, "(t * t)")
        for j in range(len(b2) + 2):
            p3 = b2[:i] + ["dv"] + b2[i:]
            add("dv%d_t2%d_%s" % (i, j, bn), p3[:j] + ["t2"] + p3[j:], True, "t2")
    for j in range(len(base) + 1):
        add("t2%d_%s" % (j, bn), base[:j] + ["t2"] + base[j:], False, "t2")
