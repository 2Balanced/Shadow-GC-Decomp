"""Wave 52 (R1), RpTriStrip fn_8045D3A8: colsim wants the strip numbered after the hoisted /3
constant (v87, a back-end temporary): the walk as an expanded inline (inline_max_size raised)."""
import os
SCORE = ["fn_8045D3A8"]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "RenderWare", "RpTriStrip.c"), encoding="utf-8").read().replace("\r\n", "\n")
SIG = "u32 fn_8045D3A8(TriStripList *strip, TriStripEdge *edge, TriStripNode **buckets,\n                RpBuildMeshTriangle *triangles, s32 trial) {\n"
a = _src.index(SIG)
e = _src.index("\n}\n", a) + 3
BODY = _src[a + len(SIG):e]
def inl(params, call, pre="#pragma push\n#pragma inline_max_size(10000)\n", post="#pragma pop\n"):
    return (pre + "static inline u32 TriStripWalk(" + params + ") {\n" + BODY + "\n" + SIG + call + "}\n" + post)
P = "TriStripList *strip, TriStripEdge *edge, TriStripNode **buckets,\n                RpBuildMeshTriangle *triangles, s32 trial"
REPL = {
 "inl": [(SIG + BODY, inl(P, "    return TriStripWalk(strip, edge, buckets, triangles, trial);\n"))],
 "inl_nopush": [(SIG + BODY, inl(P, "    return TriStripWalk(strip, edge, buckets, triangles, trial);\n", "#pragma inline_max_size(10000)\n", ""))],
 "inl_noT": [(SIG + BODY, inl("TriStripList *strip, TriStripEdge *edge, TriStripNode **buckets, s32 trial", "    return TriStripWalk(strip, edge, buckets, trial);\n"))],
}
