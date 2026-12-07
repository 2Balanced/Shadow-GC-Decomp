"""Wave 53 (R5): fn_8046E594 - local declaration orders (retail colours the vertex offset first)."""
import itertools
SCORE = ["fn_8046E594"]
D = "    u32 attr;\n    u32 vtxOffset;\n    u32 type;\n\n    fn_8046E3E0("
L = {"a": "    u32 attr;\n", "v": "    u32 vtxOffset;\n", "t": "    u32 type;\n"}
REPL = {}
for p in itertools.permutations("avt"):
    REPL["".join(p)] = [(D, "".join(L[c] for c in p) + "\n    fn_8046E3E0(")]
