"""Wave 58 (R2): @N cost of single code-identical spellings on the W58R2j 'sdnvt' source without
fn_8046D8C8 (build/t/m0_nod8.c, @579; retail @566): early returns, initialisers, declarations.
Results: cpnoelse @574 (-5), f32ret/f32cast @578, daret @578, e3ret @578 (-1 each); dainit, e3init,
dadst, e5dst, emitn change nothing; e5vo changes fn_8046E594 (2 rows).
"""
SCORE = ["fn_8046DA24", "fn_8046E3E0", "fn_8046E594"]
src = open("build/t/m0_nod8.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
orig = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
def V(*pairs):
    s = src
    for a, b in pairs:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    return [(orig, s)]
REPL = {
    "base": [(orig, src)],
    "f32ret": V(("    f32 f = v;\n    return f;\n", "    return v;\n")),
    "f32cast": V(("    f32 f = v;\n    return f;\n", "    return (f32)v;\n")),
    # DA24: split path returns early
    "daret": V(("""        if (run != 0) {
            COPY_STRIP();
        }
    } else {
        void *dst = out;
""", """        if (run != 0) {
            COPY_STRIP();
        }
        return;
    }
    {
        void *dst = out;
"""),),
    # E3E0: split path returns early
    "e3ret": V(("""        if (run != 0) {
            WRITE_STRIP();
        }
    } else {
        out[0] = command;
        *(u16 *)(out + 1) = numIndices;
    }
""", """        if (run != 0) {
            WRITE_STRIP();
        }
        return;
    }
    out[0] = command;
    *(u16 *)(out + 1) = numIndices;
"""),),
    # copy inline: no else
    "cpnoelse": V(("""            dst = (u8 *)dst + vertexSize;
        }
    } else if (indexType == 3) {
        u32 k;

        for (k = 0; k < n; k++) {
            *(u16 *)dst = *src;""", """            dst = (u8 *)dst + vertexSize;
        }
        return;
    }
    if (indexType == 3) {
        u32 k;

        for (k = 0; k < n; k++) {
            *(u16 *)dst = *src;"""),),
    # DA24 initialisers as statements
    "dainit": V(("""    u32 numStrips = 0;
    u32 numVertices = 0;
    u32 run = 0;
    u32 i;

    if (split) {
        for (i = 0; i < numIndices - 2; i++) {
            if (stripIndices[0]""", """    u32 numStrips;
    u32 numVertices;
    u32 run;
    u32 i;

    numStrips = 0;
    numVertices = 0;
    run = 0;
    if (split) {
        for (i = 0; i < numIndices - 2; i++) {
            if (stripIndices[0]"""),),
    "e3init": V(("""    u32 numStrips = 0;
    u32 i;
    u32 numVertices = 0;
    u32 run = 0;
""", """    u32 numStrips;
    u32 i;
    u32 numVertices;
    u32 run;

    numStrips = 0;
    numVertices = 0;
    run = 0;
"""),),
    # DA24 no-split pointer declared at the top
    "dadst": V(("""    u32 run = 0;
    u32 i;

    if (split) {
        for (i = 0; i < numIndices - 2; i++) {
            if (stripIndices[0]""", """    u32 run = 0;
    u32 i;
    void *dst;

    if (split) {
        for (i = 0; i < numIndices - 2; i++) {
            if (stripIndices[0]"""), ("        void *dst = out;\n\n", "        dst = out;\n")),
    # E594's destination declared at the top
    "e5dst": V(("    u32 format;\n\n    fn_8046E3E0(", "    u32 format;\n    u8 *dst;\n\n    fn_8046E3E0("),
               ("        u8 *dst = (u8 *)list->data + vtxOffset;\n\n", "        dst = (u8 *)list->data + vtxOffset;\n")),
    # E594 loop: vtxOffset set before the loop
    "e5vo": V(("    for (attr = GX_VA_PNMTXIDX, vtxOffset = 3; attr < GX_VA_TEX7 + 1; attr++) {", "    vtxOffset = 3;\n    for (attr = GX_VA_PNMTXIDX; attr < GX_VA_TEX7 + 1; attr++) {")),
    # the strip copy: run + 2 summed once
    "emitn": V(("COPY_STRIP();                   numVertices += run + 2;", "COPY_STRIP();                   numVertices += 2 + run;")),
}
