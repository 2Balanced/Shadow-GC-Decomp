# Wave 44: the leaf colour (fn_8048DAC8) and its two inlined copies in fn_8048F1E4: the
# declaration order of its locals (the copies' float and scratch registers), the reciprocal
# initialised or assigned.
import itertools
SCORE = ["fn_8048DAC8", "fn_8048F1E4"]
OLD = "    RwRGBAReal c;\n    f32 recip = 1.0f / leaf->weight;\n    s32 r, g, b, a;\n\n"
D = {"c": "    RwRGBAReal c;\n", "p": "    f32 recip;\n", "r": "    s32 r;\n", "g": "    s32 g;\n", "b": "    s32 b;\n", "a": "    s32 a;\n"}
REPL = {}
import random
rng = random.Random(7)
perms = list(itertools.permutations("cprgba"))
rng.shuffle(perms)
for o in perms[:360]:
    REPL["".join(o)] = [(OLD, "".join(D[k] for k in o) + "\n    recip = 1.0f / leaf->weight;\n")]
