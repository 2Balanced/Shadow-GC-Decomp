"""Wave 46 (a1): fn_80464814 with the normals' format tables in inline helpers (the .sdata2 pool
is types, sizes, scales and the stack ascending, which is how GC/2.7 lays out an inline's arrays)."""
import os, itertools

_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpInterpolatorGameCube.c"),
            encoding="utf-8", newline="").read().replace("\r\n", "\n")
_a = _src.index("/* The normals' GQR setting")
_e = _src.index("\n}\n", _src.index("void fn_80464814(")) + 3
REGION = _src[_a:_e]
_h = REGION.index("/* Interpolates an atomic")
HELPER = REGION[:_h]
FUNC = REGION[_h:]
CALL = "            gqr = NormalFormat(desc, &size, &extra);\n"
assert CALL in FUNC
T = {"t": "    u8 types[5] = { 4, 6, 5, 7, 0 };\n", "z": "    u8 sizes[5] = { 1, 1, 2, 2, 4 };\n",
     "c": "    u8 scales[5] = { 0, 6, 0, 14, 0 };\n"}
alts = []
# A: one helper, declaration orders x statement shapes
BODIES = {
 "p": ("u32 NormalFormat(const RxGCVertexDesc *desc, u32 *size, u32 *extra)",
       "    *size = sizes[desc->type[1]];\n    *extra = (*size * 6) & -(desc->size[1] != 0);\n"
       "    return types[desc->type[1]] | (scales[desc->type[1]] << 8);\n", CALL),
 "q": ("u32 NormalFormat(const RxGCVertexDesc *desc, u32 *size, u32 *extra)",
       "    u32 s = sizes[desc->type[1]];\n    *size = s;\n    *extra = (s * 6) & -(desc->size[1] != 0);\n"
       "    return types[desc->type[1]] | (scales[desc->type[1]] << 8);\n", CALL),
 "r": ("u32 NormalFormat(u32 type, u32 hasScale, u32 *size, u32 *extra)",
       "    *size = sizes[type];\n    *extra = (*size * 6) & -(hasScale != 0);\n"
       "    return types[type] | (scales[type] << 8);\n",
       "            gqr = NormalFormat(desc->type[1], desc->size[1], &size, &extra);\n"),
 "s": ("u32 NormalFormat(const RxGCVertexDesc *desc, u32 *extra, u32 *size)",
       "    *size = sizes[desc->type[1]];\n    *extra = (*size * 6) & -(desc->size[1] != 0);\n"
       "    return types[desc->type[1]] | (scales[desc->type[1]] << 8);\n",
       "            gqr = NormalFormat(desc, &extra, &size);\n"),
 "u": ("u32 NormalFormat(const RxGCVertexDesc *desc, u32 *size, u32 *extra)",
       "    u32 gqr;\n    *size = sizes[desc->type[1]];\n    gqr = types[desc->type[1]] | (scales[desc->type[1]] << 8);\n"
       "    *extra = (*size * 6) & -(desc->size[1] != 0);\n    return gqr;\n", CALL),
}
for bk, (sig, body, call) in BODIES.items():
    for o in itertools.permutations("tzc"):
        h = ("/* The normals' GQR setting, component size and padding for the vertex descriptor. */\n"
             "static inline " + sig + " {\n" + "".join(T[k] for k in o) + "\n" + body + "}\n\n")
        alts.append(h + FUNC.replace(CALL, call))
# B: one getter per table, defined types, sizes, scales; uses in several orders
G = ("static inline u8 NormalType(u32 i) {\n    u8 types[5] = { 4, 6, 5, 7, 0 };\n    return types[i];\n}\n\n"
     "static inline u8 NormalSize(u32 i) {\n    u8 sizes[5] = { 1, 1, 2, 2, 4 };\n    return sizes[i];\n}\n\n"
     "static inline u8 NormalScale(u32 i) {\n    u8 scales[5] = { 0, 6, 0, 14, 0 };\n    return scales[i];\n}\n\n")
USES = [
 "            size = NormalSize(desc->type[1]);\n            extra = (size * 6) & -(desc->size[1] != 0);\n            gqr = NormalType(desc->type[1]) | (NormalScale(desc->type[1]) << 8);\n",
 "            size = NormalSize(desc->type[1]);\n            extra = (size * 6) & -(desc->size[1] != 0);\n            gqr = (NormalScale(desc->type[1]) << 8) | NormalType(desc->type[1]);\n",
 "            gqr = NormalType(desc->type[1]) | (NormalScale(desc->type[1]) << 8);\n            size = NormalSize(desc->type[1]);\n            extra = (size * 6) & -(desc->size[1] != 0);\n",
 "            gqr = (NormalScale(desc->type[1]) << 8) | NormalType(desc->type[1]);\n            size = NormalSize(desc->type[1]);\n            extra = (size * 6) & -(desc->size[1] != 0);\n",
]
for u in USES:
    alts.append(G + FUNC.replace(CALL, u))
_more = []
NL = chr(10)
for a in alts:
    h = a.index("/* Interpolates an atomic")
    for prag in ["opt_lifetimes", "opt_propagation", "opt_common_subs"]:
        _more.append(a[:h] + "#pragma " + prag + " off" + NL + a[h:] + "#pragma " + prag + " reset" + NL)
alts += _more
ALTS = {"region": (REGION, alts)}
