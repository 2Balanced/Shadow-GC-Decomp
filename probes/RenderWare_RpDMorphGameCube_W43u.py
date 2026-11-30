"""Wave 43, RenderWare/RpDMorphGameCube: fn_80444E7C, one loop counter for every section again
(on top of W43t's f)."""
SCORE = ["fn_80444E7C"]
P = """        u32 componentSize;
        u8 *source;
        s32 first;
        u32 i;
"""
N = """        u32 scale;
        u8 *source;
        s32 first;
        u32 i;
"""
REPL = {
 "fn_i": [(P, P.replace("        u32 i;\n", "")), (N, N.replace("        u32 i;\n", ""))],
 "p_only": [(P, P.replace("        u32 i;\n", ""))],
 "n_only": [(N, N.replace("        u32 i;\n", ""))],
}
