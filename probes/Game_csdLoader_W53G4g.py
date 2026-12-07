"""Wave 53 (agent G4): InterpolateHermite's polynomial inline (t*t written out): how t reaches it."""
import itertools
exec(open("probes/Game_csdLoader_W53G4c.py", encoding="utf-8").read().split("REPL = {")[0])
RATIOP = """inline void KeyRatio(float frame, const SKey *k0, const SKey *k1, float *t) {
    if (k1->m_frame - k0->m_frame <= 0) {
        *t = 0.0f;
    } else {
        *t = (frame - (float)k0->m_frame) / (float)(k1->m_frame - k0->m_frame);
    }
}
"""
TS = {
    "ratio": (RATIO, "    float t = KeyRatio(frame, k0, k1);\n", "float t"),
    "plain": ("", T, "float t"),
    "ptr": (RATIOP, "    float t;\n    KeyRatio(frame, k0, k1, &t);\n", "float t"),
    "ref": (RATIO, "    float t = KeyRatio(frame, k0, k1);\n", "const float &t"),
    "plainref": ("", T, "const float &t"),
}
REPL = {"base": []}
for perm in itertools.permutations(["d", "v0", "v1", "in", "out"]):
    for tn, (pre, tdecl, tparam) in TS.items():
        e = "v0 + (d * in * t + ((-2.0f * dv + d * (in + out)) * (t * t * t) + (3.0f * dv - d * (2.0f * in + out)) * (t * t)))"
        her = "inline float Hermite(" + tparam + ", " + ", ".join("float " + p for p in perm) + ") {\n    float dv = v1 - v0;\n    return " + e + ";\n}\n"
        call = tdecl + "    CValue v;\n    v.m_float = Hermite(t, " + ", ".join(ARGS[p] for p in perm) + ");\n    *out = v;\n}\n"
        REPL["_".join(perm) + "_" + tn] = [(OLD, pre + her + HEAD + call)]
