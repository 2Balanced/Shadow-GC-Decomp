# Wave 56 (C6): fn_803CE78C with the DMA wait as an inline (build/t/fn78c_b.c): the second retry
# loop's counter as a variable of its own (the split web of j was numbered below the second wait's
# k), its declaration place and the counters' types (retail: li/li in the first preheader, li/mr in
# the second).
import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("static inline void axrna_tr_off(AxrnaHn *hn) {\n")
e = SRC.index("/* Transfer switch: on resets", a)
FN = SRC[a:e]
DECL = "    int j;\n    int i;\n    int n;\n    AxrnaHn *h;\n"
assert DECL in FN
L2 = "        for (j = 0; j < 200; j++) {\n            if (h->dma_flash[0] == 0) {"
assert L2 in FN
C2 = "        if (j == 200) {\n            fn_803CDAC4(\"E2071701:DMA transfer(flash)"
assert C2 in FN
REPL = {}
D = {"j": "    %s j;\n", "m": "    %s m;\n", "i": "    int i;\n", "n": "    int n;\n", "h": "    AxrnaHn *h;\n"}
for perm in itertools.permutations("jmi"):
    for tj in ("int", "long", "unsigned int", "short"):
        for tm in ("int", "long"):
            d = ""
            for c in perm + ("n", "h"):
                if c == "j":
                    d += D["j"] % tj
                elif c == "m":
                    d += D["m"] % tm
                else:
                    d += D[c]
            f = FN.replace(DECL, d).replace(L2, L2.replace("j", "m").replace("dma_flash", "dma_flash")).replace(C2, C2.replace("(j ==", "(m =="))
            REPL["%s_%s_%s" % ("".join(perm), tj.replace(" ", ""), tm)] = [(FN, f)]
SCORE = ["fn_803CE78C"]
