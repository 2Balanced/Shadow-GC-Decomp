"""Wave 53 (R5): fn_80465ED4 - scoped pragmas x the copy loop's declaration shapes."""
import itertools
SCORE = ["fn_80465ED4"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("u32 *fn_80465ED4(")
b = src.index("\n}\n", a) + 3
F = src[a:b]
L = """        u32 j;
        u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
        u8 *source = *(u8 **)(inputs + i * 0x18);
        u8 *dest = (u8 *)result[i * 2];
"""
shapes = {
 "base": L,
 "sizefirst": """        u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
        u32 j;
        u8 *source = *(u8 **)(inputs + i * 0x18);
        u8 *dest = (u8 *)result[i * 2];
""",
 "sizelast": """        u32 j;
        u8 *source = *(u8 **)(inputs + i * 0x18);
        u8 *dest = (u8 *)result[i * 2];
        u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
""",
 "sizeasg": """        u32 j;
        u32 size;
        u8 *source = *(u8 **)(inputs + i * 0x18);
        u8 *dest = (u8 *)result[i * 2];
        size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
""",
 "sizetop": None,
}
PR = [None, "opt_propagation", "opt_dead_assignments", "opt_lifetimes", "opt_common_subs", "opt_loop_invariants", "opt_strength_reduction"]
REPL = {}
for sk, pr in itertools.product(shapes, PR):
    f = F
    if sk == "sizetop":
        f = f.replace("    u32 *result;\n", "    u32 *result;\n    u32 size;\n", 1)
        f = f.replace("        u32 size = rwElementSize", "        size = rwElementSize")
    else:
        f = f.replace(L, shapes[sk])
    if pr:
        f = "#pragma %s off\n" % pr + f + "#pragma %s reset\n" % pr
    REPL["%s_%s" % (sk, pr)] = [(F, f)]
