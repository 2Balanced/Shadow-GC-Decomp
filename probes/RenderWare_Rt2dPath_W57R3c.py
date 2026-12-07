"""Wave 57 (R3): fn_804754F4's halving block: the first recursive call through an inline whose
parameter is written (wave 51 M4: a written inline parameter keeps the inlined argument a variable),
for a copy the allocator deletes, so that the block is scheduled again after allocation."""
SCORE = ["fn_804754F4"]
FN = "void fn_804754F4(Rt2dPath *sub, const RwV2d *p, s32 depth) {"
CALLS = "            fn_804754F4(sub, left, depth);\n            fn_804754F4(sub, right, depth);\n"
DECL = "void fn_804754F4(Rt2dPath *sub, const RwV2d *p, s32 depth);\n"
def w(body):
    return "static inline void Halve(Rt2dPath *sub, const RwV2d *half, s32 depth) {\n" + body + "    fn_804754F4(sub, half, depth);\n}\n\n"
W = {
 "csub": w("    sub = (Rt2dPath *)sub;\n"),
 "chalf": w("    half = (const RwV2d *)half;\n"),
 "cdep": w("    depth = (s32)depth;\n"),
 "cdep2": w("    depth = depth + 0;\n"),
 "csub_dep": w("    sub = (Rt2dPath *)sub;\n    depth = (s32)depth;\n"),
}
REPL = {}
for k, ww in W.items():
    REPL[k] = [(FN, DECL + ww + FN), (CALLS, "            Halve(sub, left, depth);\n            Halve(sub, right, depth);\n")]
    REPL[k + "1"] = [(FN, DECL + ww + FN), (CALLS, "            Halve(sub, left, depth);\n            fn_804754F4(sub, right, depth);\n")]
