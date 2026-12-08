"""Wave 58 (R1): fn_80444E7C matches (0 rows, .sdata2 @154 @155 @159 @160 @161 @394 @396 as retail);
the measured alternatives to the committed form, each one change back toward the wave 57 form or
another plausible spelling. Run with
python tools/pprobe.py -u RenderWare/RpDMorphGameCube -p RenderWare_RpDMorphGameCube_W58R1
(rows of fn_80444E7C; the @N numbers were read from each variant's object with powerpc-eabi-nm)."""
SCORE = ["fn_80444E7C"]
_EARLY = "    if (data == NULL) {\n        return object;\n"
_END = "    fn_80394F2C();\n    return object;\n}\n"
_POS = "        componentSize = VERTEX_DESC(geometry) != NULL ? DMorphPositionsFormat(VERTEX_DESC(geometry), &gqr) : 4;\n"
_PB = "    if (targetFlags & 2) {\n        u32 componentSize;\n"
_FLAGS = ("    i = 0;\n    while (i < data->m_numTargets) {\n        targetFlags |= data->m_targets[i].m_flags;\n"
          "        i++;\n    }\n")
_GQR = "#define SetGQR6(v) { register u32 gq_ = (v); asm { mtspr GQR6, gq_ } }\n"
_DECL = "    s32 first;\n    u8 *source;\n"
_PFIRST = "        first = 1;\n        source = data->m_sources[index];\n"
_NDECL = "        u32 componentSize;\n        u32 scale;\n\n"
REPL = {
    "committed": [],
    # the early exit returns the atomic (the same pointer): also 0 rows and retail's numbers
    "early_return_atomic": [(_EARLY, "    if (data == NULL) {\n        return atomic;\n")],
    # the end returns the atomic: the parameter dies at the cast, the flags loop's counter loses
    # the neighbour it needs (28 rows)
    "end_return_atomic": [(_END, _END.replace("return object;", "return atomic;"))],
    # the positions' size in an if/else like the normals' (21 rows; the same numbers)
    "pos_ifelse": [(_POS, "        if (VERTEX_DESC(geometry) != NULL) {\n"
                          "            componentSize = DMorphPositionsFormat(VERTEX_DESC(geometry), &gqr);\n"
                          "        } else {\n            componentSize = 4;\n        }\n")],
    # the descriptor read once into a local: 0 rows, but @391 @393 (3 short of retail's count)
    "desc_local": [(_PB, _PB + "        const R1VertexDesc *desc = VERTEX_DESC(geometry);\n"),
                   (_POS, "        componentSize = desc != NULL ? DMorphPositionsFormat(desc, &gqr) : 4;\n")],
    # the flags loop as a for loop: 0 rows, but @395 @397 (one more front-end number)
    "flags_for": [(_FLAGS, "    for (i = 0; i < data->m_numTargets; i++) {\n"
                           "        targetFlags |= data->m_targets[i].m_flags;\n    }\n")],
    # SetGQR6 as the inline function RpInterpolatorGameCube.c has: 0 rows, but @157 @158 @162-@164
    # @401 @403 (3 for the definition, 2 for each of the two expansions)
    "setgqr6_inline": [(_GQR, "static inline void SetGQR6(register u32 value) {\n    asm { mtspr GQR6, value }\n}\n")],
    # source declared before first (7 rows)
    "decl_source_first": [(_DECL, "    u8 *source;\n    s32 first;\n")],
    # the positions' source loaded before the flag is set (7 rows)
    "pos_source_first": [(_PFIRST, "        source = data->m_sources[index];\n        first = 1;\n")],
    # the normals' scale at function scope (26 rows)
    "scale_function_scope": [(_NDECL, "        u32 componentSize;\n\n"),
                             ("    u32 gqr;\n", "    u32 gqr;\n    u32 scale;\n")],
}
