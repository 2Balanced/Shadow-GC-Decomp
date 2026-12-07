"""Wave 53 (R2): fn_8044D6E8's format set-up: retail reads desc->frac[0] right after desc->type[0],
ahead of the job stores (a load through a const object passes stores)."""
import os
SCORE = ["fn_8044D6E8"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"),
            encoding="utf-8", newline="").read().replace("\r\n", "\n")
P1 = "                 void *dstPositions, void *dstNormals, R2VertexDesc *desc, s32 numVertices);"
P2 = "                 void *dstPositions, void *dstNormals, R2VertexDesc *desc, s32 numVertices) {"
C1 = P1.replace("R2VertexDesc *desc", "const R2VertexDesc *desc")
C2 = P2.replace("R2VertexDesc *desc", "const R2VertexDesc *desc")
a = _src.index(P2); b = _src.index("\n}\n", a) + 3
FN = _src[a:b]
def F(*pairs, const=False):
    f = FN
    for x, y in pairs:
        assert x in f, x
        f = f.replace(x, y, 1)
    r = [(FN, f)]
    if const:
        r = [(FN, f.replace(P2, C2)), (P1, C1)]
    return r
CS = "        job.componentSize = sizes[desc->type[0]];\n"
G6 = "        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);\n"
REPL = {"const": F(const=True), "cur": F()}
LOOP = """        for (i = 0; i < numVertices; i++) {
            matrix = &matrices[(u8)skin->indices[i]];
            fn_80482458(dstPos, srcPos, matrix);
            fn_80482504(dstNrm, srcNrm, matrix);
            srcPos++;
            dstPos++;
            srcNrm++;
            dstNrm++;
        }
"""
assert LOOP in FN
REPL = {
 "idx_all": F((LOOP, """        for (i = 0; i < numVertices; i++) {
            matrix = &matrices[(u8)skin->indices[i]];
            fn_80482458(&dstPos[i], &srcPos[i], matrix);
            fn_80482504(&dstNrm[i], &srcNrm[i], matrix);
        }
""")),
 "off_first": F(("        s32 i;\n", "        s32 i;\n        u32 off;\n"), (LOOP, """        for (i = 0, off = 0; i < numVertices; i++) {
            matrix = &matrices[(u8)*(u32 *)((u8 *)skin->indices + off)];
            fn_80482458(dstPos, srcPos, matrix);
            fn_80482504(dstNrm, srcNrm, matrix);
            off += 4;
            srcPos++;
            dstPos++;
            srcNrm++;
            dstNrm++;
        }
""")),
}
