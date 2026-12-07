"""Wave 53 (agent G4): InterpolateHermite's polynomial inline: operand spellings on the best parameter orders."""
import itertools
exec(open("probes/Game_csdLoader_W53G4c.py", encoding="utf-8").read().split("REPL = {")[0])
PERMS = ["v0_v1_in_d_out", "v0_in_d_v1_out", "v0_in_d_out_v1", "v0_in_v1_d_out", "v1_v0_in_d_out"]
T3 = {"a": "(t * t * t)", "b": "(t * (t * t))"}
DT = {"a": "d * in * t", "b": "t * (d * in)", "c": "in * d * t"}
DV = {"l": True, "x": False}
S1 = {"a": "(in + out)", "b": "(out + in)"}
S2 = {"a": "(2.0f * in + out)", "b": "(out + 2.0f * in)", "c": "(in * 2.0f + out)"}
REPL = {"base": []}
for pn in PERMS:
    perm = pn.split("_")
    for (t3n, t3), (dtn, dt), (dvn, dvl), (s1n, s1), (s2n, s2) in itertools.product(T3.items(), DT.items(), DV.items(), S1.items(), S2.items()):
        dv = "dv" if dvl else "(v1 - v0)"
        e = "v0 + (%s + ((-2.0f * %s + d * %s) * %s + (3.0f * %s - d * %s) * (t * t)))" % (dt, dv, s1, t3, dv, s2)
        decl = "    float dv = v1 - v0;\n" if dvl else ""
        her = "inline float Hermite(float t, " + ", ".join("float " + p for p in perm) + ") {\n" + decl + "    return " + e + ";\n}\n"
        call = ("    float t = KeyRatio(frame, k0, k1);\n    CValue v;\n    v.m_float = Hermite(t, " + ", ".join(ARGS[p] for p in perm) +
                ");\n    *out = v;\n}\n")
        REPL["_".join([pn, t3n, dtn, dvn, s1n, s2n])] = [(OLD, RATIO + her + HEAD + call)]
