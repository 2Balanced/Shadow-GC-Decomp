# Wave 57 (C4): fn_803CE78C written flat (no inline for the off branch): which counters are
# declared locals (first webs, not pcode-CSE sources) and which are later webs (temporaries).
import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
F = "void fn_803CE78C(AxrnaHn *hn, int sw) {\n"
a = SRC.index(F)
e = SRC.index("#pragma opt_propagation reset\n", a)
FN = SRC[a:e]
CALL = "        axrna_tr_off(hn);\n"
assert CALL in FN
FDECL = "    AxrnaHn *h4;\n    AxrnaHn *h8;\n    AxrnaHn *h32;\n    int i;\n"
assert FN.count(FDECL) == 1
def body(hv, nv, iv, j1, k1, j2, k2):
    return """        %(h)s = hn;
        %(n)s = hn->nch_tr;
        for (%(i)s = 0; %(i)s < %(n)s; %(i)s++) {
            for (%(j1)s = 0; %(j1)s < 200; %(j1)s++) {
                if (%(h)s->dma_data[0] == 0) {
                    break;
                }
                for (%(k1)s = 0; %(k1)s < 100000; %(k1)s++) {
                }
            }
            if (%(j1)s == 200) {
                fn_803CDAC4("E2071701:DMA transfer(data) to A-RAM did not finish.\\n");
                return;
            }
            for (%(j2)s = 0; %(j2)s < 200; %(j2)s++) {
                if (%(h)s->dma_flash[0] == 0) {
                    break;
                }
                for (%(k2)s = 0; %(k2)s < 100000; %(k2)s++) {
                }
            }
            if (%(j2)s == 200) {
                fn_803CDAC4("E2071701:DMA transfer(flash) to A-RAM did not finish.\\n");
                return;
            }
            %(h)s = (AxrnaHn *)((char *)%(h)s + 4);
        }
        hn->stat &= 2;
""" % dict(h=hv, n=nv, i=iv, j1=j1, k1=k1, j2=j2, k2=k2)
D = {"h": "    AxrnaHn *h;\n", "n": "    int n;\n", "j": "    int j;\n", "k": "    int k;\n", "l": "    int l;\n", "m": "    int m;\n"}
REPL = {}
for order in ["hnjkl", "nhjkl", "hnjlk", "hnkjl", "jkhnl", "hnjklm"]:
    d = FDECL + "".join(D[c] for c in order)
    for name, args in [("j2l", ("h", "n", "i", "j", "k", "j", "l")),
                       ("j2k", ("h", "n", "i", "j", "k", "j", "k")),
                       ("m2l", ("h", "n", "i", "j", "k", "m", "l")),
                       ("m2k", ("h", "n", "i", "j", "k", "m", "k"))]:
        if "m" in args and "m" not in order:
            continue
        if "m" not in args and "m" in order:
            continue
        f = FN.replace(FDECL, d).replace(CALL, body(*args))
        REPL[order + "_" + name] = [(FN, f)]
SCORE = ["fn_803CE78C"]
