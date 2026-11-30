"""Wave 43 (w5): fn_8049D934: counter types (int, not long) with scoped pragmas."""
import itertools
SCORE = ["fn_8049D934"]
SIG = "u32 fn_8049D934(RxPipeline *pipeline) {"
OLD = """u32 fn_8049D934(RxPipeline *pipeline) {
    RxNodeDefinition *nodeDef;
    u32 numNodes;
    RxPipelineNode *node;
    u32 j;
    u32 numClusters;
    u32 k;
"""
TYPES = {"L": "u32", "U": "unsigned int", "I": "int"}
REPL = {}
for tj, tn, tk, tc in itertools.product("LUI", "LU", "LUI", "LU"):
    if (tj, tn, tk, tc) == ("L", "L", "L", "L"):
        continue
    new = ("u32 fn_8049D934(RxPipeline *pipeline) {\n    RxNodeDefinition *nodeDef;\n    %s numNodes;\n"
           "    RxPipelineNode *node;\n    %s j;\n    %s numClusters;\n    %s k;\n") % (TYPES[tn], TYPES[tj], TYPES[tc], TYPES[tk])
    REPL["t%s%s%s%s" % (tj, tn, tk, tc)] = [(OLD, new)]
