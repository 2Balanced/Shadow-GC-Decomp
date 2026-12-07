"""Wave 53 (agent G4): InterpolateHermite: t as the frame parameter written in place."""
import itertools
exec(open("probes/Game_csdLoader_W53G4c.py", encoding="utf-8").read().split("REPL = {")[0])
RATIOW = """inline float KeyRatio(float frame, const SKey *k0, const SKey *k1) {
    if (k1->m_frame - k0->m_frame <= 0) {
        frame = 0.0f;
    } else {
        frame = (frame - (float)k0->m_frame) / (float)(k1->m_frame - k0->m_frame);
    }
    return frame;
}
"""
TW = """    if (k1->m_frame - k0->m_frame <= 0) {
        frame = 0.0f;
    } else {
        frame = (frame - (float)k0->m_frame) / (float)(k1->m_frame - k0->m_frame);
    }
"""
TS = {
    "rw": (RATIOW, "    float t = KeyRatio(frame, k0, k1);\n", "t"),
    "rwf": (RATIOW, "    frame = KeyRatio(frame, k0, k1);\n", "frame"),
    "rf": (RATIO, "    frame = KeyRatio(frame, k0, k1);\n", "frame"),
    "tw": ("", TW, "frame"),
}
EX = {"x": "v0 + (d * in * t + ((-2.0f * dv + d * (in + out)) * (t * t * t) + (3.0f * dv - d * (2.0f * in + out)) * (t * t)))",
      "l": None}
REPL = {"base": []}
for perm in itertools.permutations(["d", "v0", "v1", "in", "out"]):
    for tn, (pre, tdecl, targ) in TS.items():
        for xn in ("x", "l", "w"):
            if xn == "x":
                body = "    float dv = v1 - v0;\n    return " + EX["x"] + ";\n"
            elif xn == "l":
                body = "    float dv = v1 - v0;\n    float t2 = t * t;\n    float t3 = t2 * t;\n    return v0 + (d * in * t + ((-2.0f * dv + d * (in + out)) * t3 + (3.0f * dv - d * (2.0f * in + out)) * t2));\n"
            else:
                body = "    v1 = v1 - v0;\n    return v0 + (d * in * t + ((-2.0f * v1 + d * (in + out)) * (t * t * t) + (3.0f * v1 - d * (2.0f * in + out)) * (t * t)));\n"
            her = "inline float Hermite(float t, " + ", ".join("float " + p for p in perm) + ") {\n" + body + "}\n"
            call = tdecl + "    CValue v;\n    v.m_float = Hermite(" + targ + ", " + ", ".join(ARGS[p] for p in perm) + ");\n    *out = v;\n}\n"
            REPL["_".join(perm) + "_" + tn + "_" + xn] = [(OLD, pre + her + HEAD + call)]
