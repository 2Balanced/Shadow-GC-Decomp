"""Wave 47 (r2): fn_804A6CDC/fn_804A6E34 - pragmas with the order and compare spellings (alloctrace: the
INDEX temporaries are not coalesced into v1/v2)."""
import itertools
SCORE = ["fn_804A6CDC", "fn_804A6E34"]
A = "        v1 = INDEX(i - 2);\n        v2 = INDEX(i - 1);\n        if (v2 == v1) {\n"
F1 = "void fn_804A6CDC("
F2 = "void fn_804A6E34("
E2 = "#undef INDEX\n"
BODY = {
  "o": A,
  "s": "        v2 = INDEX(i - 1);\n        v1 = INDEX(i - 2);\n        if (v2 == v1) {\n",
  "c": "        v1 = INDEX(i - 2);\n        v2 = INDEX(i - 1);\n        if (v1 == v2) {\n",
  "sc": "        v2 = INDEX(i - 1);\n        v1 = INDEX(i - 2);\n        if (v1 == v2) {\n",
}
REPL = {}
for pr in ("opt_propagation", "opt_common_subs", "opt_lifetimes", "opt_dead_assignments"):
    for bk, b in BODY.items():
        for dk in ("n", "d"):
            r = [(A, b)] * 2
            if dk == "d":
                r += [("    u8 v2;\n    u8 v1;\n", "    u8 v1;\n    u8 v2;\n")] * 2
            r += [(F1, "#pragma %s off\n" % pr + F1), (F2, "#pragma %s off\n" % pr + F2)]
            REPL["%s_%s_%s" % (pr[4:], bk, dk)] = r
