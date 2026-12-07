"""Wave 53 (agent G4): InterpolateHermite's polynomial inline: t's position, t2/t3 forms and parameter order."""
import itertools
exec(open("probes/Game_csdLoader_W53G4c.py", encoding="utf-8").read().split("REPL = {")[0])
TM = {
    "loc": ("    float dv = v1 - v0;\n    float t2 = t * t;\n    float t3 = t2 * t;\n", "t2", "t3"),
    "expr": ("    float dv = v1 - v0;\n", "(t * t)", "(t * t * t)"),
    "t2only": ("    float dv = v1 - v0;\n    float t2 = t * t;\n", "t2", "(t2 * t)"),
    "nodv": ("    float t2 = t * t;\n    float t3 = t2 * t;\n", "t2", "t3"),
}
REPL = {"base": []}
for perm in itertools.permutations(["d", "v0", "v1", "in", "out"]):
    for tpos in ("first", "last"):
        for tn, (decl, t2, t3) in TM.items():
            dv = "(v1 - v0)" if tn == "nodv" else "dv"
            e = "v0 + (d * in * t + ((-2.0f * %s + d * (in + out)) * %s + (3.0f * %s - d * (2.0f * in + out)) * %s))" % (dv, t3, dv, t2)
            ps = ["float " + p for p in perm]
            as_ = [ARGS[p] for p in perm]
            if tpos == "first":
                ps = ["float t"] + ps; as_ = ["t"] + as_
            else:
                ps = ps + ["float t"]; as_ = as_ + ["t"]
            her = "inline float Hermite(" + ", ".join(ps) + ") {\n" + decl + "    return " + e + ";\n}\n"
            call = ("    float t = KeyRatio(frame, k0, k1);\n    CValue v;\n    v.m_float = Hermite(" + ", ".join(as_) +
                    ");\n    *out = v;\n}\n")
            REPL["_".join(perm) + "_" + tpos + "_" + tn] = [(OLD, RATIO + her + HEAD + call)]
