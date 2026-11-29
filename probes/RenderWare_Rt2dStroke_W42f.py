# Wave 42: Rt2dPathStroke (fn_80476CF8): the order of the outer and inner widths and the float
# declaration orders (retail gives the inner width the inset's register, f30).
import itertools
src = open("src/RenderWare/Rt2dStroke.c", encoding="utf-8").read().replace("\r\n", "\n")
OLD_DECL = """        f32 outer;
        f32 inner;
        RwIm3DVertex *vertex;
        s32 count;
        f32 inset;
        f32 scale;
        Rt2dPathNode *node;
        s32 i;
        const Rt2dPath *flat;
        s32 numVertex;
        f32 z;
        RwMatrix *ltm;
        f32 halfwidth;
"""
INTS = """        RwIm3DVertex *vertex;
        s32 count;
        Rt2dPathNode *node;
        s32 i;
        const Rt2dPath *flat;
        s32 numVertex;
        RwMatrix *ltm;
"""
OLD_STMT = """        outer = halfwidth + inset;
        inner = halfwidth - inset;
"""
SWAP = """        inner = halfwidth - inset;
        outer = halfwidth + inset;
"""
FL = {"o": "outer", "n": "inner", "i": "inset", "s": "scale", "z": "z", "h": "halfwidth"}
REPL = {}
for perm in itertools.permutations("onishz"):
    fdecl = "".join("        f32 %s;\n" % FL[k] for k in perm)
    for sk, stmt in (("a", OLD_STMT), ("b", SWAP)):
        REPL["%s_%s" % (sk, "".join(perm))] = [(OLD_DECL, fdecl + INTS), (OLD_STMT, stmt)]
SCORE = ["fn_80476CF8"]
