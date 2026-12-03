"""Wave 50: fn_80415530 with the four key values read into named locals (tools/colsim.py on the
traced graph: with in1/out0/val0/val1 named and the locals in one of these declaration orders the
simulated colouring is retail's)."""
SCORE = ["fn_80415530"]
def _function(unit, anchor):
    import os
    s = open(os.path.join(os.path.dirname(__file__), "..", "src", unit), newline="").read()
    s = s.replace("\r\n", "\n")
    a = s.index(anchor)
    return s[a:s.index("\n}\n", a) + 3]
OLD = _function("Game/MotionHalfKeyTrack.cpp", 'extern "C" void fn_80415530(float *value')
HEAD = "extern \"C\" void fn_80415530(float *value, float *slope, const HalfKey *prev, const HalfKey *next,\n                            float time) {\n"
CALC = """    s = time - prev->m_time;
    s2 = s * s;
    inv = 1.0f / (next->m_time - prev->m_time);
    inv2 = inv * inv;
    s3 = s2 * s;
    a = inv2 * s3;
    b = s2 * inv;
    d = 2.0f * a * inv;
    c = 3.0f * s2 * inv2;
    c6 = 6.0f * s2 * inv2 * inv;
    d6 = 6.0f * s * inv2;
    f = 2.0f * s * inv;
    h11 = a - b;
    h10 = s + (h11 - b);
    h00 = 1.0f + (d - c);
    h01 = -d + c;
    dh00 = c6 - d6;
    dh01 = -c6 + d6;
    dh11 = c - f;
    dh10 = 1.0f + (dh11 - f);
    *value = p0 * h00 + p1 * h01 + m0 * h10 + m1 * h11;
    *slope = p0 * dh00 + p1 * dh01 + m0 * dh10 + m1 * dh11;
}
"""
NAME = {33: "f", 34: "d6", 35: "c6", 36: "c", 37: "d", 38: "b", 39: "a", 40: "inv2", 41: "inv", 42: "s2", 43: "s",
        44: "dh11", 45: "h11", 62: "m1", 63: "m0", 66: "p0", 70: "p1"}
LOADS = {"p0": "prev->m_value", "p1": "next->m_value", "m0": "prev->m_out", "m1": "next->m_in"}
SOLS = {
    "s1": [33, 34, 35, 40, 41, 42, 38, 36, 37, 39, 43, 70, 62, 63, 66, 44, 45],
    "s2": [35, 40, 34, 41, 38, 36, 33, 39, 42, 37, 62, 43, 70, 63, 66, 44, 45],
    "s3": [33, 34, 35, 40, 41, 36, 42, 38, 37, 62, 39, 43, 70, 63, 66, 44, 45],
    "s5": [33, 35, 40, 34, 41, 36, 42, 38, 39, 37, 43, 70, 63, 62, 66, 44, 45],
}
REPL = {}
for nm, sol in SOLS.items():
    decl = [NAME[x] for x in reversed(sol)]
    for init in ("init", "assign"):
        lines = []
        rest_h = ["h00", "h01", "h10", "dh00", "dh01", "dh10", "s3"]
        for v in decl:
            if v == "h11":
                lines.append("    float h00, h01, h10, h11;\n")
            elif v == "dh11":
                lines.append("    float dh00, dh01, dh10, dh11;\n")
            elif v in LOADS and init == "init":
                lines.append("    float %s = %s;\n" % (v, LOADS[v]))
            else:
                lines.append("    float %s;\n" % v)
        lines.append("    float s3;\n")
        body = "".join(lines)
        calc = CALC
        if init == "assign":
            calc = "".join("    %s = %s;\n" % (v, LOADS[v]) for v in ("p0", "p1", "m0", "m1")) + calc
        REPL[nm + "_" + init] = [(OLD, HEAD + body + calc)]
# natural orders: the key values first, then the factors in the order they are computed
NAT = {
    "nat_pp_mm": ["h11", "dh11", "p0", "p1", "m0", "m1", "s", "s2", "inv", "inv2", "a", "b", "d", "c", "c6", "d6", "f"],
    "nat_p0m0p1m1": ["h11", "dh11", "p0", "m0", "p1", "m1", "s", "s2", "inv", "inv2", "a", "b", "d", "c", "c6", "d6", "f"],
    "nat_pp_mm_top": ["p0", "p1", "m0", "m1", "h11", "dh11", "s", "s2", "inv", "inv2", "a", "b", "d", "c", "c6", "d6", "f"],
}
for nm, decl in NAT.items():
    lines = []
    for v in decl:
        if v == "h11":
            lines.append("    float h00, h01, h10, h11;\n")
        elif v == "dh11":
            lines.append("    float dh00, dh01, dh10, dh11;\n")
        elif v in LOADS:
            lines.append("    float %s = %s;\n" % (v, LOADS[v]))
        else:
            lines.append("    float %s;\n" % v)
    lines.append("    float s3;\n")
    REPL[nm] = [(OLD, HEAD + "".join(lines) + CALC)]
