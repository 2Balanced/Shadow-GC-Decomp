"""Wave 56 (R5): fn_8046E594 TEX1 direct block only - retail computes the format (rlwinm r5) right
after the scale's srwi, holds the vat word in r4, and (like TEX0) stores 0x43300000 before li r3,1,
which looks like a block rescheduled after allocation (a copy deleted).  Variants put the format
or the scale in a local before the call."""
SCORE = ["fn_8046E594"]
OLD = """                fn_8046A270(dst, (const RwTexCoords *)indices[attr], (desc->vatB >> 1) & 7, numIndices, vertexSize,
                            (f32)((1 << (desc->vatB >> 4)) & 0x1F));
                vtxOffset += fn_80466A54(desc, 1);"""
def V(new):
    return [(OLD, new)]
REPL = {}
REPL["base"] = V(OLD)
REPL["fmt"] = V("""                u32 format = (desc->vatB >> 1) & 7;
                fn_8046A270(dst, (const RwTexCoords *)indices[attr], format, numIndices, vertexSize,
                            (f32)((1 << (desc->vatB >> 4)) & 0x1F));
                vtxOffset += fn_80466A54(desc, 1);""")
REPL["scl"] = V("""                f32 scale = (f32)((1 << (desc->vatB >> 4)) & 0x1F);
                fn_8046A270(dst, (const RwTexCoords *)indices[attr], (desc->vatB >> 1) & 7, numIndices, vertexSize,
                            scale);
                vtxOffset += fn_80466A54(desc, 1);""")
REPL["both"] = V("""                u32 format = (desc->vatB >> 1) & 7;
                f32 scale = (f32)((1 << (desc->vatB >> 4)) & 0x1F);
                fn_8046A270(dst, (const RwTexCoords *)indices[attr], format, numIndices, vertexSize, scale);
                vtxOffset += fn_80466A54(desc, 1);""")
REPL["both2"] = V("""                f32 scale = (f32)((1 << (desc->vatB >> 4)) & 0x1F);
                u32 format = (desc->vatB >> 1) & 7;
                fn_8046A270(dst, (const RwTexCoords *)indices[attr], format, numIndices, vertexSize, scale);
                vtxOffset += fn_80466A54(desc, 1);""")
REPL["vat"] = V("""                u32 vat = desc->vatB;
                fn_8046A270(dst, (const RwTexCoords *)indices[attr], (vat >> 1) & 7, numIndices, vertexSize,
                            (f32)((1 << (vat >> 4)) & 0x1F));
                vtxOffset += fn_80466A54(desc, 1);""")
REPL["sint"] = V("""                s32 s = (1 << (desc->vatB >> 4)) & 0x1F;
                fn_8046A270(dst, (const RwTexCoords *)indices[attr], (desc->vatB >> 1) & 7, numIndices, vertexSize,
                            (f32)s);
                vtxOffset += fn_80466A54(desc, 1);""")
REPL["fmtsint"] = V("""                u32 format = (desc->vatB >> 1) & 7;
                s32 s = (1 << (desc->vatB >> 4)) & 0x1F;
                fn_8046A270(dst, (const RwTexCoords *)indices[attr], format, numIndices, vertexSize, (f32)s);
                vtxOffset += fn_80466A54(desc, 1);""")
REPL["sintfmt"] = V("""                s32 s = (1 << (desc->vatB >> 4)) & 0x1F;
                u32 format = (desc->vatB >> 1) & 7;
                fn_8046A270(dst, (const RwTexCoords *)indices[attr], format, numIndices, vertexSize, (f32)s);
                vtxOffset += fn_80466A54(desc, 1);""")
REPL["tc"] = V("""                const RwTexCoords *tc = (const RwTexCoords *)indices[attr];
                fn_8046A270(dst, tc, (desc->vatB >> 1) & 7, numIndices, vertexSize,
                            (f32)((1 << (desc->vatB >> 4)) & 0x1F));
                vtxOffset += fn_80466A54(desc, 1);""")
