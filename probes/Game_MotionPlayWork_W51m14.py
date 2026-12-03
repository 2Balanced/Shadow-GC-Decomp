"""Wave 51 (M1): fn_8041DBD4 = blk1 (identity through a declared local) + StackTop() x2 (+2 @-numbers)
with per-loop variables (each split web of a shared variable costs an @-number)."""
import re, itertools
CUR = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
a = CUR.index('extern "C" void fn_8041DBD4('); b = CUR.index(chr(10) + "}" + chr(10), a) + 3
D = CUR[a:b].replace("UnitM(0);", "{ Mtx34f *um = TopMatrix(); fn_8040B6F8(um); }")
def ren(text, pairs):
    for x, y in pairs:
        text = re.sub(r"\b%s\b" % x, y, text)
    return text
I0 = D.index("    for (i = 0; i < list->m_count; i++) {"); I1 = D.index("    fn_8040C204(lbl_805F13A8);", I0)
J0 = D.index("        for (i = 0, again = 0;"); J1 = D.index("        for (m = 0;", J0)
M0 = J1; M1 = D.index("    } while (again);", M0)
OPTS = {"c": ((I0, I1), ("i", "c")), "ii": ((I0, I1), ("index", "ii")), "ji": ((J0, J1), ("index", "ji")), "mi": ((M0, M1), ("index", "mi"))}
DECL = "    int i;\n"
REPL = {}
keys = list(OPTS)
for r in range(0, len(keys) + 1):
    for combo in itertools.combinations(keys, r):
        regs = sorted([(OPTS[k][0], OPTS[k][1]) for k in combo], key=lambda t: -t[0][0])
        f = D
        for (x, y), pair in regs:
            f = f[:x] + ren(f[x:y], [pair]) + f[y:]
        f = f.replace(DECL, DECL + "".join("    int %s;\n" % OPTS[k][1][1] for k in combo), 1)
        REPL["v_" + "_".join(combo) if combo else "v_none"] = [(CUR[a:b], f)]
SCORE = ["fn_8041DBD4"]
