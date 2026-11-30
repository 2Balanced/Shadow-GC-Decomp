"""Wave 46 (a1): fn_80464814 as two blocks, declaration placement (function top or block) and order."""
import os, random

_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpInterpolatorGameCube.c"),
            encoding="utf-8", newline="").read().replace("\r\n", "\n")
_a = _src.index("void fn_80464814(")
_e = _src.index("\n}\n", _a) + 3
REGION = _src[_a:_e]
D = {"start": "RpMorphTarget *start;", "end": "RpMorphTarget *end;", "scale": "f32 scale;",
     "size": "u32 size;", "extra": "u32 extra;", "out": "void *out;", "desc": "RxGCVertexDesc *desc;",
     "gqr": "register u32 gqr;"}
B1 = '''        out = header->arrays[0].data;
        scale = interpolator->recipTime * interpolator->position;
        desc = *(RxGCVertexDesc **)((u8 *)geometry + lbl_805F1520);
        gqr = 0;
        if (desc != NULL) {
            gqr = lbl_805EDDE0[desc->type[0]] | (desc->size[0] << 8);
            size = lbl_805EDDE8[desc->type[0]];
        } else {
            size = 4;
        }
        asm { mtspr 918, gqr }
        fn_804649C0(out, start->verts, end->verts, &scale, geometry->numVertices, 4, size, 0);
        DCFlushRange(header->arrays[0].data, geometry->numVertices * (size * 3));
'''
B2 = '''        out = header->arrays[1].data;
        desc = *(RxGCVertexDesc **)((u8 *)geometry + lbl_805F1520);
        gqr = 0;
        if (desc != NULL) {
            u8 scales[5] = { 0, 6, 0, 14, 0 };
            u8 sizes[5] = { 1, 1, 2, 2, 4 };
            u8 types[5] = { 4, 6, 5, 7, 0 };
            size = sizes[desc->type[1]];
            extra = (size * 6) & -(desc->size[1] != 0);
            gqr = types[desc->type[1]] | (scales[desc->type[1]] << 8);
        } else {
            size = 4;
            extra = 0;
        }
        asm { mtspr 918, gqr }
        fn_804649C0(out, start->normals, end->normals, &scale, geometry->numVertices, 4, size, extra);
        DCFlushRange(header->arrays[1].data, geometry->numVertices * (extra + size * 3));
'''
def make(top, b1, b2):
    s = "void fn_80464814(RpGeometry *geometry, RxGCInstanceHeader *header, RpInterpolator *interpolator) {\n"
    s += "".join("    %s\n" % D[k] for k in top) + "\n"
    s += "    start = &geometry->morphTarget[interpolator->startMorphTarget];\n"
    s += "    end = &geometry->morphTarget[interpolator->endMorphTarget];\n"
    s += "    {\n" + "".join("        %s\n" % D[k] for k in b1) + "\n" + B1 + "    }\n"
    s += "    if (geometry->flags & rpGEOMETRYNORMALS) {\n" + "".join("        %s\n" % D[k] for k in b2) + "\n" + B2 + "    }\n"
    s += "    GXInvalidateVtxCache();\n}\n"
    return s
rnd = random.Random(46)
alts = []
seen = set()
for n in range(600):
    blockvars = ["size", "out", "desc", "gqr", "extra"]
    top = ["start", "end", "scale"]
    b1 = []; b2 = []
    for v in blockvars:
        if rnd.random() < 0.4:
            top.append(v)
        else:
            if v != "extra": b1.append(v)
            b2.append(v)
    rnd.shuffle(top); rnd.shuffle(b1); rnd.shuffle(b2)
    k = (tuple(top), tuple(b1), tuple(b2))
    if k in seen: continue
    seen.add(k)
    alts.append(make(top, b1, b2))
ALTS = {"region": (REGION, alts)}
