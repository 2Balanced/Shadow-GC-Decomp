"""Wave 42, RenderWare/RpSkinGameCube: fn_8044D554 (CPU skinning of positions) written, with the
GQR accesses as short asm statements."""
SCORE = ["fn_8044D554"]
ANCHOR = "/* Instance callback of the skinned atomic pipeline. */\n"
DECLS = """void fn_80450F68(const R2Matrix *matrices, R2Skin *skin, R2SkinBlendJob *job);
void fn_80451254(const R2Matrix *matrices, R2Skin *skin, R2SkinBlendJob *job);
void fn_80451618(const R2Matrix *matrices, R2Skin *skin, R2SkinBlendJob *job);
void fn_80482458(R2V3d *out, const R2V3d *in, const R2Matrix *matrix);

"""
F1 = """/* Skins the positions on the CPU: one weight per vertex here, two to four in the paired-single
 * routines, which read the source through GQR6 (set up for the vertex format) and write floats
 * through GQR5. */
void fn_8044D554(R2Skin *skin, R2Matrix *matrices, void *srcPositions, void *dstPositions,
                 R2VertexDesc *desc, s32 numVertices) {
    R2SkinBlendJob job;
    u8 types[5] = {4, 6, 5, 7, 0};
    u8 sizes[5] = {1, 1, 2, 2, 4};
    u32 savedGqr5;
    register u32 gqr5 = 0x07040000;
    register u32 gqr6 = 0;

    job.dst = dstPositions;
    job.src = srcPositions;
    job.numVertices = numVertices;
    if (desc != NULL) {
        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);
        gqr6 |= gqr6 << 16;
        job.componentSize = sizes[desc->type[0]];
    } else {
        job.componentSize = 4;
    }
    /* The GQRs are special registers C cannot reach. */
    asm {
        mfspr r0, GQR5
        stw r0, savedGqr5
        mtspr GQR5, gqr5
        mtspr GQR6, gqr6
    }
    switch (skin->maxWeights) {
    case 1: {
        R2V3d *dst = dstPositions;
        s32 i;

        for (i = 0; i < numVertices; i++) {
            fn_80482458(&dst[i], &((R2V3d *)skin->positions)[i],
                        &matrices[(u8)skin->indices[i]]);
        }
        break;
    }
    case 2:
        fn_80450F68(matrices, skin, &job);
        break;
    case 3:
        fn_80451254(matrices, skin, &job);
        break;
    case 4:
        fn_80451618(matrices, skin, &job);
        break;
    }
    asm {
        lwz r0, savedGqr5
        mtspr GQR5, r0
    }
    DCFlushRange(dstPositions, (numVertices * job.componentSize * 3 + 31) & ~31);
    fn_80394F2C();
}

"""
REPL = {"v1": [(ANCHOR, DECLS + F1 + ANCHOR)]}
F2 = F1.replace("""    R2SkinBlendJob job;
    u8 types[5] = {4, 6, 5, 7, 0};
    u8 sizes[5] = {1, 1, 2, 2, 4};
    u32 savedGqr5;""", """    R2SkinBlendJob job;
    u32 savedGqr5;""").replace("""    if (desc != NULL) {
        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);""", """    if (desc != NULL) {
        u8 types[5] = {4, 6, 5, 7, 0};
        u8 sizes[5] = {1, 1, 2, 2, 4};

        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);""").replace("(numVertices * job.componentSize * 3 + 31) & ~31", "(numVertices * (job.componentSize * 3) + 31) & ~31")
REPL = {"v2": [(ANCHOR, DECLS + F2 + ANCHOR)]}
ASM1 = """    asm {
        mfspr r0, GQR5
        stw r0, savedGqr5
        mtspr GQR5, gqr5
        mtspr GQR6, gqr6
    }
"""
ASM2 = """    asm {
        lwz r0, savedGqr5
        mtspr GQR5, r0
    }
"""
F3 = F2.replace(ASM1, "").replace(ASM2, "")
F4 = F2.replace(ASM1, """    asm {
        mfspr r3, GQR5
        stw r3, savedGqr5
        mtspr GQR5, gqr5
        mtspr GQR6, gqr6
    }
""").replace(ASM2, """    asm {
        lwz r3, savedGqr5
        mtspr GQR5, r3
    }
""")
F5 = F2.replace("    u32 savedGqr5;\n", "    register u32 savedGqr5;\n").replace(ASM1, """    asm {
        mfspr savedGqr5, GQR5
        mtspr GQR5, gqr5
        mtspr GQR6, gqr6
    }
""").replace(ASM2, """    asm {
        mtspr GQR5, savedGqr5
    }
""")
REPL = {"noasm": [(ANCHOR, DECLS + F3 + ANCHOR)], "r3": [(ANCHOR, DECLS + F4 + ANCHOR)], "regvar": [(ANCHOR, DECLS + F5 + ANCHOR)]}
def mk(decl, a1, a2):
    return F2.replace("    u32 savedGqr5;\n", decl).replace(ASM1, a1).replace(ASM2, a2)
V6 = mk("    volatile u32 savedGqr5;\n    register u32 gqr;\n", """    asm {
        mfspr gqr, GQR5
    }
    savedGqr5 = gqr;
    asm {
        mtspr GQR5, gqr5
        mtspr GQR6, gqr6
    }
""", """    gqr = savedGqr5;
    asm {
        mtspr GQR5, gqr
    }
""")
V7 = mk("    u32 savedGqr5;\n    register u32 gqr;\n", """    asm {
        mfspr gqr, GQR5
    }
    savedGqr5 = gqr;
    asm {
        mtspr GQR5, gqr5
        mtspr GQR6, gqr6
    }
""", """    gqr = savedGqr5;
    asm {
        mtspr GQR5, gqr
    }
""")
REPL = {"vol": [(ANCHOR, DECLS + V6 + ANCHOR)], "plain": [(ANCHOR, DECLS + V7 + ANCHOR)]}
