"""Wave 53 (C3): fn_803BA638, the nrest sum's association x opt_lifetimes/opt_propagation off."""
import itertools
SCORE = ["fn_803BA638"]
A = "#pragma opt_common_subs off\nvoid fn_803BA638(ADXB adxb) {\n"
B = "#pragma opt_common_subs reset\n"
NR = "    nrest = (total - pos - 1 + blk) / blk;\n"
DECL = "    s32 m;\n"
EX = {
 "e0": [],
 "e1": [(NR, "    nrest = (blk + (total - pos - 1)) / blk;\n")],
 "e2": [(DECL, DECL + "    s32 r;\n"), (NR, "    r = total - pos - 1;\n    nrest = (blk + r) / blk;\n")],
 "e3": [(DECL, DECL + "    s32 r;\n"), (NR, "    r = total - pos;\n    nrest = (blk + (r - 1)) / blk;\n")],
 "e4": [(NR, "    nrest = (blk + ((total - pos) - 1)) / blk;\n")],
 "e5": [(DECL, DECL + "    s32 r;\n"), (NR, "    r = total - pos - 1;\n    r += blk;\n    nrest = r / blk;\n")],
}
PR = {
 "p0": [],
 "po": [(A, "#pragma opt_propagation off\n" + A), (B, B + "#pragma opt_propagation reset\n")],
 "lo": [(A, "#pragma opt_lifetimes off\n" + A), (B, B + "#pragma opt_lifetimes reset\n")],
 "lopo": [(A, "#pragma opt_lifetimes off\n#pragma opt_propagation off\n" + A), (B, B + "#pragma opt_lifetimes reset\n#pragma opt_propagation reset\n")],
}
REPL = {}
for (e, ev), (p, pv) in itertools.product(EX.items(), PR.items()):
    REPL[e + p] = ev + pv
