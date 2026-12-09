"""Wave 60 round 2 (agent G4): Draw, relative to src as merged (bebc290b: 115 rows, 915 instructions).
(1) Back to 914 instructions: the `fmr f2,f0` of `amplitude = 0.0f` after `t < 0.0f` (the shared
0.0f constant and amplitude get different registers; retail gives both f2, t f0)."""
import os
_a = {"__file__": os.path.join(os.path.dirname(__file__), "Game_EffectShimmerRW3_W60G4a.py")}
exec(open(os.path.join(os.path.dirname(__file__), "Game_EffectShimmerRW3_W60G4a.py")).read(), _a)
SCORE = _a["SCORE"]

I20 = " " * 20
I24 = " " * 24
I28 = " " * 28
AMPDECL = (I20 + "float falloffY;\n" + I20 + "float amplitude;\n", I20 + "float falloffY;\n")
CASEHEAD = ("        bool ended = true;\n        uEnd = u[0] + u[1];\n",)
ELIF = (I24 + "} else if (t < 0.0f) {\n" + I28 + "amplitude = 0.0f;\n" + I28 + "ended = false;\n" +
        I24 + "} else {\n" + I28 + "amplitude = m_amplitude.x * std::sin(twoPi * t);\n" + I28 +
        "ended = false;\n" + I24 + "}\n")
REPL = {
    "cur": [],
    # amplitude initialised where declared (a dead first definition: its own web, first in code)
    "amp_init": [(I20 + "float amplitude;\n", I20 + "float amplitude = 0.0f;\n")],
    # amplitude declared at the case head, before the loops
    "amp_case": [AMPDECL, (CASEHEAD[0], "        bool ended = true;\n        float amplitude;\n"
                                         "        uEnd = u[0] + u[1];\n")],
    # amplitude among the function-scope floats, declared last
    "amp_top": [AMPDECL, ("    float nearPlane;\n", "    float nearPlane;\n    float amplitude;\n")],
    # the shared 0.0f as a named const local
    "amp_zero": [(I20 + "float amplitude;\n", I20 + "float amplitude;\n" + I20 + "const float zero = 0.0f;\n"),
                 (ELIF, ELIF.replace("t < 0.0f", "t < zero").replace("amplitude = 0.0f;", "amplitude = zero;"))],
    # amplitude = 0.0f as a first definition the sine path overwrites (second definition on one path)
    "amp_second": [(ELIF, I24 + "} else {\n" + I28 + "amplitude = 0.0f;\n" + I28 + "if (t < 0.0f) {\n" +
                    I28 + "    ended = false;\n" + I28 + "} else {\n" + I28 +
                    "    amplitude = m_amplitude.x * std::sin(twoPi * t);\n" + I28 + "    ended = false;\n" +
                    I28 + "}\n" + I24 + "}\n")],
}

# (2) on top of amp_second (914 instructions, 109 rows). GPRs: colsim gives retail's case-1 index
# block when the grid offset's arithmetic is numbered before the vertex index's temporaries (offset
# as a named local: any index 49-100): offset with two definitions is not forwarded to its first use
AMP2 = REPL["amp_second"]
OFF = (I20 + "int offset = column + count * (row + i);\n",)
REPL.update({
    "off2a": AMP2 + [(OFF[0], I20 + "int offset = count * (row + i);\n" + I20 + "offset = column + offset;\n")],
    "off2b": AMP2 + [(OFF[0], I20 + "int offset = count * (row + i);\n" + I20 + "offset += column;\n")],
})
# off2a/off2b: count and offset swap (r4/r5); colsim: offset needs an index above count's (52),
# i.e. declared at function scope ahead of count. The two-statement form adds `offset` first
# (add rD,offset,column); retail adds column first, so also a single statement with a dead first
# definition (the declaration's initialiser) to keep it from being forwarded
TOPI = ("    int i;\n    int count;\n    int vertex;\n    float vRange;\n",)
def topi(decl):
    return (TOPI[0], "    int i;\n    " + decl + "\n    int count;\n    int vertex;\n    float vRange;\n")
REPL.update({
    "offtop_b": AMP2 + [topi("int offset;"),
                        (OFF[0], I20 + "offset = count * (row + i);\n" + I20 + "offset += column;\n")],
    "offtop_init": AMP2 + [topi("int offset = 0;"),
                           (OFF[0], I20 + "offset = column + count * (row + i);\n")],
    "offtop_single": AMP2 + [topi("int offset;"),
                             (OFF[0], I20 + "offset = column + count * (row + i);\n")],
})
# offtop_b: offset is numbered among the declared locals (v47, by declaration order), but case 1's
# count is its later web (v52, above every declared local): offset needs a later web too, so it is
# the variable case 0's grid offset also goes through (single statement in case 1: not forwarded,
# column added first). h_idx: case 1 through the shared `index`, declared between i and count;
# h_off0: case 0's grid offset through `offset` (between i and count), the quad loop keeps index
C0IDX = I20 + "index = column + count * (row + i);\n"
C0USES = [("m_points[index].x / (0.5f", "m_points[offset].x / (0.5f"),
          ("m_points[index].y / (0.5f", "m_points[offset].y / (0.5f"),
          ("px = scale * m_points[index].x", "px = scale * m_points[offset].x"),
          ("float py = scale * m_points[index].y", "float py = scale * m_points[offset].y")]
