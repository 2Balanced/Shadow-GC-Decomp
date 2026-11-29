# Wave 42 tables, built from the unit's source as it stood when each round ran; once a winning
# shape was adopted the anchors of the earlier rounds may be gone, and those variants then
# compile the current source unchanged.
# fn_8049FB18 (the Im3D render node): retail's loops have the count in r7, the pipe's address in
# r6, the vertex in r8 and the colour bytes in r5/r4/r3.
SYMBOLS = {"fn_8049FB18": "s32 fn_8049FB18(void *self, const void *params) {"}
_src = open(__file__.replace("probes", "src").replace("RenderWare_RwIm3DGameCubePipes.py", "RenderWare/RwIm3DGameCubePipes.c"), encoding="utf-8").read().replace("\r\n", "\n")
def _body(sym):
    a = _src.index(SYMBOLS[sym])
    i = _src.index("{", a + len(SYMBOLS[sym]) - 1)
    d = 0
    for k in range(i, len(_src)):
        if _src[k] == "{": d += 1
        elif _src[k] == "}":
            d -= 1
            if d == 0: return _src[i + 1:k]
_B = _body("fn_8049FB18")
XTRA = {"fn_8049FB18": r"""
#define IM3D_TEX(v) do { GXPosition3f32((v)->x, (v)->y, (v)->z); GXColor4u8((v)->r, (v)->g, (v)->b, (v)->a); GXTexCoord2f32((v)->u, (v)->v); } while (0)
#define IM3D_NOTEX(v) do { GXPosition3f32((v)->x, (v)->y, (v)->z); GXColor4u8((v)->r, (v)->g, (v)->b, (v)->a); } while (0)

static inline void Im3DSubmitTextured2(Im3DVertex *vertex) {
    GXPosition3f32(vertex->x, vertex->y, vertex->z);
    GXColor4u8(vertex->r, vertex->g, vertex->b, vertex->a);
    GXTexCoord2f32(vertex->u, vertex->v);
}

static inline void Im3DSubmit2(Im3DVertex *vertex) {
    GXPosition3f32(vertex->x, vertex->y, vertex->z);
    GXColor4u8(vertex->r, vertex->g, vertex->b, vertex->a);
}
"""}
import re as _re
def _macro(b):
    # every Im3DSubmitTextured(expr); -> { const Im3DVertex *v = expr; IM3D_TEX(v); }
    b = _re.sub(r"Im3DSubmitTextured\(([^;]*)\);", r"{ const Im3DVertex *v = \1; IM3D_TEX(v); }", b)
    b = _re.sub(r"Im3DSubmit\(([^;]*)\);", r"{ const Im3DVertex *v = \1; IM3D_NOTEX(v); }", b)
    return b
BODIES = {"fn_8049FB18": {
    "macro": _macro(_B),
    "nonconst": _B.replace("Im3DSubmitTextured(", "Im3DSubmitTextured2(").replace("Im3DSubmit(", "Im3DSubmit2("),
    "macroDirect": _re.sub(r"Im3DSubmit\(([^;]*)\);", r"IM3D_NOTEX(\1);", _re.sub(r"Im3DSubmitTextured\(([^;]*)\);", r"IM3D_TEX(\1);", _B)),
}}

_N = BODIES["fn_8049FB18"]["nonconst"]
_tri_old = """                while (count--) {
                    Im3DSubmitTextured2(verts++);
                    Im3DSubmitTextured2(verts++);
                    Im3DSubmitTextured2(verts++);
                }"""
_tri_new = """                while (count--) {
                    Im3DSubmitTextured2(&verts[0]);
                    Im3DSubmitTextured2(&verts[1]);
                    Im3DSubmitTextured2(&verts[2]);
                    verts += 3;
                }"""
if not (_tri_old in _N):
    pass
_N2 = _N.replace(_tri_old, _tri_new).replace("u16 count = IM3DSTASH->numVerts / 2;", "u16 count = IM3DSTASH->numVerts >> 1;")
BODIES["fn_8049FB18"]["n2"] = _N2
_gen_old = """            u16 count = stash->numIndices;
            if (stash->flags & 1) {
                while (count--) {
                    Im3DSubmitTextured2(&verts[*indices++]);
                }
            } else {
                while (count--) {
                    Im3DSubmit2(&verts[*indices++]);
                }
            }"""
