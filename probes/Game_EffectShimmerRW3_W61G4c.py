"""Wave 61 (agent G4): Draw, relative to src with W61G4b o_col1 applied (87 rows). The @N cost of
the source's contrived forms (to see whether one of them holds names a code-identical form could
give back to the uRange inline)."""

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]

I20 = " " * 20
I24 = " " * 24
ROOT = I20 + "root = fn_8000FEE4("
REPL = {
    # distance assigned the call directly (wave 59's form): the root trick's name cost
    "d_dist": [(I20 + "float root;\n", ""), (ROOT, I20 + "distance = fn_8000FEE4("),
               (I24 + "amplitude = m_amplitude.x * std::sin(root * freq + phase);\n",
                I24 + "amplitude = m_amplitude.x * std::sin(distance * freq + phase);\n"),
               (I24 + "ended = false;\n" + I24 + "distance = root;\n", I24 + "ended = false;\n"),
               (I24 + "distance = root;\n" + I24 + "float t", I24 + "float t")],
}

# d_dist 111: the root trick costs no names. (3) uRange as a common subexpression of one in-place
# (u[1] - u[0]) (W60G4b root_vff_cseq: every saved float retail's, 2 names): which gaps?
QU = "        m_quad[q].u = uRange * (qx / rect.w) + u[0];\n"
REPL.update({
    "u_cseq": [(QU, "        m_quad[q].u = (u[1] - u[0]) * (qx / rect.w) + u[0];\n")],
})
# u_cseq 81 rows, (0, +2). More occurrences (case 0's, then case 1's vertex u as well):
VU = "m_vertices[vertex].u = uRange * (px / rect.w) + u[0];\n"
VUI = "m_vertices[vertex].u = (u[1] - u[0]) * (px / rect.w) + u[0];\n"
REPL.update({
    "u_cseq2": REPL["u_cseq"] + [(VU, VUI)],
    "u_cseq3": REPL["u_cseq"] + [(VU, VUI), (VU, VUI)],
    "u_cseq_c0": [(VU, VUI)],
})
# u_cseq2 81 (0, +5), u_cseq3 90 (0, +8), u_cseq_c0 81 (0, +4). The parse - optimizer difference of
# every loop/if/else form measured moves by multiples of 3, so the optimizer-only names must sum to
# a multiple of 3. A case-1 web of a variable both cases share costs one optimizer name (wave 58):
# u_cseq (+2) with two variables un-shared (case 1 declares its own) would balance.
C1 = "    case 1: {\n        freq = twoPi / m_waveLength.x;\n"
def own(*decls):
    return (C1, "    case 1: {\n" + "".join("        %s;\n" % d for d in decls) + "        freq = twoPi / m_waveLength.x;\n")
REPL.update({
    "un_count": REPL["u_cseq"] + [own("int count")],
    "un_vertex": REPL["u_cseq"] + [own("int vertex")],
    "un_px": REPL["u_cseq"] + [own("float px")],
    "un_i": REPL["u_cseq"] + [own("int i")],
    "un_col": REPL["u_cseq"] + [own("int col")],
    "un_row": REPL["u_cseq"] + [own("int row")],
})
# Each un-shared variable takes one optimizer name (0, -1): un_count 81, un_vertex 85, un_px 81,
# un_i 99, un_col 107, un_row 126. Two of them with u_cseq give Draw retail's count:
REPL.update({
    "un_count_px": REPL["u_cseq"] + [own("int count", "float px")],
    "un_px_count": REPL["u_cseq"] + [own("float px", "int count")],
    "un_count_vertex": REPL["u_cseq"] + [own("int count", "int vertex")],
})
# un_count_px and un_px_count 81 rows, Draw's gaps 117/208 again (retail's), code identical to
# u_cseq; un_count_vertex 85. Where case 1 declares them (relative to u_cseq):
CNT = I20 + "count = m_counts[0] + 1;\n"
AMP = I20 + "float amplitude;\n"
RT = I20 + "float root;\n"
REPL.update({
    "pl_px_first": REPL["u_cseq"] + [own("int count"), (RT, I20 + "float px;\n" + RT)],
    "pl_px_last": REPL["u_cseq"] + [own("int count"), (AMP, AMP + I20 + "float px;\n")],
    "pl_cnt_init": REPL["u_cseq"] + [own("float px"), (CNT, I20 + "int count = m_counts[0] + 1;\n")],
    "pl_both": REPL["u_cseq"] + [(AMP, AMP + I20 + "float px;\n"), (CNT, I20 + "int count = m_counts[0] + 1;\n")],
    "pl_both2": REPL["u_cseq"] + [(RT, I20 + "float px;\n" + RT), (CNT, I20 + "int count = m_counts[0] + 1;\n")],
})
# Results (Draw rows; @N relative to u_cseq): pl_px_first 81, pl_px_last 96, pl_cnt_init 81,
# pl_both 96, pl_both2 81 (each with Draw's gaps at retail's 117/208; pl_both2 = u_cseq's code with
# px first among case 1's floats and count declared at its assignment). pl_both2 applied (with
# o_col1): 81 rows, the saved floats all retail's.
