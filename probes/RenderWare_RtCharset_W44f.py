# Wave 44: the quad builder (fn_8047832C): retail multiplies numVertices + 1, + 2, + 3 by the
# vertex size separately (mulli) where GC/2.7 shares one product; spellings of those three vertices.
import os
SCORE = ["fn_8047832C"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RtCharset.c"), encoding="utf-8").read()
def blk(k):
    return "".join("        vertices[numVertices + %d].%s;\n" % (k, f) for f in ("z = z", "emissiveColor.red = 255", "emissiveColor.green = 255", "emissiveColor.blue = 255", "emissiveColor.alpha = 255"))
OLD = blk(1) + blk(2) + blk(3)
assert OLD in _src
def per(fmt_decl, ref):
    out = ""
    for k in (1, 2, 3):
        out += "        {\n" + fmt_decl.replace("@", str(k)) + "".join("            %s%s;\n" % (ref.replace("@", str(k)), f) for f in ("z = z", "emissiveColor.red = 255", "emissiveColor.green = 255", "emissiveColor.blue = 255", "emissiveColor.alpha = 255")) + "        }\n"
    return out
REPL = {
 "ptr": [(OLD, per("            RwIm2DVertex *v = &vertices[numVertices + @];\n\n", "v->"))],
 "idx": [(OLD, per("            s32 n = numVertices + @;\n\n", "vertices[n]."))],
 "idxu": [(OLD, per("            u32 n = numVertices + @;\n\n", "vertices[n]."))],
 "idxs16": [(OLD, per("            s16 n = numVertices + @;\n\n", "vertices[n]."))],
 "idxu16": [(OLD, per("            u16 n = numVertices + @;\n\n", "vertices[n]."))],
 "bytes": [(OLD, per("            RwIm2DVertex *v = (RwIm2DVertex *)((u8 *)vertices + (numVertices + @) * sizeof(RwIm2DVertex));\n\n", "v->"))],
 "padd": [(OLD, per("            RwIm2DVertex *v = vertices + (numVertices + @);\n\n", "v->"))],
 "cast": [(OLD, OLD.replace("vertices[numVertices + ", "vertices[(u32)numVertices + "))],
 "vol": [(OLD, per("            volatile s32 n = numVertices + @;\n\n", "vertices[n]."))],
}
