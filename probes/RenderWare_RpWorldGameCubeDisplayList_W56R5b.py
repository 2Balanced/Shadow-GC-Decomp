"""Wave 56 (R5): fn_8046E594 TEX1 direct block - the vat word through a variable that outlives the
front end's copy propagation (function-scope, inline helpers), looking for a copy the allocator
deletes (which would reschedule the block after allocation, as retail's order suggests)."""
SCORE = ["fn_8046E594"]
OLD = """                fn_8046A270(dst, (const RwTexCoords *)indices[attr], (desc->vatB >> 1) & 7, numIndices, vertexSize,
                            (f32)((1 << (desc->vatB >> 4)) & 0x1F));
                vtxOffset += fn_80466A54(desc, 1);"""
TOP = """    u32 attr;
    u32 vtxOffset;
    u32 type;
"""
REPL = {}
REPL["fvat"] = [(TOP, TOP + "    u32 vat;\n"), (OLD, """                vat = desc->vatB;
                fn_8046A270(dst, (const RwTexCoords *)indices[attr], (vat >> 1) & 7, numIndices, vertexSize,
                            (f32)((1 << (vat >> 4)) & 0x1F));
                vtxOffset += fn_80466A54(desc, 1);""")]
REPL["fvat0"] = [(TOP, "    u32 vat;\n" + TOP), (OLD, """                vat = desc->vatB;
                fn_8046A270(dst, (const RwTexCoords *)indices[attr], (vat >> 1) & 7, numIndices, vertexSize,
                            (f32)((1 << (vat >> 4)) & 0x1F));
                vtxOffset += fn_80466A54(desc, 1);""")]
INL = """static inline void rwTexDirect(u8 *dst, const RwTexCoords *tc, u32 vat, u32 numIndices, u32 vertexSize) {
    fn_8046A270(dst, tc, (vat >> 1) & 7, numIndices, vertexSize, (f32)((1 << (vat >> 4)) & 0x1F));
}
"""
ANCH = "/* Writes a display list for `numIndices` vertices"
REPL["inl"] = [(ANCH, INL + ANCH), (OLD, """                rwTexDirect(dst, (const RwTexCoords *)indices[attr], desc->vatB, numIndices, vertexSize);
                vtxOffset += fn_80466A54(desc, 1);""")]
INL2 = """static inline void rwTexDirect(u8 *dst, const RwTexCoords *tc, u32 fmt, u32 numIndices, u32 vertexSize, u32 frac) {
    fn_8046A270(dst, tc, fmt, numIndices, vertexSize, (f32)((1 << frac) & 0x1F));
}
"""
REPL["inl2"] = [(ANCH, INL2 + ANCH), (OLD, """                rwTexDirect(dst, (const RwTexCoords *)indices[attr], (desc->vatB >> 1) & 7, numIndices, vertexSize, desc->vatB >> 4);
                vtxOffset += fn_80466A54(desc, 1);""")]
INL3 = """static inline f32 rwFrac(u32 frac) {
    return (f32)((1 << frac) & 0x1F);
}
"""
REPL["inl3"] = [(ANCH, INL3 + ANCH), (OLD, """                fn_8046A270(dst, (const RwTexCoords *)indices[attr], (desc->vatB >> 1) & 7, numIndices, vertexSize,
                            rwFrac(desc->vatB >> 4));
                vtxOffset += fn_80466A54(desc, 1);""")]
INL4 = """static inline f32 rwFrac(u32 vat, u32 shift) {
    return (f32)((1 << (vat >> shift)) & 0x1F);
}
"""
REPL["inl4"] = [(ANCH, INL4 + ANCH), (OLD, """                fn_8046A270(dst, (const RwTexCoords *)indices[attr], (desc->vatB >> 1) & 7, numIndices, vertexSize,
                            rwFrac(desc->vatB, 4));
                vtxOffset += fn_80466A54(desc, 1);""")]
