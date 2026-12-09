"""Wave 61 (agent G4), second round: Draw's v[1], relative to src as applied after W61G4f c1_fo_flp
(27 rows, every row v[1]'s register: f1 here, f2 in retail; Draw's @N gaps 117/208, retail's).
colsim on that source (build/t/want_y.txt): 0 floats off when v[1]'s node (the front-end common
subexpression v74) is numbered 32.5-48.5 (among the inner blocks' locals, below case 0's vEnd v48)
or 221.5 and up (back-end temporaries after case 1's head); 17 in the declared band and the later
webs' band (49.5-74.5), 18 among the other common subexpressions and the set-up's temporaries.

(1) The float array is not split: the IR stores both elements through the frame (STFS r1) and
loads v[1] back (LFS v74 = r1), as retail does (stfs to 20/24(r1), lfs f2,24(r1) at 0x400); an
int aggregate would be split (wave 59 R4). Measured here: v as two scalars, the initialiser as
two statements (v[1] first), v[1] read through a pointer in the case heads or in the set-up."""
import os

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]

_SRC = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                         "src", "Game", "EffectShimmerRW3.cpp"), encoding="utf-8").read()
_BODY = _SRC[_SRC.index("void EffectShimmerRW3::vf_0x10() {"):]
I4 = " " * 4
I8 = " " * 8
VDECL = I4 + "float v[2] = {(0.5f + y) / height, (0.5f + (y + rect.h)) / height};\n"
VR = I4 + "vRange = v[1] - v[0];\n"
VE0 = I8 + "float vEnd = v[0] + v[1];\n"
VE1 = I8 + "vEnd = v[0] + v[1];\n"


def all_of(old, new, n=None):
    return [(old, new)] * (_SRC.count(old) if n is None else n)


REPL = {
    # v as two scalars (every v[0]/v[1] in the file renamed; Draw is the only function with a v).
    "g_scal": [(VDECL, I4 + "float v0 = (0.5f + y) / height;\n" + I4
                + "float v1 = (0.5f + (y + rect.h)) / height;\n")]
              + all_of("v[0]", "v0") + all_of("v[1]", "v1"),
    # the initialiser as two statements, v[1] first.
    "g_init10": [(VDECL, I4 + "float v[2];\n" + I4 + "v[1] = (0.5f + (y + rect.h)) / height;\n"
                  + I4 + "v[0] = (0.5f + y) / height;\n")],
    # the case heads read v through a second pointer (one declared after v).
    "g_ptr_heads": [(VDECL, VDECL + I4 + "float *vp = v;\n"), (VE0, I8 + "float vEnd = vp[0] + vp[1];\n"),
                    (VE1, I8 + "vEnd = vp[0] + vp[1];\n")],
    # the set-up reads v[1] through it.
    "g_ptr_top": [(VDECL, VDECL + I4 + "float *vp = v;\n"), (VR, I4 + "vRange = vp[1] - v[0];\n")],
    # spelled differently in the case heads, no pointer variable.
    "g_spell_heads": [(VE0, I8 + "float vEnd = v[0] + *(v + 1);\n"), (VE1, I8 + "vEnd = v[0] + *(v + 1);\n")],
}

# Results: g_scal 484 rows (903 instructions: v0/v1 live in registers, no frame stores or loads),
# g_init10 396 (904: the initialiser's aggregate template goes), g_ptr_heads and g_ptr_top 46 (916:
# the second pointer is not united with v, so v[1] is loaded again in each case head, or at the
# set-up), g_spell_heads 27 (the same object: `*(v + 1)` is v[1] to the front end).
# (3) A reused variable's later lifetime is numbered in the later-web band, between the declared
# locals and the common subexpressions (px's case-1 web was v67 in W61G4c u_cseq, the band v68 on);
# colsim puts v[1] there at 17 floats off, as where it is, so it was not compiled.
# colsim, two-node moves on the applied source: 0 off when case 0's uEnd (v49) and waveX (v50)
# are both numbered above v[1]'s common subexpression, waveX above uEnd (74.6/74.7, 77.1/77.2 or
# 150.1/150.2); vEnd can stay. Also 0 off when v[1]'s node is merged into case 0's vEnd at vEnd's
# number (47.5-48.5; one variable for both values, as retail keeps both in f2), 11-17 elsewhere.
# uEnd written in place in case 0 alone: does the optimizer hoist it into a temporary numbered
# above the common subexpressions (as the row's parity, a GPR, is: v106, above the GPR common
# subexpressions v85-v93)? waveX cannot follow it there: its load is not invariant in the i loop
# (the vertex stores may alias m_waveX), so it stays a variable.
UE0 = " " * 8 + "float uEnd = u[0] + u[1];\n"
UES = " " * 24 + "m_vertices[vertex].u = uEnd;\n"
REPL["g_ue_inplace"] = [(UE0, ""), (UES, " " * 24 + "m_vertices[vertex].u = u[0] + u[1];\n")]

