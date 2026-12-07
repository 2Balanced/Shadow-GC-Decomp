import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
KEEPS = {
 "k1": "static inline Sint32 cft_keep(Sint32 x) {\n    x = (Sint32)x;\n    return x;\n}\n",
 "k2": "static inline Sint32 cft_keep(Sint32 x) {\n    x = x;\n    return x;\n}\n",
 "k3": "static inline Sint32 cft_keep(Sint32 x) {\n    Sint32 y = x;\n    return y;\n}\n",
}
FORMS = {
 "a": ("    li = cft_keep(0x80);\n    lv = li;\n", "    hi = cft_keep(0x80);\n    hv = hi;\n"),
 "b": ("    li = 0x80;\n    lv = cft_keep(li);\n", "    hi = 0x80;\n    hv = cft_keep(hi);\n"),
 "c": ("    lv = cft_keep(li = 0x80);\n", "    hv = cft_keep(hi = 0x80);\n"),
 "d": ("    lv = li = cft_keep(0x80);\n", "    hv = hi = cft_keep(0x80);\n"),
}
REPL = {}
for kk, k in KEEPS.items():
    for fk, (lo, hi) in FORMS.items():
        f = F.replace("    li = 0x80;\n    lv = li;\n", lo).replace("    hi = 0x80;\n    hv = hi;\n", hi)
        REPL[kk + fk] = [(F, k + f)]
        REPL[kk + fk + "_lp"] = [(F, k + "#pragma opt_lifetimes off\n#pragma opt_propagation off\n" + f + "#pragma opt_lifetimes reset\n#pragma opt_propagation reset\n")]
SCORE = ["fn_8040A630"]
