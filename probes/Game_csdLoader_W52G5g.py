"""Wave 52 (agent G5): DrawQuads (const cast, wrap order, the quad's positions copied through an inline)."""
import itertools
DQ = "DrawQuads__Q24Chao3CSDFPvPCQ34Chao3CSD9SCastInfoRCQ34Chao3CSD27RCPtr<Q34Chao3CSD8CTexList>PvPQ34Chao3CSD5SCast"
DQC = DQ.replace("PvPQ34Chao3CSD5SCast", "PvPCQ34Chao3CSD5SCast")
SCORE = [(DQ, DQC)]
SRC = open("src/Game/csdLoader.cpp", encoding="utf-8").read().replace("\r\n", "\n")
OLDH = "void DrawQuads(void *scene, const SCastInfo *info, const RCPtr<CTexList> &texList, void *unused, SCast *cast) {\n"
a = SRC.index(OLDH)
b = SRC.index("\n}\n", a) + 3
OLD = SRC[a:b]
NEWH = OLDH.replace("SCast *cast", "const SCast *cast")
HEAD = NEWH + """    if (cast->m_textures == 0) {
        return;
    }
    const s32 *params = cast->m_params;
    GetRenderState()->SetParams(params);
    if (cast->m_textures != 0) {
        s32 filter = GetFilter(info);
        GetRenderState()->SetFilter(filter);
        GetRenderState()->SetWrap(GetWrapS(info), GetWrapT(info));
    }
    switch (GetBlendMode(info)) {
    case 0:
        GetRenderState()->SetBlend(1);
        break;
    case 1:
        GetRenderState()->SetBlend(0);
        break;
    }
    s32 alpha;
    switch (GetAlphaMode(info)) {
    case 0:
    case 2:
        alpha = 1;
        break;
    case 1:
        alpha = 0;
        break;
    case 3:
        alpha = 0;
        break;
    default:
        alpha = 1;
        break;
    }
    GetRenderState()->SetAlpha(alpha);
    s32 *textures = cast->m_textures;
    s32 count = cast->m_quadCount;
    s32 n = 0;
    for (s32 q = 0; q < count; q++, n += 4) {
        if (textures[q] >= 0) {
            GetRenderState()->SetTextured(1);
            GetRenderState()->SetTexture(texList, cast->m_textures[q]);
            GetRenderState()->Apply();
            GetPlatform()->DrawTextured(&((SVertexT *)cast->m_transformed)[n], 4, params, 3);
        } else {
            SVertex vertices[4];
            SVertexT *v = (SVertexT *)cast->m_transformed;
"""
TAIL = """            GetRenderState()->SetTextured(0);
            GetRenderState()->Apply();
            GetPlatform()->Draw(vertices, 4, params, 3);
        }
    }
}
"""
PLAIN = "".join("            vertices[%d].m_pos = v[%s].m_pos;\n            vertices[%d].m_color = v[%s].m_color;\n" % (k, "n" if k == 0 else "n + %d" % k, k, "n" if k == 0 else "n + %d" % k) for k in range(4))
INL1 = "static inline void CopyPos(SVec2 &dst, const SVec2 &src) { dst.m_x = src.m_x; dst.m_y = src.m_y; }\n"
INL2 = "static inline void CopyPos(SVec2 *dst, const SVec2 *src) { dst->m_x = src->m_x; dst->m_y = src->m_y; }\n"
INL3 = "static inline void CopyVertex(SVertex *dst, const SVertexT *src) { dst->m_pos = src->m_pos; dst->m_color = src->m_color; }\n"
C1 = "".join("            CopyPos(vertices[%d].m_pos, v[%s].m_pos);\n            vertices[%d].m_color = v[%s].m_color;\n" % (k, "n" if k == 0 else "n + %d" % k, k, "n" if k == 0 else "n + %d" % k) for k in range(4))
C2 = "".join("            CopyPos(&vertices[%d].m_pos, &v[%s].m_pos);\n            vertices[%d].m_color = v[%s].m_color;\n" % (k, "n" if k == 0 else "n + %d" % k, k, "n" if k == 0 else "n + %d" % k) for k in range(4))
C3 = "".join("            CopyVertex(&vertices[%d], &v[%s]);\n" % (k, "n" if k == 0 else "n + %d" % k) for k in range(4))
REPL = {
 "plain": [(OLD, HEAD + PLAIN + TAIL)],
 "ref": [(OLD, INL1 + HEAD + C1 + TAIL)],
 "ptr": [(OLD, INL2 + HEAD + C2 + TAIL)],
 "vtx": [(OLD, INL3 + HEAD + C3 + TAIL)],
}
def gen(pos, col="            vertices[%(k)d].m_color = v[%(i)s].m_color;\n", pre=""):
    out = pre
    for k in range(4):
        i = "n" if k == 0 else "n + %d" % k
        out += pos % {"k": k, "i": i} + col % {"k": k, "i": i}
    return out
