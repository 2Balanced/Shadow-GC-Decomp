"""Wave 53 (R5): fn_80465ED4 - the copy loop's size as a later web of a dead function local (bytes, headerBytes)."""
SCORE = ["fn_80465ED4"]
L = "        u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n"
DEST = "        u8 *dest = (u8 *)result[i * 2];\n"
USE = "memcpy(dest, source, size);\n                dest += size;\n            }\n            source += size;"
REPL = {}
for var in ("bytes", "headerBytes"):
    use = [(USE, USE.replace("size", var))]
    REPL[var + "_direct"] = [(L, ""), (DEST, DEST + "        %s = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n" % var)] + use
    REPL[var + "_ptr"] = [(L, "        u32 *ps = &%s;\n" % var), (DEST, DEST + "        *ps = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n")] + use
    REPL[var + "_ptruse"] = [(L, "        u32 *ps = &%s;\n" % var), (DEST, DEST + "        *ps = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n"),
                             (USE, USE.replace("size", "*ps"))]
