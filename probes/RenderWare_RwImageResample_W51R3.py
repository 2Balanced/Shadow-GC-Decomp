"""Wave 51 (R3): fn_8048A790 (RwImageResample) as a wrapper over an inline body: the parameters
and locals become expansion locals, numbered (and coloured) in another order."""
import itertools, os
SCORE = ["fn_8048A790", "fn_8048A96C"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwImageResample.c"),
            encoding="utf-8").read().replace("\r\n", "\n")
SIG = "RwImage *fn_8048A790(RwImage *destImage, const RwImage *sourceImage) {\n"
DECL = "    s32 y;\n    s32 xStep;\n    s32 srcY;\n    s32 yStep;\n    s32 destWidth;\n    s32 destHeight;\n    RwRGBAReal color;\n"
END = "        srcY += yStep;\n    }\n    return destImage;\n}\n"
assert SIG in _src and DECL in _src and END in _src
WR = "\nRwImage *fn_8048A790(RwImage *destImage, const RwImage *sourceImage) {\n    return ImageResample(destImage, sourceImage);\n}\n"
INL = "static inline RwImage *ImageResample(RwImage *destImage, const RwImage *sourceImage) {\n"
REPL = {"base": [], "wrap": [(SIG, INL), (END, END + WR)]}
DL = DECL.splitlines(True)
for perm in itertools.permutations(range(6)):
    REPL["w" + "".join(map(str, perm))] = [(SIG, INL), (END, END + WR), (DECL, "".join(DL[i] for i in perm) + DL[6])]
BL = ["        u8 *pixel;\n", "        s32 srcYEnd;\n", "        s32 x;\n", "        s32 srcX;\n"]
BD = "".join(BL)
assert BD in _src
REPL2 = {}
for fp in ("543210", "054321", "504321", "534210", "543201"):
    for bp in itertools.permutations(range(4)):
        REPL2["f%s_b%s" % (fp, "".join(map(str, bp)))] = [(SIG, INL), (END, END + WR),
            (DECL, "".join(DL[int(i)] for i in fp) + DL[6]), (BD, "".join(BL[i] for i in bp))]
for perm in itertools.permutations(range(6)):
    REPL2["g%s" % "".join(map(str, perm))] = [(SIG, INL), (END, END + WR),
        (DECL, "".join(DL[i] for i in perm) + DL[6]), (BD, "".join(BL[i] for i in (3, 2, 1, 0)))]
REPL = REPL2
REPL["fc"] = REPL["f543210_b0213"] + [("        if (!fn_8048A790(dstImage, tmpImage)) {", "        if (!ImageResample(dstImage, tmpImage)) {"),
                                    ("    } else if (!fn_8048A790(dstImage, srcImage)) {", "    } else if (!ImageResample(dstImage, srcImage)) {")]
