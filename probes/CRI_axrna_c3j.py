SYMBOLS = {"fn_803CE78C": "void fn_803CE78C(AxrnaHn *hn, int sw) {"}
import re
src = open('src/CRI/axrna.c', 'rb').read().decode().replace('\r\n', '\n')
i = src.index("void fn_803CE78C(AxrnaHn *hn, int sw) {")
j = src.index("{", i) + 1
d = 1; k = j
while d:
    d += {'{': 1, '}': -1}.get(src[k], 0); k += 1
BASE = src[j:k-1].replace(chr(92), chr(92)*2)
V = {}
def w(repl, decl="    int k;\n"):
    b = BASE.replace("                axrna_wait(100000);\n", repl)
    return b.replace("    int j;\n", "    int j;\n" + decl, 1)
V["blk"] = w("                {\n                    int k;\n                    for (k = 0; k < 100000; k++) {\n                    }\n                }\n", "")
V["while"] = w("                k = 0;\n                while (k < 100000) {\n                    k++;\n                }\n")
V["n_var"] = w("                for (k = 0; k < n; k++) {\n                }\n", "    int k;\n    int n = 100000;\n")
V["n_var2"] = w("                n = 100000;\n                for (k = 0; k < n; k++) {\n                }\n", "    int k;\n    int n;\n")
V["dowhile"] = w("                k = 0;\n                do {\n                    k++;\n                } while (k < 100000);\n")
BODIES = {"fn_803CE78C": V}
REPL = {}
for nm, prag in [("prop", "opt_propagation"), ("cse", "opt_common_subs"), ("li", "opt_loop_invariants"), ("lt", "opt_lifetimes"), ("da", "opt_dead_assignments")]:
    REPL["inl_" + nm] = [("/* Transfer switch: on resets", "#pragma %s off\n/* Transfer switch: on resets" % prag), ("/* Destroy. */", "#pragma %s reset\n/* Destroy. */" % prag)]
    REPL["wait_" + nm] = [("/* Busy wait. */", "#pragma %s off\n/* Busy wait. */" % prag), ("/* Transfer switch: on resets", "#pragma %s reset\n/* Transfer switch: on resets" % prag)]
SCORE = ["fn_803CE78C"]
BODIES = {}
V2 = {}
b = BASE.replace("                axrna_wait(100000);\n", "                for (; k < 100000; k++) {\n                }\n").replace("    int j;\n", "    int j;\n    int k;\n", 1)
V2["k_jinit"] = b.replace("            for (j = 0; j < 200; j++) {", "            for (j = 0, k = 0; j < 200; j++) {")
V2["k_jinit2"] = b.replace("            for (j = 0; j < 200; j++) {", "            for (k = j = 0; j < 200; j++) {")
V2["k_jinit3"] = b.replace("            for (j = 0; j < 200; j++) {", "            j = 0;\n            k = j;\n            for (; j < 200; j++) {")
REPL = {}
BODIES = {"fn_803CE78C": V2}
