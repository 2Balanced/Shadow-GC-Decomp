"""Wave 44 (w5): fn_804A62E4: the colour channel count from an inline function, or a block local."""
SIG = "u8 *fn_804A62E4(u8 *instance, u32 numTextures, u8 *textureFlags, RwMatrix *matrix) {"
CC = "    colorChannel = 1;\n    if (body->unk00 & 0x10) colorChannel = 2;\n"
def inl(body):
    return [(CC, "    colorChannel = GcnMatColorChannels(body);\n"), (SIG, "static inline s32 GcnMatColorChannels(const GcnMatInstanceBody *body) {\n" + body + "}\n\n" + SIG)]
D = "    s32 colorChannel;\n    s32 i;\n"
REPL = {
    "inl_res": inl("    s32 count = 1;\n\n    if (body->unk00 & 0x10) count = 2;\n    return count;\n"),
    "inl_ret": inl("    if (body->unk00 & 0x10) return 2;\n    return 1;\n"),
    "inl_tern": inl("    return (body->unk00 & 0x10) ? 2 : 1;\n"),
    "inl_flag": [(CC, "    colorChannel = GcnMatColorChannels(body->unk00);\n"), (SIG, "static inline s32 GcnMatColorChannels(u32 flags) {\n    s32 count = 1;\n\n    if (flags & 0x10) count = 2;\n    return count;\n}\n\n" + SIG)],
    "blk": [(CC, "    {\n        s32 count = 1;\n        if (body->unk00 & 0x10) count = 2;\n        colorChannel = count;\n    }\n")],
    "late_decl": [(D, "    s32 i;\n"), (CC, "    {\n    s32 colorChannel = 1;\n    if (body->unk00 & 0x10) colorChannel = 2;\n"), ("    fn_803951BC(body->numTexGens);\n", "    }\n    fn_803951BC(body->numTexGens);\n")],
    "init": [(D, "    s32 colorChannel = 1;\n    s32 i;\n"), (CC, "    if (body->unk00 & 0x10) colorChannel = 2;\n")],
}
