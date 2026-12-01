"""Wave 47 (r2): fn_80465ED4 - the copy loop's element size as a later web of a variable used earlier
(the lever that closed RpInterpolatorGameCube)."""
SCORE = ["fn_80465ED4"]
TOP = "    u32 *result;\n    u32 bytes = headerBytes;\n"
L1 = "        bytes += descriptors[i * 2 + 1] * rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n"
L2 = "        offset += descriptors[i * 2 + 1] * rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n"
L3 = "        u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n"
REPL = {
 "l1": [(TOP, TOP + "    u32 size;\n"), (L1, "        size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n        bytes += descriptors[i * 2 + 1] * size;\n"), (L3, "        size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n")],
 "l2": [(TOP, TOP + "    u32 size;\n"), (L2, "        size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n        offset += descriptors[i * 2 + 1] * size;\n"), (L3, "        size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n")],
 "l12": [(TOP, TOP + "    u32 size;\n"), (L1, "        size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n        bytes += descriptors[i * 2 + 1] * size;\n"), (L2, "        size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n        offset += descriptors[i * 2 + 1] * size;\n"), (L3, "        size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n")],
 "l1b": [(TOP, TOP + "    u32 size;\n"), (L1, "        bytes += descriptors[i * 2 + 1] * (size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4)));\n"), (L3, "        size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n")],
 "l1t": [(TOP, "    u32 size;\n" + TOP), (L1, "        size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n        bytes += descriptors[i * 2 + 1] * size;\n"), (L3, "        size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n")],
}
B3 = """        u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
        u8 *source = *(u8 **)(inputs + i * 0x18);
        u8 *dest = (u8 *)result[i * 2];
"""
N3 = """        u8 *source;
        u8 *dest;
        size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
        source = *(u8 **)(inputs + i * 0x18);
        dest = (u8 *)result[i * 2];
"""
for k in list(REPL):
    REPL[k] = [x if x[0] != L3 else (B3, N3) for x in REPL[k]]
REPL["base2"] = [(B3, "        u32 size;\n" + N3)]
