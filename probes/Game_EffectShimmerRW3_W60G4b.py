"""Wave 60 (agent G4): Draw, combinations of the self-copy that keeps distance's node (W60G4a
self_both: `distance = distance;` in both arms of the field_0x13C test; the arms' copies are a
later web of distance, coloured the same as the first and deleted) with uRange written in place
(hoisted as a temporary above the loads) and vRange declared first, and the split form where the
sqrt result is a variable of its own (root) and distance only the later web."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
_a = {"__file__": os.path.join(os.path.dirname(__file__), "Game_EffectShimmerRW3_W60G4a.py")}
exec(open(os.path.join(os.path.dirname(__file__), "Game_EffectShimmerRW3_W60G4a.py")).read(), _a)
SCORE = _a["SCORE"]
DIST, IF0, ELSE0, DIV = _a["DIST"], _a["IF0"], _a["ELSE0"], _a["DIV"]
SELF = [(IF0, IF0 + "                        distance = distance;\n"),
        (ELSE0, "                        distance = distance;\n" + ELSE0)]
UIN = [("    float px;\n    float uRange;\n", "    float px;\n"), ("    uRange = u[1] - u[0];\n", ""),
       ("m_vertices[vertex].u = uRange * ", "m_vertices[vertex].u = (u[1] - u[0]) * "),
       ("m_vertices[vertex].u = uRange * ", "m_vertices[vertex].u = (u[1] - u[0]) * "),
       ("m_quad[q].u = uRange * ", "m_quad[q].u = (u[1] - u[0]) * ")]
VFF = [("    float screenHeight;\n    float vRange;\n", "    float screenHeight;\n"),
       ("    int vertex;\n    float px;\n", "    int vertex;\n    float vRange;\n    float px;\n")]
VFF2 = [("    float screenHeight;\n    float vRange;\n", "    float screenHeight;\n"),
        ("    int row;\n", "    float vRange;\n    int row;\n")]
# root: the sqrt result as a variable of its own, distance the copy in both arms
ROOT = [(DIST, DIST.replace("distance = fn_8000FEE4(", "float root = fn_8000FEE4(")
                   .replace("                                           m_", "                                             m_")),
        ("                        amplitude = m_amplitude.x * std::sin(distance * freq + phase);\n"
         "                        ended = false;\n",
         "                        amplitude = m_amplitude.x * std::sin(root * freq + phase);\n"
         "                        ended = false;\n"
         "                        distance = root;\n"),
        (ELSE0, "                        distance = root;\n" + ELSE0)]

REPL = {
    "self_uin": SELF + UIN,
    "self_vff": SELF + VFF,
    "self_uin_vff": SELF + UIN + VFF,
    "self_uin_vff2": SELF + UIN + VFF2,
    "root": ROOT,
    "root_uin_vff": ROOT + UIN + VFF,
    "root_uin_vff2": ROOT + UIN + VFF2,
}

# uRange kept as a statement, with one more in-place `u[1] - u[0]` so that the optimizer's common
# subexpression takes it (a temporary numbered above the loads, defined at uRange's statement)
QU = ("m_quad[q].u = uRange * ", "m_quad[q].u = (u[1] - u[0]) * ")
C0U = ("m_vertices[vertex].u = uRange * ", "m_vertices[vertex].u = (u[1] - u[0]) * ")
REPL.update({
    "root_vff": ROOT + VFF,
    "root_vff_cseq": ROOT + VFF + [QU],
    "root_vff_cse0": ROOT + VFF + [C0U],
    "root_vff_cseq0": ROOT + VFF + [QU, C0U],
    "root_cseq": ROOT + [QU],
})

# Results (rows / blind): self_uin 159, self_vff 161, self_uin_vff 169/15, root 152/10 (distance
# kept at its declared node, f22), root_uin_vff 145/15, root_vff 142/10, root_vff_cseq 136/10
# (every saved float retail's; +2 @N names inside Draw), root_vff_cse0 136, root_vff_cseq0 136,
# root_cseq 148; the *_vff2 variants did not build (vRange declared twice).
