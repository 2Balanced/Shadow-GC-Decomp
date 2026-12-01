"""Wave 47 (r3): fn_804A9914: the read of the effect from the open stream as an inline helper (its
entry and result coloured with the inline locals, retail's r31 once the name is dead)."""
import os, itertools
SCORE = ["fn_804A9914"]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "RenderWare", "RpMultiTexture.c"), encoding="utf-8").read()
SIG = "MTEffect *fn_804A9914(const char *name) {\n"
_a = _src.index(SIG); _e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
ANCH = "/* Finds an effect by name in the current dictionary"
K1 = "    if (!fn_8047CF50(stream, 1, NULL, NULL)"
K2 = "    fn_8048124C(stream, NULL);\n    return loaded;\n"
_t = FN.index(K1); _u = FN.index(K2)
MID = FN[_t:_u]
LOC = ["    u32 length;\n", "    u32 version;\n", "    u32 type;\n", "    MTChunkHeader header;\n", "    MTEffectType *entry;\n", "    MTEffect *loaded;\n"]
OUTER = FN
for d in LOC:
    OUTER = OUTER.replace(d, "", 1)
REPL = {}
def body(mid):
    return "\n".join("    " + l if l else l for l in mid.split("\n"))
for oi, order in enumerate([LOC, LOC[:4] + [LOC[5], LOC[4]], [LOC[4], LOC[5]] + LOC[:4], [LOC[5], LOC[4]] + LOC[:4]]):
    decl = "".join(order)
    h1 = "static inline MTEffect *MTEffectReadStream(RwStream *stream) {\n" + decl + "\n" + MID + "    return loaded;\n}\n\n"
    o1 = OUTER.replace(MID + K2, "    {\n        MTEffect *loaded = MTEffectReadStream(stream);\n        fn_8048124C(stream, NULL);\n        return loaded;\n    }\n")
    REPL["s%d" % oi] = [(ANCH, h1 + ANCH), (FN, o1)]
    o2 = OUTER.replace(MID + K2, "    effect = MTEffectReadStream(stream);\n    fn_8048124C(stream, NULL);\n    return effect;\n")
    REPL["e%d" % oi] = [(ANCH, h1 + ANCH), (FN, o2)]
    h3 = "static inline MTEffect *MTEffectReadStream(RwStream *stream) {\n" + decl + "\n" + MID + K2 + "}\n\n"
    o3 = OUTER.replace(MID + K2, "    return MTEffectReadStream(stream);\n")
    REPL["c%d" % oi] = [(ANCH, h3 + ANCH), (FN, o3)]