REPL.update({
    "h_idx": AMP2 + [topi("int index;"), ("    int index;\n    int q = 0;\n", "    int q = 0;\n"),
                     (OFF[0], I20 + "index = column + count * (row + i);\n")] + [("[offset]", "[index]")] * 10,
    "h_off0": AMP2 + [topi("int offset;"), (C0IDX, I20 + "offset = column + count * (row + i);\n")] + C0USES +
              [(OFF[0], I20 + "offset = column + count * (row + i);\n")],
})
# h_idx 207, h_off0 200 (saved GPRs lost). An inline's call is expanded before its statement and its
# result is numbered above the declared locals: case 1's grid offset through a one-line helper
# defined next to ManagerRaster (its names fall where the file is short of retail's)
MR = "static inline RwRaster *ManagerRaster(EffectManagerRW3 *manager) {\n"
GRID = ("static inline int GridOffset(int column, int count, int row) {\n"
        "    return column + count * row;\n}\n\n")
REPL.update({
    "h_inl": AMP2 + [(MR, GRID + MR), (OFF[0], I20 + "int offset = GridOffset(column, count, row + i);\n")],
    "h_inl_off2": AMP2 + [(MR, GRID + MR), (OFF[0], I20 + "int offset;\n" + I20 +
                                            "offset = GridOffset(column, count, row + i);\n")],
})
# h_inl/h_inl_off2 109 (the block unchanged; +3 names at the helper, +1 in Draw). The set-up's r7/r8
# swap: colsim gives retail's r7/r8 when the 1.0f constant's address (lis) is created before
# lbl_805F15B4's (for nearZ): 1/z written ahead of the near plane
NZ = ("    nearZ = lbl_805F15B4->dOpenDevice.zBufferNear;\n    scale = 1.0f / position.z;\n",)
REPL.update({
    "sw_nz": AMP2 + [(NZ[0], "    scale = 1.0f / position.z;\n    nearZ = lbl_805F15B4->dOpenDevice.zBufferNear;\n")],
    "sw_nz_off2b": REPL["off2b"] + [(NZ[0], "    scale = 1.0f / position.z;\n"
                                            "    nearZ = lbl_805F15B4->dOpenDevice.zBufferNear;\n")],
})
# sw_nz 98 (set-up r7/r8 right), sw_nz_off2b 92. Saved floats: uRange needs a number above the
# screen[0] CSE temporary (v73) without the in-place occurrence's 2 names in Draw: uRange as the
# copied result of a one-line inline defined next to ManagerRaster (its result is numbered above
# the declared locals; a float copy is propagated into it)
SWNZ = REPL["sw_nz"]
UR = ("    uRange = u[1] - u[0];\n",)
RANGEOF = "static inline float RangeOf(const float *p) {\n    return p[1] - p[0];\n}\n\n"
SPAN = "static inline float Span(float a, float b) {\n    return b - a;\n}\n\n"
REPL.update({
    "inl_rangeof": SWNZ + [(MR, RANGEOF + MR), (UR[0], "    uRange = RangeOf(u);\n")],
    "inl_span": SWNZ + [(MR, SPAN + MR), (UR[0], "    uRange = Span(u[0], u[1]);\n")],
})

# Results (Draw rows / register-blind rows / instructions; @N = Draw's first constant, the file's
# first group; base cur 115/13/915, @846, @170):
#   amp_init 115/13/915, amp_case 142/12/914, amp_top 142/12/914, amp_zero 117/14/915,
#   amp_second 109/12/914 (APPLIED: no fmr, t f0 and amplitude = the constant f2 as retail; @846),
#   off2a 103/12/914 and off2b 103/12/914 (case-1 block numbered right, count/offset swap r4/r5,
#   and `add rD,offset,column` where retail adds the column first; @846), offtop_b 103 (same),
#   offtop_init 109, offtop_single 109 (both forwarded as before), h_idx 207 and h_off0 200 (saved
#   GPRs lost), h_inl 109 and h_inl_off2 109 (block unchanged; @850: 3 names at the helper, 1 in
#   Draw), sw_nz 98/12/914 (APPLIED: set-up r7/r8 retail's; @846), sw_nz_off2b 92/12/914,
#   inl_rangeof 106/13/915 (@850), inl_span 92/12/914 (every saved float retail's, but @853: 4
#   names in Draw). src after this round = sw_nz (98 rows, 914 instructions); the tables W60G4a-d
#   are relative to earlier sources.

# Round 2b, wave-60 X2's lever (later lifetimes of a reused variable are numbered as a group, ordered
# by where the variable is first assigned; a dead declaration initialiser counts). Relative to src =
# sw_nz. Case 1's grid offset through the shared `index` (its case-1 web a later web; index is first
# assigned in the quad loop, ahead of the loop counters)
REPL.update({
    "x_idx": [(OFF[0], I20 + "index = column + count * (row + i);\n")] + [("[offset]", "[index]")] * 10,
})
# Result: x_idx 98/12/914, @846, IR identical to src: the case-1 assignment of `index` is forwarded
# to its first use like the one-definition `offset` (forwarding goes by definition, not by
# variable), so no later web is made. Checked in colsim on src's graphs (build/t/g_cur_3/4.json)
# instead of building more shapes: reordering the case-1 later webs (row, col, i, count, vertex:
# what dead initialisers can do) leaves the case-1 index block's 7 wrong GPRs as they are (they
# are temporaries of the forwarded offset); the only float later web is px's case-1 web (v67);
# a hill-climb over case 0's and case 1's block locals and the front end's CSE temporaries
# (v68-v77) finds nothing better than 55 wrong, and with v[1] moved to its window (v74 -> 230.5)
# 37 stay wrong, mostly case 0's back-end temporaries.
