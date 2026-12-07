"""Wave 53 (R1), RpTriStrip fn_8045D3A8: the walk as an expanded inline with one exit (break for
the early return), the strip an expansion value numbered above the back end's /3 constant."""
import os
SCORE = ["fn_8045D3A8"]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "RenderWare", "RpTriStrip.c"), encoding="utf-8").read().replace("\r\n", "\n")
SIG = "u32 fn_8045D3A8(TriStripList *strip, TriStripEdge *edge, TriStripNode **buckets,\n                RpBuildMeshTriangle *triangles, s32 trial) {\n"
a = _src.index(SIG)
e = _src.index("\n}\n", a) + 3
BODY = _src[a + len(SIG):e]
BODYB = BODY.replace("        if (node == NULL) {\n            return count;\n        }\n", "        if (node == NULL) {\n            break;\n        }\n")
assert BODYB != BODY
def inl(params, body, call, pre="#pragma push\n#pragma inline_max_size(10000)\n", post="#pragma pop\n"):
    return (pre + "static inline u32 TriStripWalk(" + params + ") {\n" + body + "\n" + SIG + call + "}\n" + post)
P = "TriStripList *strip, TriStripEdge *edge, TriStripNode **buckets, s32 trial"
PL = "TriStripList *s, TriStripEdge *edge, TriStripNode **buckets, s32 trial"
REPL = {
 "brk": [(SIG + BODY, SIG + BODYB)],
 "inl": [(SIG + BODY, inl(P, BODYB, "    return TriStripWalk(strip, edge, buckets, trial);\n"))],
 "inl_loc": [(SIG + BODY, inl(PL, "    TriStripList *strip = s;\n" + BODYB, "    return TriStripWalk(strip, edge, buckets, trial);\n"))],
 "inl_loc2": [(SIG + BODY, inl(PL, BODYB.replace("    u32 count = 0;\n", "    u32 count = 0;\n    TriStripList *strip = s;\n", 1), "    return TriStripWalk(strip, edge, buckets, trial);\n"))],
}
