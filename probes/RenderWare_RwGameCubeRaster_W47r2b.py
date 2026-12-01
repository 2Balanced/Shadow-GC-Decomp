"""Wave 47 (r2): fn_804959C0's 16-bit case: the function-scope declarations' order."""
import itertools
SCORE = ["fn_804959C0"]
OLD = "    RwInt32 tile;\n    RwInt32 dstRow;\n    u8 *line;\n"
D = {"k": "    RwInt32 tile;\n", "d": "    RwInt32 dstRow;\n", "l": "    u8 *line;\n"}
REPL = {"".join(p): [(OLD, "".join(D[c] for c in p))] for p in itertools.permutations("kdl")}