VAR = {
 "tmp": gen("            { SVec2 p = v[%(i)s].m_pos; vertices[%(k)d].m_pos = p; }\n"),
 "castpos": gen("            vertices[%(k)d].m_pos = *(SVec2 *)&v[%(i)s];\n"),
 "addr": gen("            vertices[%(k)d].m_pos = *&v[%(i)s].m_pos;\n"),
 "ptrarith": gen("            vertices[%(k)d].m_pos = (v + (%(i)s))->m_pos;\n"),
 "colfirst": gen("", "            vertices[%(k)d].m_color = v[%(i)s].m_color;\n            vertices[%(k)d].m_pos = v[%(i)s].m_pos;\n"),
 "xy": gen("            vertices[%(k)d].m_pos.m_x = v[%(i)s].m_pos.m_x;\n            vertices[%(k)d].m_pos.m_y = v[%(i)s].m_pos.m_y;\n"),
}
for name, body in VAR.items():
    REPL[name] = [(OLD, HEAD + body + TAIL)]
    REPL[name + "_nosr"] = [(OLD, "#pragma opt_strength_reduction off\n" + HEAD + body + TAIL + "#pragma opt_strength_reduction reset\n")]
REPL["plain_nosr"] = [(OLD, "#pragma opt_strength_reduction off\n" + HEAD + PLAIN + TAIL + "#pragma opt_strength_reduction reset\n")]
CP = "            vertices[%(k)d].m_pos = *(SVec2 *)&v[%(i)s];\n"
COLS = {
 "c1": "            vertices[%(k)d].m_color = ((u32 *)v)[(%(i)s) * 5 + 2];\n",
 "c2": "            vertices[%(k)d].m_color = *(u32 *)((u8 *)v + (%(i)s) * sizeof(SVertexT) + 8);\n",
 "c3": "            vertices[%(k)d].m_color = (&v[n])[%(k)d].m_color;\n",
 "c4": "            vertices[%(k)d].m_color = (v + n)[%(k)d].m_color;\n",
 "c5": "            vertices[%(k)d].m_color = v[%(i)s].m_color;\n",
}
REPL = {}
for name, col in COLS.items():
    REPL["cp_" + name] = [(OLD, HEAD + gen(CP, col) + TAIL)]
    REPL["pl_" + name] = [(OLD, HEAD + gen("            vertices[%(k)d].m_pos = v[%(i)s].m_pos;\n", col) + TAIL)]
def gen2(pos, colfmt):
    out = ""
    for k in range(4):
        i = "n" if k == 0 else "n + %d" % k
        out += pos % {"k": k, "i": i} + colfmt % {"k": k, "c": 5 * k + 2, "o": 20 * k + 8}
    return out
COLS2 = {
 "c6": "            vertices[%(k)d].m_color = ((u32 *)v)[n * 5 + %(c)d];\n",
 "c7": "            vertices[%(k)d].m_color = *(u32 *)((u8 *)v + (n * 20 + %(o)d));\n",
 "c8": "            vertices[%(k)d].m_color = ((u32 *)v)[n * 5 + (%(k)d * 5 + 2)];\n",
}
REPL = {}
for name, col in COLS2.items():
    REPL["cp_" + name] = [(OLD, HEAD + gen2(CP, col) + TAIL)]
