"""Wave 56 (R3): the 32-bit cases' row zero taken from the low word of a 64-bit local (so code
generation copies it into the offset: a successor the li frees in the first scheduling pass)."""
SCORE = ["fn_8049572C", "fn_804959C0"]
A1 = "            offset = 0;\n            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n"
A2 = "            offset = 0;\n            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n            line = dst + dstRow;\n"
D1 = "    case 32: {\n        RwInt32 offset;\n        RwInt32 srcRow;\n"
D2 = "    case 32: {\n        RwInt32 offset;\n        RwInt32 dstRow;\n"
EXPR = {
    "u": ("u64", "(u64)(u32)y << 32"),
    "s": ("s64", "(s64)y << 32"),
    "uz": ("u64", "(u64)(u32)y << 32 >> 32 << 32"),
}
REPL = {}
for k, (ty, e) in EXPR.items():
    for lf in (0, 1):
        for dpos in ("first", "last"):
            def mk(ln):
                off = "            wide = " + e + ";\n            offset = (RwInt32)wide;\n"
                rb = "            rowBase = tilesPerRow * (y >> 2);\n"
                lo = "            lineOffset = (y & 3) << 2;\n"
                li = "            line = " + ("src + srcRow" if ln == "srcRow" else "dst + dstRow") + ";\n"
                return off + rb + (li + lo if lf else lo + li)
            decl = "        " + ty + " wide;\n"
            if dpos == "first":
                d1 = D1.replace("    case 32: {\n", "    case 32: {\n" + decl)
                d2 = D2.replace("    case 32: {\n", "    case 32: {\n" + decl)
            else:
                d1 = D1 + decl
                d2 = D2 + decl
            REPL[k + ("_lf" if lf else "") + "_" + dpos] = [(D1, d1), (D2, d2), (A1, mk("srcRow")), (A2, mk("dstRow"))]
