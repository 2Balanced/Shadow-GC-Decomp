A = """    for (i = 0; i < 0x44; i++) {
        w->stm[i] = NULL;
    }"""
SCORE = ["fn_803F1AF0"]
NL = chr(10)
B = """    n = 0x44;
    for (i = 0; i < n; i++) {
        w->stm[i] = NULL;
    }"""
D0 = """    void *mps;
    s32 i;
"""


def D(*names):
    return "".join("    " + x + ";" + NL for x in names)


REPL = {
    "n1": [(A, B), (D0, D("void *mps", "s32 n", "s32 i"))],
    "n2": [(A, B), (D0, D("void *mps", "s32 i", "s32 n"))],
    "n3": [(A, B), (D0, D("s32 n", "void *mps", "s32 i"))],
    "n4": [(A, B), (D0, D("s32 i", "s32 n", "void *mps"))],
    "n5": [(A, B), (D0, D("s32 n", "s32 i", "void *mps"))],
    "n6": [(A, B), (D0, D("s32 i", "void *mps", "s32 n"))],
    "n7": [(A, B.replace("for (i = 0;", "for (i = 0, n = 0x44;").replace("    n = 0x44;" + NL, "")), (D0, D("void *mps", "s32 i", "s32 n"))],
}
