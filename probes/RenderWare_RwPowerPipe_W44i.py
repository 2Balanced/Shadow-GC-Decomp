"""Wave 44 (w5): fn_8049B350: retail keeps the removed node's index in r6 for the test and the
first loop and copies it to r31 for the rest: later loops in an inline function (its parameter the
copy), or a second variable."""
import os
SCORE = ["fn_8049B350"]
_p = os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwPowerPipe.c")
_s = open(_p, encoding="utf-8", newline="").read().replace("\r\n", "\n")
SIG = "RwDlPipelineNode *fn_8049B350(RwDlPipelineNode *node, RwDlPipeline *pipeline) {"
_f = _s[_s.index(SIG):]
A0 = _f.index("            RwUInt32 i;\n            RwUInt32 *dst =")
A1 = _f.index("            sortDst = (RwDlTopSortData *)")
A2 = _f.index("            for (i = index; i < pipeline->numNodes - 1; i++) {\n                memcpy(&pipeline->nodes[i]")
A3 = _f.index("        }\n    }\n    pipeline->numNodes--;")
ALL = _f[A0:A3]
L1 = _f[A0:A1]; L2 = _f[A1:A2]; L34 = _f[A2:A3]
def ded(t):
    return "".join(l[8:] if l.startswith("        ") else l for l in t.splitlines(True))
D1 = "    RwUInt32 i;\n    RwUInt32 *dst = (RwUInt32 *)(pipeline->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38)) + index * 32;\n    RwUInt32 *src = dst + 32;\n"
D2 = "    RwDlTopSortData *sortDst;\n    RwDlTopSortData *sortSrc;\n"
l1body = ded(L1).replace("    RwDlTopSortData *sortDst;\n    RwDlTopSortData *sortSrc;\n", "")
P = "(RwDlPipeline *pipeline, RwUInt32 index) {\n"
REPL = {
  "rest_inl": [(ALL, L1.replace("            RwDlTopSortData *sortDst;\n            RwDlTopSortData *sortSrc;\n", "") + "            RxPipeCloseGap(pipeline, index);\n"),
               (SIG, "static inline void RxPipeCloseGap" + P + "    RwUInt32 i;\n" + D2 + ded(L2) + ded(L34) + "}\n\n" + SIG)],
  "first_inl": [(ALL, "            RwUInt32 i;\n            RwDlTopSortData *sortDst;\n            RwDlTopSortData *sortSrc;\n            RxPipeMoveOutputs(pipeline, index);\n" + L2 + L34),
               (SIG, "static inline void RxPipeMoveOutputs" + P + l1body + "}\n\n" + SIG)],
  "both_inl": [(ALL, "            RxPipeMoveOutputs(pipeline, index);\n            RxPipeCloseGap(pipeline, index);\n"),
               (SIG, "static inline void RxPipeMoveOutputs" + P + l1body + "}\n\nstatic inline void RxPipeCloseGap" + P + "    RwUInt32 i;\n" + D2 + ded(L2) + ded(L34) + "}\n\n" + SIG)],
  "all_inl": [(ALL, "            RxPipeCloseGap(pipeline, index);\n"),
               (SIG, "static inline void RxPipeCloseGap" + P + ded(ALL) + "}\n\n" + SIG)],
}
