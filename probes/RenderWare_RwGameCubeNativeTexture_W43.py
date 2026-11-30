"""Wave 43 (w5): fn_8049988C, the stream's filter byte."""
SCORE = ["fn_8049988C"]
L1 = "    texture->filterAddressing = (header.filterAddressing & 0xFF) | (texture->filterAddressing & ~0xFF);\n"
REPL = {
    "shl": [(L1, "    texture->filterAddressing = ((header.filterAddressing << 24) >> 24) | (texture->filterAddressing & ~0xFF);\n")],
    "shl2": [(L1, "    texture->filterAddressing = (texture->filterAddressing & ~0xFF) | ((header.filterAddressing << 24) >> 24);\n")],
    "mod": [(L1, "    texture->filterAddressing = (header.filterAddressing % 256) | (texture->filterAddressing & ~0xFF);\n")],
    "shr": [(L1, "    texture->filterAddressing = (header.filterAddressing & 0xFF) | ((texture->filterAddressing >> 8) << 8);\n")],
    "shr2": [(L1, "    texture->filterAddressing = ((texture->filterAddressing >> 8) << 8) | (header.filterAddressing & 0xFF);\n")],
    "sub": [(L1, "    texture->filterAddressing = (header.filterAddressing & 0xFF) | (texture->filterAddressing - (texture->filterAddressing & 0xFF));\n")],
    "and2": [(L1, "    texture->filterAddressing = (header.filterAddressing & 0xFF) | (texture->filterAddressing & ~0xFF & ~0xFF);\n")],
    "notmask": [(L1, "    texture->filterAddressing = (header.filterAddressing & 0xFF) | (texture->filterAddressing & ~(RwUInt32)0xFF);\n")],
    "s32": [(L1, "    texture->filterAddressing = ((RwInt32)header.filterAddressing & 0xFF) | (texture->filterAddressing & ~0xFF);\n")],
    "u16": [(L1, "    texture->filterAddressing = (RwUInt8)(RwUInt16)header.filterAddressing | (texture->filterAddressing & ~0xFF);\n")],
}
