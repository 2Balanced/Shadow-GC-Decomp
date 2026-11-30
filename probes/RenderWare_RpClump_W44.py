"""Wave 44, RenderWare/RpClump: the sphere resync (fn_80456560) and its copy inside fn_804566D0,
which swaps the end index and the morph target array (retail r5 and r6)."""
SCORE = ["fn_80456560", "fn_804566D0"]
OLD = """        u32 *base = (u32 *)current[23];
        u32 *left = (u32 *)((u8 *)base + ((s16 *)object)[40] * 28);
        u32 *right = (u32 *)((u8 *)base + ((s16 *)object)[41] * 28);
"""
TOP = "    u32 *fields = (u32 *)object;\n    u32 *current = (u32 *)fields[6];\n"
REPL = {
    "cur": [],
    "nobase": [(OLD, "        u32 *left = (u32 *)((u8 *)current[23] + ((s16 *)object)[40] * 28);\n        u32 *right = (u32 *)((u8 *)current[23] + ((s16 *)object)[41] * 28);\n")],
    "base_top": [(OLD, OLD.replace("        u32 *base = (u32 *)current[23];\n", "        base = (u32 *)current[23];\n")), (TOP, TOP + "    u32 *base;\n")],
    "base_top_first": [(OLD, OLD.replace("        u32 *base = (u32 *)current[23];\n", "        base = (u32 *)current[23];\n")), (TOP, "    u32 *base;\n" + TOP)],
    "right_first": [(OLD, "        u32 *base = (u32 *)current[23];\n        u32 *right = (u32 *)((u8 *)base + ((s16 *)object)[41] * 28);\n        u32 *left = (u32 *)((u8 *)base + ((s16 *)object)[40] * 28);\n")],
    "decl_lr_base": [(OLD, "        u32 *left;\n        u32 *right;\n        u32 *base;\n\n        base = (u32 *)current[23];\n        left = (u32 *)((u8 *)base + ((s16 *)object)[40] * 28);\n        right = (u32 *)((u8 *)base + ((s16 *)object)[41] * 28);\n")],
    "typed": [(OLD, "        ClumpMorphTarget *base = (ClumpMorphTarget *)current[23];\n        u32 *left = (u32 *)&base[((s16 *)object)[40]];\n        u32 *right = (u32 *)&base[((s16 *)object)[41]];\n")],
    "typed_nobase": [(OLD, "        u32 *left = (u32 *)&((ClumpMorphTarget *)current[23])[((s16 *)object)[40]];\n        u32 *right = (u32 *)&((ClumpMorphTarget *)current[23])[((s16 *)object)[41]];\n")],
    "idx_locals": [(OLD, "        s32 start = ((s16 *)object)[40];\n        s32 end = ((s16 *)object)[41];\n        u32 *base = (u32 *)current[23];\n        u32 *left = (u32 *)((u8 *)base + start * 28);\n        u32 *right = (u32 *)((u8 *)base + end * 28);\n")],
    "idx_locals2": [(OLD, "        u32 *base = (u32 *)current[23];\n        s32 start = ((s16 *)object)[40];\n        s32 end = ((s16 *)object)[41];\n        u32 *left = (u32 *)((u8 *)base + start * 28);\n        u32 *right = (u32 *)((u8 *)base + end * 28);\n")],
}
