# Wave 42 probes for RenderWare/RwGameCubeNativeTexture: fn_8049988C (NativeTextureRead): retail
# masks the filter byte (clrlwi) before inserting it.
L1 = "    texture->filterAddressing = (texture->filterAddressing & ~0xFF) | (header.filterAddressing & 0xFF);\n"
L2 = "    texture->filterAddressing = (texture->filterAddressing & ~0xF00) | (header.filterAddressing & 0xF00);\n"
L3 = "    texture->filterAddressing = (texture->filterAddressing & ~0xF000) | (header.filterAddressing & 0xF000);\n"
SIG = "RwBool fn_8049988C("
SETF = """static inline RwDlTexture *RwDlTextureSetFilter(RwDlTexture *texture, RwUInt32 filtering) {
    texture->filterAddressing = (texture->filterAddressing & ~0xFF) | (filtering & 0xFF);
    return texture;
}

"""
SETU = """static inline RwDlTexture *RwDlTextureSetAddressU(RwDlTexture *texture, RwUInt32 addressing) {
    texture->filterAddressing = (texture->filterAddressing & ~0xF00) | ((addressing << 8) & 0xF00);
    return texture;
}

static inline RwDlTexture *RwDlTextureSetAddressV(RwDlTexture *texture, RwUInt32 addressing) {
    texture->filterAddressing = (texture->filterAddressing & ~0xF000) | ((addressing << 12) & 0xF000);
    return texture;
}

"""
REPL = {
    "u8cast": [(L1, "    texture->filterAddressing = (texture->filterAddressing & ~0xFF) | (RwUInt8)header.filterAddressing;\n")],
    "local": [(L1, "    {\n        RwUInt32 filter = header.filterAddressing & 0xFF;\n\n        texture->filterAddressing = (texture->filterAddressing & ~0xFF) | filter;\n    }\n")],
    "inl_f": [(SIG, SETF + SIG), (L1, "    RwDlTextureSetFilter(texture, header.filterAddressing & 0xFF);\n")],
    "inl_f2": [(SIG, SETF + SIG), (L1, "    RwDlTextureSetFilter(texture, header.filterAddressing);\n")],
    "inl_f3": [(SIG, SETF.replace("(filtering & 0xFF)", "filtering") + SIG), (L1, "    RwDlTextureSetFilter(texture, header.filterAddressing & 0xFF);\n")],
    "inl_fuv": [(SIG, SETF + SETU + SIG), (L1, "    RwDlTextureSetFilter(texture, header.filterAddressing & 0xFF);\n"),
                (L2, "    RwDlTextureSetAddressU(texture, (header.filterAddressing >> 8) & 0xF);\n"),
                (L3, "    RwDlTextureSetAddressV(texture, (header.filterAddressing >> 12) & 0xF);\n")],
}
SCORE = ["fn_8049988C"]
REPL.update({
    "swap1": [(L1, "    texture->filterAddressing = (header.filterAddressing & 0xFF) | (texture->filterAddressing & ~0xFF);\n")],
    "swap1u8": [(L1, "    texture->filterAddressing = (RwUInt8)header.filterAddressing | (texture->filterAddressing & ~0xFF);\n")],
    "swap_all": [(L1, "    texture->filterAddressing = (header.filterAddressing & 0xFF) | (texture->filterAddressing & ~0xFF);\n"),
                 (L2, "    texture->filterAddressing = (header.filterAddressing & 0xF00) | (texture->filterAddressing & ~0xF00);\n"),
                 (L3, "    texture->filterAddressing = (header.filterAddressing & 0xF000) | (texture->filterAddressing & ~0xF000);\n")],
})
SETF2 = """static inline RwDlTexture *RwDlTextureSetFilter(RwDlTexture *texture, RwUInt32 filtering) {
    texture->filterAddressing = (filtering & 0xFF) | (texture->filterAddressing & ~0xFF);
    return texture;
}

"""
SETF3 = """static inline RwDlTexture *RwDlTextureSetFilter(RwDlTexture *texture, RwUInt8 filtering) {
    texture->filterAddressing = filtering | (texture->filterAddressing & ~0xFF);
    return texture;
}

"""
SETF4 = """static inline RwDlTexture *RwDlTextureSetFilter(RwDlTexture *texture, RwUInt8 filtering) {
    texture->filterAddressing = (texture->filterAddressing & ~0xFF) | filtering;
    return texture;
}

"""
REPL.update({
    "u8loc_a": [(L1, "    {\n        RwUInt8 filter = header.filterAddressing;\n\n        texture->filterAddressing = filter | (texture->filterAddressing & ~0xFF);\n    }\n")],
    "u8loc_b": [(L1, "    {\n        RwUInt8 filter = header.filterAddressing;\n\n        texture->filterAddressing = (texture->filterAddressing & ~0xFF) | filter;\n    }\n")],
    "inl2_a": [(SIG, SETF2 + SIG), (L1, "    RwDlTextureSetFilter(texture, header.filterAddressing & 0xFF);\n")],
    "inl2_b": [(SIG, SETF2 + SIG), (L1, "    RwDlTextureSetFilter(texture, header.filterAddressing);\n")],
    "inl3_a": [(SIG, SETF3 + SIG), (L1, "    RwDlTextureSetFilter(texture, header.filterAddressing);\n")],
    "inl3_b": [(SIG, SETF3 + SIG), (L1, "    RwDlTextureSetFilter(texture, header.filterAddressing & 0xFF);\n")],
    "inl4_a": [(SIG, SETF4 + SIG), (L1, "    RwDlTextureSetFilter(texture, header.filterAddressing);\n")],
    "inl4_b": [(SIG, SETF4 + SIG), (L1, "    RwDlTextureSetFilter(texture, header.filterAddressing & 0xFF);\n")],
})
REPL.update({
    "plus_a": [(L1, "    texture->filterAddressing = (header.filterAddressing & 0xFF) + (texture->filterAddressing & ~0xFF);\n")],
    "plus_b": [(L1, "    texture->filterAddressing = (texture->filterAddressing & ~0xFF) + (header.filterAddressing & 0xFF);\n")],
    "xor_a": [(L1, "    texture->filterAddressing = (header.filterAddressing & 0xFF) ^ (texture->filterAddressing & ~0xFF);\n")],
    "two_a": [(L1, "    texture->filterAddressing &= ~0xFF;\n    texture->filterAddressing |= header.filterAddressing & 0xFF;\n")],
    "seq_a": [(L1, "    {\n        RwUInt32 v = header.filterAddressing & 0xFF;\n\n        v |= texture->filterAddressing & ~0xFF;\n        texture->filterAddressing = v;\n    }\n")],
    "ffff": [(L1, "    texture->filterAddressing = (header.filterAddressing & 0xFF) | (texture->filterAddressing & 0xFFFFFF00);\n")],
})
BF = """typedef struct RwDlFilterBits {
    RwUInt32 pad : 16;
    RwUInt32 addressV : 4;
    RwUInt32 addressU : 4;
    RwUInt32 filter : 8;
} RwDlFilterBits;

"""
REPL.update({
    "bf_a": [(SIG, BF + SIG), (L1, "    texture->filterAddressing = (texture->filterAddressing & ~0xFF) | ((RwDlFilterBits *)&header.filterAddressing)->filter;\n")],
    "bf_b": [(SIG, BF + SIG), (L1, "    texture->filterAddressing = ((RwDlFilterBits *)&header.filterAddressing)->filter | (texture->filterAddressing & ~0xFF);\n")],
    "bf_c": [(SIG, BF + SIG), (L1, "    texture->filterAddressing = (texture->filterAddressing & ~0xFF) | ((RwDlFilterBits *)&header.filterAddressing)->filter;\n"),
             (L2, "    texture->filterAddressing = (texture->filterAddressing & ~0xF00) | (((RwDlFilterBits *)&header.filterAddressing)->addressU << 8);\n"),
             (L3, "    texture->filterAddressing = (texture->filterAddressing & ~0xF000) | (((RwDlFilterBits *)&header.filterAddressing)->addressV << 12);\n")],
})
REPL.update({
    "loc2_a": [(L1, "    {\n        RwUInt32 filter = header.filterAddressing;\n\n        filter &= 0xFF;\n        texture->filterAddressing = filter | (texture->filterAddressing & ~0xFF);\n    }\n")],
    "loc2_b": [(L1, "    {\n        RwUInt32 filter = header.filterAddressing;\n\n        filter &= 0xFF;\n        texture->filterAddressing = (texture->filterAddressing & ~0xFF) | filter;\n    }\n")],
    "loc3_a": [(L1, "    {\n        RwUInt32 filter = header.filterAddressing & 0xFF;\n\n        filter |= texture->filterAddressing & ~0xFF;\n        texture->filterAddressing = filter;\n    }\n")],
    "loc4": [(L1, "    {\n        RwUInt32 keep = texture->filterAddressing & ~0xFF;\n        RwUInt32 filter = header.filterAddressing & 0xFF;\n\n        texture->filterAddressing = filter | keep;\n    }\n")],
    "loc5": [(L1, "    {\n        RwUInt32 filter = header.filterAddressing & 0xFF;\n        RwUInt32 keep = texture->filterAddressing & ~0xFF;\n\n        texture->filterAddressing = filter | keep;\n    }\n")],
})
TB = "((RwDlFilterBits *)&texture->filterAddressing)"
REPL.update({
    "tbf_1": [(SIG, BF + SIG), (L1, "    " + TB + "->filter = header.filterAddressing;\n")],
    "tbf_2": [(SIG, BF + SIG), (L1, "    " + TB + "->filter = header.filterAddressing & 0xFF;\n")],
    "tbf_3": [(SIG, BF + SIG), (L1, "    " + TB + "->filter = header.filterAddressing;\n"),
              (L2, "    " + TB + "->addressU = header.filterAddressing >> 8;\n"),
              (L3, "    " + TB + "->addressV = header.filterAddressing >> 12;\n")],
    "tbf_4": [(SIG, BF + SIG), (L1, "    " + TB + "->filter = header.filterAddressing;\n"),
              (L2, "    " + TB + "->addressU = (header.filterAddressing >> 8) & 0xF;\n"),
              (L3, "    " + TB + "->addressV = (header.filterAddressing >> 12) & 0xF;\n")],
})
