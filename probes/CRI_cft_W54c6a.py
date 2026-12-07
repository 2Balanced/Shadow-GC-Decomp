import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
P = {
 "lp": ("#pragma opt_lifetimes off\n#pragma opt_propagation off\n", "#pragma opt_lifetimes reset\n#pragma opt_propagation reset\n"),
 "p": ("#pragma opt_propagation off\n", "#pragma opt_propagation reset\n"),
 "l": ("#pragma opt_lifetimes off\n", "#pragma opt_lifetimes reset\n"),
 "lpc": ("#pragma opt_lifetimes off\n#pragma opt_propagation off\n#pragma opt_common_subs off\n", "#pragma opt_lifetimes reset\n#pragma opt_propagation reset\n#pragma opt_common_subs reset\n"),
}
REPL = {}
for k,(pre,post) in P.items():
    REPL[k] = [(F, pre + F + post)]
    # lv = li written as a const named copy
    f2 = F.replace("    lv = li;\n", "    lv = li;\n").replace("    hv = hi;\n", "    hv = hi;\n")
SCORE = ["fn_8040A630"]
