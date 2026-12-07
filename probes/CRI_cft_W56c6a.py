# Wave 56 (C6): fn_8040A630's upper/lower ramp copies (li r9,0x80; mr r10,r9): opt_propagation off
# scoped to the caller (wave 56 found that only the caller's pragma state counts), with and without
# the index copy written out.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {\n"
assert SRC.count(H) == 2 or SRC.count(H) == 1
a = SRC.index(H)
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
P0 = "#pragma opt_propagation off\n"
P1 = "#pragma opt_propagation reset\n"
REPL = {
    "p": [(F, P0 + F + P1)],
    "pl": [(F, "#pragma opt_lifetimes off\n" + P0 + F + P1 + "#pragma opt_lifetimes reset\n")],
    "pc": [(F, "#pragma opt_common_subs off\n" + P0 + F + P1 + "#pragma opt_common_subs reset\n")],
}
SCORE = ["fn_8040A630"]
