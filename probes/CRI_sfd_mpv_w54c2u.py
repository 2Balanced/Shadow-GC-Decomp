SCORE = ["fn_803F6A70"]
_T = open("src/CRI/sfd_mpv.c").read()
_a = _T.index("s32 fn_803F6A70(SfdMpvHn *hn, SfdSj *sj) {")
_b = _T.index("\n}\n", _a) + 3
FO = _T[_a:_b]
def mk(decl_after, use2, extra=None):
    f = FO.replace("    s32 a;\n    s32 b;\n", "    s32 a;\n    s32 b;\n" + decl_after) if decl_after else FO
    if use2:
        f = f.replace("""        if (hn->x000[3] != &lbl_80518560) {
            a = 0;
            b = 44100;
        } else if (fn_803F05D0(hn, &a, &b) == 0) {""", """        if (hn->x000[3] != &lbl_80518560) {
            a2 = 0;
            b2 = 44100;
        } else if (fn_803F05D0(hn, &a2, &b2) == 0) {""").replace("hn->tm.x1F0 += a;", "hn->tm.x1F0 += a2;").replace("hn->tm.tc3c.x28, b)", "hn->tm.tc3c.x28, b2)")
    return f
REPL = {
 "p1": [(FO, mk("    s32 a2;\n    s32 b2;\n", True))],
 "p2": [(FO, mk("    s32 b2;\n    s32 a2;\n", True))],
}
REPL["p3"] = [(FO, mk("    s32 a2;\n    s32 b2;\n", True).replace("    s32 a;\n    s32 b;\n    s32 a2;\n    s32 b2;\n    s32 d;\n    s32 r;\n", "    s32 a;\n    s32 b;\n    s32 d;\n    s32 r;\n    s32 a2;\n    s32 b2;\n"))]
import itertools as _it
REPL = {}
base = mk("    s32 a2;\n    s32 b2;\n", True)
for perm in _it.permutations(["a", "b", "a2", "b2"]):
    d = "".join("    s32 %s;\n" % x for x in perm)
    REPL["q" + "_".join(perm)] = [(FO, base.replace("    s32 a;\n    s32 b;\n    s32 a2;\n    s32 b2;\n", d))]
B0 = base.replace("    s32 a;\n    s32 b;\n    s32 a2;\n    s32 b2;\n", "    s32 b;\n    s32 a;\n    s32 b2;\n    s32 a2;\n")
OT = """        if (d < 0) {
            d = 0;
        }
    }
check:
    if (d < 0) {
        r = -1;
    } else {
        if (d > 0) {
            fn_803F0734(hn);
            w->x088++;
        }
        fn_803FD904(&hn->tm.tc3c, 0x7FFFFFFF);
        fn_803FD904(&hn->tm.tc68, -1);
        w->x078 = 0xC0;
        r = 0;
    }
    if (r == -1) {
        return -1;
    }
"""
NT1 = """        if (d < 0) {
            d = 0;
        }
    check:
        if (d < 0) {
            return -1;
        }
    }
    if (d > 0) {
        fn_803F0734(hn);
        w->x088++;
    }
    fn_803FD904(&hn->tm.tc3c, 0x7FFFFFFF);
    fn_803FD904(&hn->tm.tc68, -1);
    w->x078 = 0xC0;
"""
REPL = {"k0": [(FO, B0)], "k1": [(FO, B0.replace(OT, NT1).replace("    s32 r;\n", ""))]}