COLS3 = {
 "d1": "            vertices[%(k)d].m_color = ((u32 *)cast->m_transformed)[n * 5 + %(c)d];\n",
 "d2": "            vertices[%(k)d].m_color = ((const SVertexT *)cast->m_transformed)[n + %(k)d].m_color;\n",
 "d3": "            vertices[%(k)d].m_color = *(u32 *)((u8 *)cast->m_transformed + n * 20 + %(o)d);\n",
}
REPL = {}
for name, col in COLS3.items():
    REPL["cp_" + name] = [(OLD, HEAD + gen2(CP, col) + TAIL)]
    REPL["pl_" + name] = [(OLD, HEAD + gen2("            vertices[%(k)d].m_pos = v[%(i)s].m_pos;\n", col) + TAIL)]
COLD2 = COLS3["d2"]
POSD = "            vertices[%(k)d].m_pos = *(SVec2 *)&((SVertexT *)cast->m_transformed)[%(i)s];\n"
HEADNOV = HEAD.replace("            SVertexT *v = (SVertexT *)cast->m_transformed;\n", "")
LOOPH = """    s32 *textures = cast->m_textures;
    s32 count = cast->m_quadCount;
    s32 n = 0;
    for (s32 q = 0; q < count; q++, n += 4) {
"""
LOOPS = {
 "a": LOOPH,
 "b": "    s32 *textures = cast->m_textures;\n    s32 n = 0;\n    for (s32 q = 0; q < cast->m_quadCount; q++, n += 4) {\n",
 "c": "    s32 count = cast->m_quadCount;\n    s32 *textures = cast->m_textures;\n    s32 n = 0;\n    for (s32 q = 0; q < count; q++, n += 4) {\n",
 "d": "    s32 *textures = cast->m_textures;\n    s32 n = 0;\n    s32 count = cast->m_quadCount;\n    for (s32 q = 0; q < count; q++, n += 4) {\n",
 "e": "    s32 *textures = cast->m_textures;\n    s32 count = cast->m_quadCount;\n    s32 q;\n    s32 n;\n    for (q = 0, n = 0; q < count; q++, n += 4) {\n",
 "f": "    s32 *textures = cast->m_textures;\n    s32 count = cast->m_quadCount;\n    s32 n;\n    s32 q;\n    for (q = 0, n = 0; q < count; q++, n += 4) {\n",
}
REPL = {}
for ln, lp in LOOPS.items():
    REPL["v_" + ln] = [(OLD, HEAD.replace(LOOPH, lp) + gen2(CP, COLD2) + TAIL)]
    REPL["nov_" + ln] = [(OLD, HEADNOV.replace(LOOPH, lp) + gen2(POSD, COLD2) + TAIL)]
LB = LOOPS["b"]
LB2 = "    s32 *textures = cast->m_textures;\n    s32 n = 0;\n    for (s32 q = 0; q < cast->m_quadCount; n += 4, q++) {\n"
LB3 = "    textures = cast->m_textures;\n    s32 n = 0;\n    for (s32 q = 0; q < cast->m_quadCount; q++, n += 4) {\n"
LB4 = "    textures = cast->m_textures;\n    s32 n = 0;\n    for (s32 q = 0; q < cast->m_quadCount; n += 4, q++) {\n"
TOP = "    if (cast->m_textures == 0) {\n        return;\n    }\n    const s32 *params = cast->m_params;\n"
TOP2 = "    s32 *textures;\n    if (cast->m_textures == 0) {\n        return;\n    }\n    const s32 *params = cast->m_params;\n"
REPL = {}
H0 = HEADNOV.replace(LOOPH, LB)
REPL["b2"] = [(OLD, HEADNOV.replace(LOOPH, LB2) + gen2(POSD, COLD2) + TAIL)]
REPL["b3"] = [(OLD, HEADNOV.replace(LOOPH, LB3).replace(TOP, TOP2) + gen2(POSD, COLD2) + TAIL)]
REPL["b4"] = [(OLD, HEADNOV.replace(LOOPH, LB4).replace(TOP, TOP2) + gen2(POSD, COLD2) + TAIL)]
