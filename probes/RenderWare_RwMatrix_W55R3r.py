"""Wave 55 (R3): fn_8047E990's head: the normal-error measure's declaration and statement
orders (it is inlined there and must stay matched out of line)."""
import itertools
SCORE = ["fn_8047E990", "fn_8047E7A8"]
OLD = """    f32 rightError;
    f32 upError;
    f32 atError;

    rightError = R5LengthSq(&matrix->right) - 1.0f;
    upError = R5LengthSq(&matrix->up) - 1.0f;
    atError = R5LengthSq(&matrix->at) - 1.0f;
    return rightError * rightError + upError * upError + atError * atError;
"""
N = ["right", "up", "at"]
REPL = {}
for d in itertools.permutations(range(3)):
    for s in itertools.permutations(range(3)):
        if d == (0, 1, 2) and s == (0, 1, 2):
            continue
        txt = "".join("    f32 %sError;\n" % N[i] for i in d) + "\n"
        txt += "".join("    %sError = R5LengthSq(&matrix->%s) - 1.0f;\n" % (N[i], N[i]) for i in s)
        txt += "    return rightError * rightError + upError * upError + atError * atError;\n"
        REPL["d%d%d%d_s%d%d%d" % (d + s)] = [(OLD, txt)]
