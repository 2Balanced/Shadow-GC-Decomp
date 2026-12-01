"""Wave 47 (r2): fn_80465ED4 - the element size must be coloured after the weld table offset (alloctrace)."""
SCORE = ["fn_80465ED4"]
OLD = "        u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n"
REPL = {
 "const": [(OLD, "        const u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n")],
 "cast": [(OLD, "        u32 size = (u32)rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n")],
 "casts": [(OLD, "        u32 size = (s32)rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n")],
 "s32": [(OLD, "        s32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n")],
 "int": [(OLD, "        int size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n")],
 "later": [(OLD, "        u32 size;\n"), ("        u8 *dest = (u8 *)result[i * 2];\n", "        u8 *dest = (u8 *)result[i * 2];\n        size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n")],
 "sep": [(OLD, "        u32 size;\n        size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n")],
 "constlater": [(OLD, ""), ("        u8 *dest = (u8 *)result[i * 2];\n", "        u8 *dest = (u8 *)result[i * 2];\n        const u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n")],
}
SW = """        switch (*(u32 *)(inputs + i * 0x18 + 4)) {
        case 1: size = 1; break;
        case 2: size = 2; break;
        case 3: size = 3; break;
        case 4: size = 4; break;
        case 6: size = 4; break;
        case 7: size = 8; break;
        case 8: size = 12; break;
        case 9: size = 16; break;
        case 10: size = 4; break;
        default: size = 0; break;
        }
"""
PTRF = """static inline void rwElementSizeTo(u32 type, u32 *size) {
    switch (type) {
    case 1: *size = 1; break;
    case 2: *size = 2; break;
    case 3: *size = 3; break;
    case 4: *size = 4; break;
    case 6: *size = 4; break;
    case 7: *size = 8; break;
    case 8: *size = 12; break;
    case 9: *size = 16; break;
    case 10: *size = 4; break;
    default: *size = 0; break;
    }
}

"""
ANCH = "u32 *fn_80465ED4(u32 *descriptors"
REPL = {
 "sw": [(OLD, "        u32 size;\n"), ("        u8 *dest = (u8 *)result[i * 2];\n", "        u8 *dest = (u8 *)result[i * 2];\n" + SW)],
 "sw0": [(OLD, "        u32 size;\n" + SW)],
 "ptr": [(OLD, "        u32 size;\n"), ("        u8 *dest = (u8 *)result[i * 2];\n", "        u8 *dest = (u8 *)result[i * 2];\n        rwElementSizeTo(*(u32 *)(inputs + i * 0x18 + 4), &size);\n"), (ANCH, PTRF + ANCH)],
 "zero": [(OLD, "        u32 size = 0;\n"), ("        u8 *dest = (u8 *)result[i * 2];\n", "        u8 *dest = (u8 *)result[i * 2];\n        size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n")],
}
for k in list(REPL):
    REPL[k + "_top"] = [(a.replace("        u32 size;\n", "        u32 size;\n") , b) for a, b in REPL[k]]
