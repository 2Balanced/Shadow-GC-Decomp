"""Wave 49 (r1): fn_8048A790, the parameters copied into locals (so they are numbered with the locals)."""
SCORE = ["fn_8048A790"]
H = "RwImage *fn_8048A790(RwImage *destImage, const RwImage *sourceImage) {\n"
H2 = "RwImage *fn_8048A790(RwImage *dstArg, const RwImage *srcArg) {\n"
DECL = "    s32 y;\n    s32 xStep;\n    s32 srcY;\n    s32 yStep;\n    s32 destWidth;\n    s32 destHeight;\n    RwRGBAReal color;\n"
D1 = "    RwImage *destImage = dstArg;\n"
D2 = "    const RwImage *sourceImage = srcArg;\n"
REPL = {}
lines = DECL.splitlines(True)
for pos in range(len(lines) + 1):
    for order, (a, b) in {"ds": (D1, D2), "sd": (D2, D1)}.items():
        new = "".join(lines[:pos]) + a + b + "".join(lines[pos:])
        REPL["p%d%s" % (pos, order)] = [(H, H2), (DECL, new)]
    for k, ins in {"d": D1, "s": D2}.items():
        new = "".join(lines[:pos]) + ins + "".join(lines[pos:])
        other = "srcArg" if k == "d" else "dstArg"
        rn = ("sourceImage", "srcArg") if k == "d" else ("destImage", "dstArg")
        REPL["p%d%s" % (pos, k)] = [(H, H2.replace(other, rn[0])), (DECL, new)]