# g_ue_inplace: 34 rows, Draw's optimizer gap +3 (first constant @846 -> @849). uEnd is hoisted
# into v82, above the common subexpressions (u[1] v73, v[1] v74), and takes f0 because waveX (a
# declared local, v49) is still coloured after it, as colsim predicted. Not applied.
# colsim, the whole of case 0's locals (v41-v50) moved above the common subexpressions in their
# present order (an expanded inline's band): 0 off; case 1's moved there as well: 6 off (the saved
# floats). Probe only (helper names invented, so not applicable as such): uEnd and waveX as the
# results of one-line inlines expanded in case 0, to see whether the inline band is reached and
# what it costs in names.
DRAW = "#pragma pool_data on\nvoid EffectShimmerRW3::vf_0x10() {\n"
HELP = ("static inline float ProbeSum(float a, float b) {\n    return a + b;\n}\n\n"
        "static inline float ProbeScale(float a, float b) {\n    return a * b;\n}\n\n")
WX2 = " " * 16 + "waveX = m_waveX[column];\n" + " " * 16 + "waveX *= scale;\n"
REPL["g_inl_a"] = [(DRAW, HELP + DRAW), (UE0, " " * 8 + "float uEnd = ProbeSum(u[0], u[1]);\n"),
                   (WX2, " " * 16 + "waveX = ProbeScale(m_waveX[column], scale);\n")]
REPL["g_inl_b"] = [(DRAW, HELP + DRAW), (UE0, " " * 8 + "float uEnd = ProbeSum(u[0], u[1]);\n"),
                   (WX2, " " * 16 + "waveX = m_waveX[column];\n" + " " * 16 + "waveX = ProbeScale(waveX, scale);\n")]

# g_inl_a, g_inl_b: 30 rows each. Both helpers' results land in the inline band (b: waveX v85,
# uEnd v86, above v[1]'s v72), but numbered in reverse order of expansion, so uEnd (expanded
# first) is above waveX and takes f0. Names: +6 ahead of Draw's casts and Draw's optimizer gap
# +5 (a) / +3 (b). Not applicable (invented helper names, names away from retail).
# g_inl_c: uEnd's helper expanded after waveX's: written in place in the arm (hoisted, as
# g_ue_inplace), waveX's helper in the column loop.
REPL["g_inl_c"] = [(DRAW, HELP + DRAW), (UE0, ""),
                   (UES, " " * 24 + "m_vertices[vertex].u = ProbeSum(u[0], u[1]);\n"),
                   (WX2, " " * 16 + "waveX = m_waveX[column];\n" + " " * 16 + "waveX = ProbeScale(waveX, scale);\n")]

# g_inl_c: 30 rows (names as g_inl_a/b, +6 ahead of the casts, optimizer +6): the case-0 head now
# loads v[0] first and uEnd is f2. The helper route is dropped.
# waveX's product in place, the load alone a variable: `waveX * scale` is invariant in the i loop
# (two registers, no memory), so the optimizer can hoist it into a temporary numbered above the
# common subexpressions (as g_ue_inplace's uEnd); retail's fmuls f0,f0,f26 / fmadds f3,f3,f0,f7
# read the same. Alone (g_wx_prod) and with uEnd in place (g_wx_prod_ue).
WYS = " " * 24 + "m_vertices[vertex].y = falloff * waveX + py;\n"
WXP = [(WX2, " " * 16 + "waveX = m_waveX[column];\n"),
       (WYS, " " * 24 + "m_vertices[vertex].y = falloff * (waveX * scale) + py;\n")]
REPL["g_wx_prod"] = WXP
REPL["g_wx_prod_ue"] = WXP + [(UE0, ""), (UES, " " * 24 + "m_vertices[vertex].u = u[0] + u[1];\n")]

# g_wx_prod: 27 rows, Draw's optimizer gap +1: the product is hoisted into v83 (above the common
# subexpressions, f0 as retail), the load forwarded into a back-end temporary; uEnd is still a
# declared local below v[1]. g_wx_prod_ue: 30 rows, optimizer +4: waveX's product v84 f0 and uEnd
# v81 f1 (both retail's), but u[1]'s and v[1]'s common subexpressions trade numbers (u[1] v72 f1,
# v[1] v73 f0) and the case-0 head computes vEnd (a declared local) ahead of the hoisted uEnd.
# g_all3: vEnd in place as well (hoisted after uEnd, as in W61G4d ip_uv).
VES = " " * 24 + "m_vertices[vertex].v = vEnd;\n"
VE0D = " " * 8 + "float vEnd = v[0] + v[1];\n"
REPL["g_all3"] = REPL["g_wx_prod_ue"] + [(VE0D, ""), (VES, " " * 24 + "m_vertices[vertex].v = v[0] + v[1];\n")]

# g_all3: 0 rows, 914 instructions: Draw matches. u[0] + u[1] and v[0] + v[1] hoisted to case 0's
# head in retail's order, waveX * scale to the column loop, all three numbered above u[1]'s and
# v[1]'s common subexpressions and coloured ahead of v[1] (uEnd f1, vEnd f2, waveX f0; v[1] f2).
# @N: Draw's optimizer gap +7 (first constant @846 -> @853, retail @871; every name from there on
# 18 short of retail's number instead of 25); the file head and the parse gap unchanged. Applied;
# the unit flipped to Matching: ninja 0, main.dol OK, 21/21 (.data -4 / .rodata +4 as before).
# The shapes above are relative to the source before g_all3 was applied.
