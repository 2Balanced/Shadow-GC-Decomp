"""Wave 44 (w5): fn_804A62E4: retail loads the byte arguments of GXSetTevColorOp/AlphaOp (clamp)
and GXSetTevIndirect (addPrev) ahead of the word arguments: parameter and field types."""
ALTS = {
    "colorop": ("void GXSetTevColorOp(s32 stage, s32 op, s32 bias, s32 scale, u8 clamp, s32 outReg);\nvoid GXSetTevAlphaOp(s32 stage, s32 op, s32 bias, s32 scale, u8 clamp, s32 outReg);\n",
                ["void GXSetTevColorOp(s32 stage, s32 op, s32 bias, s32 scale, %s clamp, s32 outReg);\nvoid GXSetTevAlphaOp(s32 stage, s32 op, s32 bias, s32 scale, %s clamp, s32 outReg);\n" % (t, t)
                 for t in ("s32", "u32", "int", "char", "s8", "const u8", "unsigned int")]),
    "indirect": ("s32 wrapT, u8 addPrev, u8 utcLod, s32 alphaSel);", ["s32 wrapT, %s addPrev, %s utcLod, s32 alphaSel);" % (t, t) for t in ("s32", "u32", "int", "char", "s8", "const u8")] + ["s32 wrapT, const u8 addPrev, u8 utcLod, s32 alphaSel);", "s32 wrapT, u8 addPrev, const u8 utcLod, s32 alphaSel);"]),
    "fld2C": ("    u8 unk2C;\n    u32 unk30[4];\n    u8 unk40;\n", ["    s8 unk2C;\n    u32 unk30[4];\n    s8 unk40;\n", "    char unk2C;\n    u32 unk30[4];\n    char unk40;\n"], "Game/rw/r8.h"),
    "fld6": ("    u8 field6;  /* 0x18: bit 17 */\n    u8 field7;  /* 0x19: bit 18 */\n", ["    s8 field6;  /* 0x18: bit 17 */\n    s8 field7;  /* 0x19: bit 18 */\n", "    char field6;  /* 0x18: bit 17 */\n    char field7;  /* 0x19: bit 18 */\n"], "Game/rw/r8.h"),
}
ALTS_MODE = "cross"
