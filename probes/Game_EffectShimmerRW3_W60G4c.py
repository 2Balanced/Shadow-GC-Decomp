"""Wave 60 (agent G4): Draw, the volatile floats on top of W60G4b root_vff_cseq (every saved float
retail's; 136 rows, 10 blind). Retail colours case 0's waveX (f0) before uEnd (f1) and vEnd (f2),
and those before the reloaded v[1] (f2, which overlaps uEnd's definition): declaration-order
shapes for the case-0 locals."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
_b = {"__file__": os.path.join(os.path.dirname(__file__), "Game_EffectShimmerRW3_W60G4b.py")}
exec(open(os.path.join(os.path.dirname(__file__), "Game_EffectShimmerRW3_W60G4b.py")).read(), _b)
SCORE = _b["SCORE"]
BASE = _b["REPL"]["root_vff_cseq"]

C0HEAD = ("    case 0: {\n"
          "        float uEnd = u[0] + u[1];\n"
          "        float vEnd = v[0] + v[1];\n")
WX = "                float waveX = m_waveX[column] * scale;\n"
WXA = "                waveX = m_waveX[column] * scale;\n"

REPL = {
    "base": BASE,
    # waveX declared at the head of case 0, ahead of uEnd/vEnd
    "c0_wfirst": BASE + [(C0HEAD, "    case 0: {\n        float waveX;\n"
                                   "        float uEnd = u[0] + u[1];\n        float vEnd = v[0] + v[1];\n"),
                         (WX, WXA)],
    # waveX after uEnd/vEnd at the head (same index order as now, other web)
    "c0_wlast": BASE + [(C0HEAD, C0HEAD + "        float waveX;\n"), (WX, WXA)],
    # vEnd before uEnd
    "c0_vu": BASE + [(C0HEAD, "    case 0: {\n        float vEnd = v[0] + v[1];\n"
                               "        float uEnd = u[0] + u[1];\n")],
    "c0_w_vu": BASE + [(C0HEAD, "    case 0: {\n        float waveX;\n        float vEnd = v[0] + v[1];\n"
                                 "        float uEnd = u[0] + u[1];\n"), (WX, WXA)],
    # waveX at function scope among the floats (C style)
    "top_waveX": BASE + [("    float uEnd;\n    float vEnd;\n    float farPlane;\n",
                          "    float uEnd;\n    float vEnd;\n    float waveX;\n    float farPlane;\n"),
                         (WX, WXA)],
    "top_waveX2": BASE + [("    float px;\n", "    float waveX;\n    float px;\n"), (WX, WXA)],
}

# Case 1's float locals declared C style at the head of the i loop (colsim with v[1] moved: amplitude
# numbered lowest, py highest, falloff above falloffY)
C0WF = REPL["c0_wfirst"]
ILOOP1 = ("                    count = m_counts[0] + 1;\n"
          "                    int offset = column + count * (row + i);\n")
def c1decl(order):
    head = "".join("                    float %s;\n" % n for n in order)
    reps = [(ILOOP1, head + ILOOP1),
            ("                    float root = fn_8000FEE4(", "                    root = fn_8000FEE4("),
            ("                                             m_points[offset].y * m_points[offset].y);\n                    float amplitude;\n",
             "                                             m_points[offset].y * m_points[offset].y);\n"),
            ("                        float t = (m_phaseX", "                        t = (m_phaseX"),
            ("                    float fx = m_points[offset].x", "                    fx = m_points[offset].x"),
            ("                    float fy = m_points[offset].y", "                    fy = m_points[offset].y"),
            ("                    float falloffY = 1.0f", "                    falloffY = 1.0f"),
            ("                    float falloff = falloffX", "                    falloff = falloffX"),
            ("                    float py = scale * m_points[offset].y", "                    py = scale * m_points[offset].y")]
    return reps
# names in declaration order as they are now: root, amplitude, t, fx, fy, falloffY, falloff, py
REPL.update({
    "c1_same": C0WF + c1decl(["root", "amplitude", "t", "fx", "fy", "falloffY", "falloff", "py"]),
    "c1_perm": C0WF + c1decl(["root", "py", "t", "fx", "fy", "falloff", "falloffY", "amplitude"]),
    "c1_alast": C0WF + c1decl(["root", "t", "fx", "fy", "falloffY", "falloff", "py", "amplitude"]),
    "c1_alast_sw": C0WF + c1decl(["root", "t", "fx", "fy", "falloff", "falloffY", "py", "amplitude"]),
})

# v[1] (a common subexpression of the reloaded array element, live from the set-up block into both
# cases' heads) needs to be pushed in the first pass: shorten its range in case 1 by computing
# vEnd/uEnd first there
C1HEAD = ("        freq = twoPi / m_waveLength.x;\n"
          "        phase = twoPi * m_phaseX / m_cycle.x;\n"
          "        limit = (s32)field_0x13C;\n"
          "        bool ended = true;\n"
          "        uEnd = u[0] + u[1];\n"
          "        vEnd = v[0] + v[1];\n")
REPL.update({
    "c1h_v_first": C0WF + [(C1HEAD, "        vEnd = v[0] + v[1];\n"
                                     "        freq = twoPi / m_waveLength.x;\n"
                                     "        phase = twoPi * m_phaseX / m_cycle.x;\n"
                                     "        limit = (s32)field_0x13C;\n"
                                     "        bool ended = true;\n"
                                     "        uEnd = u[0] + u[1];\n")],
    "c1h_uv_first": C0WF + [(C1HEAD, "        uEnd = u[0] + u[1];\n"
                                      "        vEnd = v[0] + v[1];\n"
                                      "        freq = twoPi / m_waveLength.x;\n"
                                      "        phase = twoPi * m_phaseX / m_cycle.x;\n"
                                      "        limit = (s32)field_0x13C;\n"
                                      "        bool ended = true;\n")],
})

# Case 1's grid offset as the function-scope `index` (as case 0): a variable with several
# definitions is not forwarded into m_points[...], so its arithmetic is generated at its statement
# (before vertex's), the order colsim needs for case 1's volatile GPRs
OFFS = [("                    int offset = column + count * (row + i);\n",
         "                    index = column + count * (row + i);\n")]
OFFS += [("[offset]", "[index]")] * 10
REPL.update({
    "c1_index": C0WF + OFFS,
})

# waveX's product written scale first (retail multiplies the load by scale: fmuls f0,f0,f26)
REPL.update({
    "c0_wscale": C0WF + [(WXA, "                waveX = scale * m_waveX[column];\n")],
})
REPL.update({
    "c0_wtimes": C0WF + [(WXA, "                waveX = m_waveX[column];\n                waveX *= scale;\n")],
    "c0_wtimes2": REPL["c0_wlast"][:-1] + [(WX, "                waveX = m_waveX[column];\n                waveX *= scale;\n")],
})

# test: where an inline's result is numbered (above or below the loads' band)
WT = REPL["c0_wtimes"]
SUMF = "static inline float SumF(float a, float b) {\n    return a + b;\n}\n\n"
DA = "#pragma pool_data on\nvoid EffectShimmerRW3::vf_0x10() {"
REPL.update({
    "t_inl_uend": WT + [(DA, SUMF + DA),
                        ("        float uEnd = u[0] + u[1];\n        float vEnd = v[0] + v[1];\n",
                         "        float uEnd = SumF(u[0], u[1]);\n        float vEnd = SumF(v[0], v[1]);\n")],
})

# test of the inline-depth model: case 0's uEnd/vEnd as depth-2 inline results, waveX as a depth-1
# inline result (depth 1 above depth 2, both above the loads' band)
SUM2 = SUMF + "static inline float Sum2F(float a, float b) {\n    return SumF(a, b);\n}\n\n"
MULF = "static inline float MulF(float a, float b) {\n    return a * b;\n}\n\n"
REPL.update({
    "t_depth": WT + [(DA, SUM2 + MULF + DA),
                     ("        float uEnd = u[0] + u[1];\n        float vEnd = v[0] + v[1];\n",
                      "        float uEnd = Sum2F(u[0], u[1]);\n        float vEnd = Sum2F(v[0], v[1]);\n"),
                     ("                waveX = m_waveX[column];\n                waveX *= scale;\n",
                      "                waveX = MulF(m_waveX[column], scale);\n")],
    "t_depth_b": WT + [(DA, SUM2 + DA),
                       ("        float uEnd = u[0] + u[1];\n        float vEnd = v[0] + v[1];\n",
                        "        float uEnd = Sum2F(u[0], u[1]);\n        float vEnd = Sum2F(v[0], v[1]);\n")],
})

# c1_perm moved t (declared in the else block before) to the loop head, which changed t's colour and
# left an fmr for amplitude = 0.0f; keep t in its block, on top of c0_wtimes
def c1decl_t(order):
    return [r for r in c1decl(order) if not r[0].startswith("                        float t = ")]
WTX = REPL["c0_wtimes"][len(C0WF):]
REPL.update({
    "c1_perm_t": C0WF + WTX + c1decl_t(["root", "py", "fx", "fy", "falloff", "falloffY", "amplitude"]),
    "c1_perm_wt": C0WF + WTX + c1decl(["root", "py", "t", "fx", "fy", "falloff", "falloffY", "amplitude"]),
})

# without the in-place u[1] - u[0] (its CSE costs Draw 2 @N names in its own parse gap, where this
# source has retail's count): what the rest is worth alone
_QU = _b["QU"]
REPL.update({
    "c1_perm_t_nocse": [r for r in REPL["c1_perm_t"] if r != _QU],
    "c0_wtimes_nocse": [r for r in REPL["c0_wtimes"] if r != _QU],
})

# Results (rows / blind / instructions; base root_vff_cseq 136/10/914):
#   c0_wfirst 134/10, c0_wlast 136, c0_vu 139/14, c0_w_vu 137, top_waveX 134, top_waveX2 134,
#   c1_same 134 (= c0_wfirst), c1_perm 110/13/915, c1_alast 116/11/915, c1_alast_sw 110/13/915,
#   c1h_v_first 138/14, c1h_uv_first 138/12, c1_index 134 (r7/r8 swap stays), c0_wscale 134
#   (`scale * m_waveX[..]` keeps the operand order), c0_wtimes 133/10 (retail's fmuls operand
#   order), c0_wtimes2 136, t_inl_uend 136, t_depth 200/18/916, t_depth_b 200/18/916,
#   c1_perm_t 109/13/915 (the extra instruction is `fmr f2,f0` for amplitude = 0.0f: t f1 and the
#   constant f0 here, t f0 and the constant f2 = amplitude in retail), c1_perm_wt 109/13/915.
#   c1_perm_t_nocse / c0_wtimes_nocse: not run here (src changed; see W60G4d).
