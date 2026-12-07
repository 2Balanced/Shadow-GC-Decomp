"""Wave 57 (R3): fn_804754F4's halving block rescheduled after allocation: the recursive calls
through an inline wrapper whose parameter copies the allocator coalesces and deletes (a deleted
copy clears the block's scheduled flag, so pass 1 runs on it, as on retail's)."""
SCORE = ["fn_804754F4"]
FN = "void fn_804754F4(Rt2dPath *sub, const RwV2d *p, s32 depth) {"
CALLS = "            fn_804754F4(sub, left, depth);\n            fn_804754F4(sub, right, depth);\n"
W = {
 "w": "static inline void Halve(Rt2dPath *sub, const RwV2d *half, s32 depth) {\n    fn_804754F4(sub, half, depth);\n}\n\n",
 "wd": "static inline void Halve(Rt2dPath *sub, const RwV2d *half, s32 depth) {\n    depth = depth;\n    fn_804754F4(sub, half, depth);\n}\n\n",
 "wl": "static inline void Halve(Rt2dPath *sub, const RwV2d *half, s32 depth) {\n    s32 d = depth;\n    fn_804754F4(sub, half, d);\n}\n\n",
 "wsub": "static inline void Halve(Rt2dPath *sub, const RwV2d *half, s32 depth) {\n    sub = sub;\n    fn_804754F4(sub, half, depth);\n}\n\n",
}
REPL = {}
DECL = "void fn_804754F4(Rt2dPath *sub, const RwV2d *p, s32 depth);\n"
for k, w in W.items():
    REPL[k] = [(FN, DECL + w + FN), (CALLS, "            Halve(sub, left, depth);\n            Halve(sub, right, depth);\n")]
    REPL[k + "1"] = [(FN, DECL + w + FN), (CALLS, "            Halve(sub, left, depth);\n            fn_804754F4(sub, right, depth);\n")]
