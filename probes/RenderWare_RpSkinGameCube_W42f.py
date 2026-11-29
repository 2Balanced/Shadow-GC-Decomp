"""Wave 42, RenderWare/RpSkinGameCube: fn_8044D6E8 (CPU skinning of positions and normals)."""
SCORE = ["fn_8044D6E8"]
ANCHOR = "/* Instance callback of the skinned atomic pipeline. */\n"
DECLS = """void fn_80451080(const R2Matrix *matrices, R2Skin *skin, R2SkinBlendJob *job);
void fn_804513C4(const R2Matrix *matrices, R2Skin *skin, R2SkinBlendJob *job);
void fn_804517C8(const R2Matrix *matrices, R2Skin *skin, R2SkinBlendJob *job);
void fn_80482504(R2V3d *out, const R2V3d *in, const R2Matrix *matrix);

"""
F1 = """/* As fn_8044D554, with the normals: their format goes to GQR7, with the scale their type implies. */
void fn_8044D6E8(R2Skin *skin, R2Matrix *matrices, void *srcPositions, void *srcNormals,
                 void *dstPositions, void *dstNormals, R2VertexDesc *desc, s32 numVertices) {
    R2SkinBlendJob job;
    volatile u32 savedGqr5;
    register u32 gqr;
    register u32 gqr5 = 0x07040000;
    register u32 gqr6 = 0;
    register u32 gqr7 = 0;

    job.dst = dstPositions;
    job.unk04 = (u32)dstNormals;
    job.src = srcPositions;
    job.unk0C = (u32)srcNormals;
    job.numVertices = numVertices;
    if (desc != NULL) {
        u8 types[5] = {4, 6, 5, 7, 0};
        u8 sizes[5] = {1, 1, 2, 2, 4};
        u8 normalFrac[5] = {0, 6, 0, 14, 0};

        job.componentSize = sizes[desc->type[0]];
        job.unk14 = sizes[desc->type[1]];
        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);
        gqr7 = types[desc->type[1]] | (normalFrac[desc->type[1]] << 8);
        gqr6 |= gqr6 << 16;
        gqr7 |= gqr7 << 16;
        job.unk18 = desc->frac[1] != 0 ? job.unk14 * 6 : 0;
    } else {
        job.componentSize = 4;
        job.unk14 = 4;
        job.unk18 = 0;
    }
    /* The GQRs are special registers C cannot reach. */
    asm {
        mfspr gqr, GQR5
    }
    savedGqr5 = gqr;
    asm {
        mtspr GQR5, gqr5
        mtspr GQR6, gqr6
        mtspr GQR7, gqr7
    }
    switch (skin->maxWeights) {
    case 1: {
        R2V3d *srcPos = srcPositions;
        R2V3d *dstPos = dstPositions;
        R2V3d *srcNrm = srcNormals;
        R2V3d *dstNrm = dstNormals;
        s32 i;

        for (i = 0; i < numVertices; i++) {
            const R2Matrix *matrix = &matrices[(u8)skin->indices[i]];

            fn_80482458(dstPos, srcPos, matrix);
            fn_80482504(dstNrm, srcNrm, matrix);
            srcPos++;
            dstPos++;
            srcNrm++;
            dstNrm++;
        }
        break;
    }
    case 2:
        fn_80451080(matrices, skin, &job);
        break;
    case 3:
        fn_804513C4(matrices, skin, &job);
        break;
    case 4:
        fn_804517C8(matrices, skin, &job);
        break;
    }
    gqr = savedGqr5;
    asm {
        mtspr GQR5, gqr
    }
    DCFlushRange(dstPositions, ((numVertices * (job.componentSize * 3) + 31) & ~31) +
                                   numVertices * (job.unk18 + job.unk14 * 3));
    fn_80394F2C();
}

"""
REPL = {"v1": [(ANCHOR, DECLS + F1 + ANCHOR)]}
import itertools
LOOP_OLD = F1[F1.index("    case 1: {"):F1.index("    case 2:")]
def loop(order, inl):
    D = {"srcPos": "        R2V3d *srcPos = srcPositions;\n", "dstPos": "        R2V3d *dstPos = dstPositions;\n",
         "srcNrm": "        R2V3d *srcNrm = srcNormals;\n", "dstNrm": "        R2V3d *dstNrm = dstNormals;\n",
         "matrix": "        const R2Matrix *matrix;\n", "i": "        s32 i;\n"}
    body = "    case 1: {\n" + "".join(D[o] for o in order) + "\n        for (i = 0; i < numVertices; i++) {\n"
    if inl:
        body += "            fn_80482458(dstPos, srcPos, matrix = &matrices[(u8)skin->indices[i]]);\n"
    else:
        body += "            matrix = &matrices[(u8)skin->indices[i]];\n            fn_80482458(dstPos, srcPos, matrix);\n"
    body += """            fn_80482504(dstNrm, srcNrm, matrix);
            srcPos++;
            dstPos++;
            srcNrm++;
            dstNrm++;
        }
        break;
    }
"""
    return body
REPL = {}
orders = [("dstPos", "srcPos", "srcNrm", "dstNrm", "matrix", "i"), ("srcPos", "dstPos", "srcNrm", "dstNrm", "matrix", "i"),
          ("i", "matrix", "dstNrm", "srcNrm", "srcPos", "dstPos"), ("dstPos", "srcPos", "matrix", "srcNrm", "dstNrm", "i"),
          ("dstPos", "srcPos", "srcNrm", "dstNrm", "i", "matrix")]
for n, o in enumerate(orders):
    for inl in (0, 1):
        REPL["o%d_%d" % (n, inl)] = [(ANCHOR, DECLS + F1.replace(LOOP_OLD, loop(o, inl)) + ANCHOR)]
REPL = {}
for o in itertools.permutations(["srcPos", "dstPos", "srcNrm", "dstNrm"]):
    for tail in (("matrix", "i"), ("i", "matrix")):
        for head in (0, 1):
            order = (tail + o) if head else (o + tail)
            REPL["p_" + "-".join(order)] = [(ANCHOR, DECLS + F1.replace(LOOP_OLD, loop(order, 0)) + ANCHOR)]
