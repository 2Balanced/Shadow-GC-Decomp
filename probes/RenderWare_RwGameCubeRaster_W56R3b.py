"""Wave 56 (R3): the 32-bit cases' row zero written as the low word of a 64-bit shift (code
generation makes the zero in a temporary and copies it into the offset: a successor the li frees
in the first scheduling pass), with and without `line` ahead of `lineOffset`."""
SCORE = ["fn_8049572C", "fn_804959C0"]
A1 = "            offset = 0;\n            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n"
A2 = "            offset = 0;\n            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n            line = dst + dstRow;\n"
ZEROS = {
    "sy": "(RwInt32)((s64)y << 32)",
    "uy": "(RwInt32)((u64)(u32)y << 32)",
    "ssr": "(RwInt32)((s64)srcRow << 32)",
    "sh": "(RwInt32)((s64)height << 32)",
}
REPL = {}
for k, z in ZEROS.items():
    for lf in (0, 1):
        def mk(a, ln):
            off = "            offset = " + z.replace("srcRow", ln) + ";\n"
            rb = "            rowBase = tilesPerRow * (y >> 2);\n"
            lo = "            lineOffset = (y & 3) << 2;\n"
            li = "            line = " + ("src + srcRow" if ln == "srcRow" else "dst + dstRow") + ";\n"
            return off + rb + (li + lo if lf else lo + li)
        REPL[k + ("_lf" if lf else "")] = [(A1, mk(A1, "srcRow")), (A2, mk(A2, "dstRow"))]