if not (_gen_old in _N2):
    pass
BODIES["fn_8049FB18"]["n2_after"] = _N2.replace(_gen_old, """            u16 count = stash->numIndices;
            if (stash->flags & 1) {
                while (count--) {
                    Im3DSubmitTextured2(&verts[*indices]);
                    indices++;
                }
            } else {
                while (count--) {
                    Im3DSubmit2(&verts[*indices]);
                    indices++;
                }
            }""")
BODIES["fn_8049FB18"]["n2_idx0"] = _N2.replace(_gen_old, """            u16 count = stash->numIndices;
            if (stash->flags & 1) {
                while (count--) {
                    Im3DSubmitTextured2(&verts[indices[0]]);
                    indices++;
                }
            } else {
                while (count--) {
                    Im3DSubmit2(&verts[indices[0]]);
                    indices++;
                }
            }""")
BODIES["fn_8049FB18"]["n2_cnt16"] = _N2.replace("            u16 count = stash->numIndices;\n", "            u16 count = (u16)stash->numIndices;\n")
BODIES["fn_8049FB18"]["n2_div1"] = _N2.replace("            u16 count = stash->numIndices;\n", "            u16 count = stash->numIndices / 1;\n")

_N3 = _N2.replace("            u16 count = ", "            count = ")
BODIES["fn_8049FB18"]["n3_top"] = _N3.replace("    Im3DStash *stash = IM3DSTASH;\n", "    u16 count;\n    Im3DStash *stash = IM3DSTASH;\n")
BODIES["fn_8049FB18"]["n3_top2"] = _N3.replace("    Im3DVertex *verts = stash->verts;\n", "    Im3DVertex *verts = stash->verts;\n    u16 count;\n")
BODIES["fn_8049FB18"]["n3_blk"] = _N3.replace("        u16 *indices = stash->indices;\n", "        u16 *indices = stash->indices;\n        u16 count;\n").replace(
    "    } else {\n        Im3DSetUpSubmit(stash);", "    } else {\n        u16 count;\n        Im3DSetUpSubmit(stash);")
BODIES["fn_8049FB18"]["n3_blk2"] = _N3.replace("        u16 *indices = stash->indices;\n", "        u16 count;\n        u16 *indices = stash->indices;\n").replace(
    "    } else {\n        Im3DSetUpSubmit(stash);", "    } else {\n        u16 count;\n        Im3DSetUpSubmit(stash);")

BODIES["fn_8049FB18"]["n4_vloc"] = _N2.replace(_gen_old, """            u16 count = stash->numIndices;
            if (stash->flags & 1) {
                while (count--) {
                    Im3DVertex *vertex = &verts[*indices++];
                    Im3DSubmitTextured2(vertex);
                }
            } else {
                while (count--) {
                    Im3DVertex *vertex = &verts[*indices++];
                    Im3DSubmit2(vertex);
                }
            }""")
BODIES["fn_8049FB18"]["n4_vloc2"] = _N2.replace(_gen_old, """            u16 count = stash->numIndices;
            Im3DVertex *vertex;
            if (stash->flags & 1) {
                while (count--) {
                    vertex = &verts[*indices++];
                    Im3DSubmitTextured2(vertex);
                }
            } else {
                while (count--) {
                    vertex = &verts[*indices++];
                    Im3DSubmit2(vertex);
                }
            }""")
BODIES["fn_8049FB18"]["n4_vloc3"] = _N2.replace(_gen_old, """            Im3DVertex *vertex;
            u16 count = stash->numIndices;
            if (stash->flags & 1) {
                while (count--) {
                    vertex = &verts[*indices++];
                    Im3DSubmitTextured2(vertex);
                }
            } else {
                while (count--) {
                    vertex = &verts[*indices++];
                    Im3DSubmit2(vertex);
                }
            }""")
