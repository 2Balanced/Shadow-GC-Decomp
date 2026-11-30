"""Wave 44 (w3): fn_80465ED4's copy loop. Retail holds the element size in r27, the weld-table
offset in r26, the source in r21 and the destination in r20."""
SCORE = ["fn_80465ED4"]
OLD = """        u32 j;
        u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
        u8 *dest = (u8 *)result[i * 2];
        u8 *source = *(u8 **)(inputs + i * 0x18);
        { for (j = 0; j < vertices; j++) {
"""
def v(*lines, loop="        { for (j = 0; j < vertices; j++) {\n"):
    return [(OLD, "".join("        %s\n" % l for l in lines) + loop)]
J = "u32 j;"
S = "u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));"
D = "u8 *dest = (u8 *)result[i * 2];"
C = "u8 *source = *(u8 **)(inputs + i * 0x18);"
REPL = {"cur": [], "j_s_c_d": v(J, S, C, D), "s_c_d_j": v(S, C, D, J), "s_j_c_d": v(S, J, C, D),
        "c_d_s_j": v(C, D, S, J), "j_c_d_s": v(J, C, D, S), "c_s_d_j": v(C, S, D, J),
        "s_c_d_jin": v(S, C, D, loop="        { u32 j; for (j = 0; j < vertices; j++) {\n"),
        "s_d_c_jin": v(S, D, C, loop="        { u32 j; for (j = 0; j < vertices; j++) {\n")}

OLD2 = OLD + """            if (((s32 *)descriptors[i * 2])[j] == -1) {
                memcpy(dest, source, size);
                dest += size;
            }
            source += size;
        }}
"""
def w(decls, test, tail="            source += size;\n", loop="        { for (j = 0; j < vertices; j++) {\n"):
    return [(OLD2, "".join("        %s\n" % l for l in decls) + loop + "            if (%s == -1) {\n                memcpy(dest, source, size);\n                dest += size;\n            }\n" % test + tail + "        }}\n")]
O = "u32 offset = 0;"
T = "*(s32 *)((u8 *)descriptors[i * 2] + offset)"
REPL.update({
    "e_j_s_o_c_d": w([J, S, O, C, D], T, "            source += size;\n            offset += 4;\n"),
    "e_j_o_s_c_d": w([J, O, S, C, D], T, "            source += size;\n            offset += 4;\n"),
    "e_j_s_c_d_o": w([J, S, C, D, O], T, "            source += size;\n            offset += 4;\n"),
    "e_s_o_j_c_d": w([S, O, J, C, D], T, "            source += size;\n            offset += 4;\n"),
    "e_loop": w([J, S, O, C, D], T, loop="        { for (j = 0; j < vertices; j++, offset += 4) {\n"),
    "k_ptr": w([J, S, "s32 *keep = (s32 *)descriptors[i * 2];", C, D], "keep[j]"),
    "k_vol": w([J, S, C, D], "((s32 **)descriptors)[i * 2][j]"),
    "s_last_use": w([J, S, C, D], "((s32 *)descriptors[i * 2])[j]", "            source += size;\n", loop="        { for (j = 0; j < vertices; j++) {\n"),
})

SW = """switch (*(u32 *)(inputs + i * 0x18 + 4)) {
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
        }"""
REPL.update({
    "b_sep": v(J, "u32 size;", C, D, "size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));"),
    "b_sep2": v(J, "u32 size;", "u8 *source;", "u8 *dest;", "size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));", "source = *(u8 **)(inputs + i * 0x18);", "dest = (u8 *)result[i * 2];"),
    "a_switch": v(J, "u32 size;", "u8 *source;", "u8 *dest;", SW, "source = *(u8 **)(inputs + i * 0x18);", "dest = (u8 *)result[i * 2];"),
    "e_type": v(J, "u32 type = *(u32 *)(inputs + i * 0x18 + 4);", "u32 size = rwElementSize(type);", C, D),
    "s_c_j_d": v(S, C, J, D), "j_s_c_d_reg": v("register u32 j;", "register u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));", C, D),
    "s32_j": v("s32 j;", S, C, D, loop="        { for (j = 0; j < (s32)vertices; j++) {\n"),
})
