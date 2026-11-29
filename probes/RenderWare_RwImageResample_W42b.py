# Wave 42 probes for RenderWare/RwImageResample: fn_8048A790 (RwImageResample).
# Retail computes the span ends as srcY + (yStep - 1) (addi, then add) inside the loops; GC/2.7
# reassociates the written sum to (yStep + srcY) - 1.  Spellings of the sum and of the step types.
import os as _os
_src = open(_os.path.join(_os.path.dirname(__file__), "..", "src", "RenderWare", "RwImageResample.c"),
            encoding="utf-8").read()
_a = _src.index("RwImage *fn_8048A790(")
_b = _src.index("/* RwImageCreateResample", _a)
OLD = _src[_a:_b]
NL = chr(10)

E = "        s32 srcYEnd = srcY + (yStep - 1);\n"
X = "            fn_8048A50C(sourceImage, srcX, srcX + (xStep - 1), srcY, srcYEnd, &color);\n"

def V(*pairs):
    t = OLD
    for o, n in pairs:
        assert o in t, o
        t = t.replace(o, n, 1)
    return [(OLD, t)]

REPL = {
    "base": [],
    "u32step": V(("    s32 xStep;\n    s32 yStep;\n", "    u32 xStep;\n    u32 yStep;\n")),
    "u32all": V(("    s32 xStep;\n    s32 yStep;\n", "    u32 xStep;\n    u32 yStep;\n"),
                ("    s32 srcY = 0;\n", "    u32 srcY = 0;\n"),
                ("        s32 srcX = 0;\n", "        u32 srcX = 0;\n")),
    "plus": V((E, "        s32 srcYEnd = srcY + yStep - 1;\n"),
              (X, "            fn_8048A50C(sourceImage, srcX, srcX + xStep - 1, srcY, srcYEnd, &color);\n")),
    "minus1": V((E, "        s32 srcYEnd = srcY - (1 - yStep);\n"),
                (X, "            fn_8048A50C(sourceImage, srcX, srcX - (1 - xStep), srcY, srcYEnd, &color);\n")),
    "neg": V((E, "        s32 srcYEnd = srcY + (yStep + -1);\n"),
             (X, "            fn_8048A50C(sourceImage, srcX, srcX + (xStep + -1), srcY, srcYEnd, &color);\n")),
    "uone": V((E, "        s32 srcYEnd = srcY + (yStep - 1U);\n"),
              (X, "            fn_8048A50C(sourceImage, srcX, srcX + (xStep - 1U), srcY, srcYEnd, &color);\n")),
    "cast": V((E, "        s32 srcYEnd = srcY + (s32)(yStep - 1);\n"),
              (X, "            fn_8048A50C(sourceImage, srcX, srcX + (s32)(xStep - 1), srcY, srcYEnd, &color);\n")),
    "sep": V((E, "        s32 srcYEnd = yStep - 1;\n"),
             ("        s32 srcX = 0;\n        s32 x;\n\n", "        s32 srcX = 0;\n        s32 x;\n\n        srcYEnd += srcY;\n"),
             (X, "            s32 srcXEnd = xStep - 1;\n\n            srcXEnd += srcX;\n            fn_8048A50C(sourceImage, srcX, srcXEnd, srcY, srcYEnd, &color);\n")),
    "u32m1": V(("    s32 xStep;\n    s32 yStep;\n", "    u32 xStep;\n    u32 yStep;\n"),
               (E, "        s32 srcYEnd = srcY + (s32)(yStep - 1);\n"),
               (X, "            fn_8048A50C(sourceImage, srcX, srcX + (s32)(xStep - 1), srcY, srcYEnd, &color);\n")),
}
SCORE = ["fn_8048A790"]

# Round 2: with "plus", every declaration order of the six outer locals (assigned in source order).
import itertools as _it
_PL = V((E, "        s32 srcYEnd = srcY + yStep - 1;\n"),
        (X, "            fn_8048A50C(sourceImage, srcX, srcX + xStep - 1, srcY, srcYEnd, &color);\n"))[0][1]
_DECL_OLD = """    s32 destWidth = destImage->width;
    s32 destHeight = destImage->height;
    s32 srcY = 0;
    s32 xStep;
    s32 yStep;
    s32 y;
    RwRGBAReal color;

"""
assert _DECL_OLD in _PL
OUTER = {}
for perm in _it.permutations(["destWidth", "destHeight", "srcY", "xStep", "yStep", "y"]):
    decl = "".join("    s32 %s;\n" % v for v in perm) + "    RwRGBAReal color;\n\n"
    decl += "    destWidth = destImage->width;\n    destHeight = destImage->height;\n    srcY = 0;\n"
    OUTER["d_" + "".join(v[0] + v[-1] for v in perm)] = [(OLD, _PL.replace(_DECL_OLD, decl))]
REPL.update(OUTER)

# Round 3: the inner locals (order, scope, the row end inline in the call) with the best outer order.
_OUT = "".join("    s32 %s;\n" % v for v in ["y", "xStep", "srcY", "yStep", "destHeight", "destWidth"])
_HDR = "RwImage *fn_8048A790(RwImage *destImage, const RwImage *sourceImage) {\n"
_INIT = "    destWidth = destImage->width;\n    destHeight = destImage->height;\n    srcY = 0;\n"
_MID = """    destImage->flags |= sourceImage->flags & 2;
    xStep = 65536.0f * ((f32)sourceImage->width / (f32)destWidth);
    yStep = 65536.0f * ((f32)sourceImage->height / (f32)destHeight);
    for (y = 0; y < destHeight; y++) {
"""
_TYPES = {"srcYEnd": "s32", "pixel": "u8 *", "srcX": "s32", "x": "s32"}
def _d(v):
    t = _TYPES[v]
    return t + (" " if not t.endswith("*") else "") + v + ";\n"
_INNER_ASSIGN = """pixel = destImage->cpPixels + destImage->stride * y;
srcX = 0;

"""
def _body(order, scope, inline):
    names = [v for v in order if not (inline and v == "srcYEnd")]
    s = _HDR + _OUT + "    RwRGBAReal color;\n"
    if scope == "f":
        s += "".join("    " + _d(v) for v in names)
    s += "\n" + _INIT + _MID
    if scope == "b":
        s += "".join("        " + _d(v) for v in names) + "\n"
    if not inline:
        s += "        srcYEnd = srcY + yStep - 1;\n"
    s += "        pixel = destImage->cpPixels + destImage->stride * y;\n        srcX = 0;\n"
    s += "        for (x = 0; x < destWidth; x++) {\n"
    s += "            fn_8048A50C(sourceImage, srcX, srcX + xStep - 1, srcY, %s, &color);\n" % ("srcY + yStep - 1" if inline else "srcYEnd")
    s += """            srcX += xStep;
            pixel[0] = 255.0f * color.red + 0.5f;
            pixel[1] = 255.0f * color.green + 0.5f;
            pixel[2] = 255.0f * color.blue + 0.5f;
            pixel[3] = 255.0f * color.alpha + 0.5f;
            pixel += 4;
        }
        srcY += yStep;
    }
    return destImage;
}

"""
    return s
for perm in _it.permutations(["srcYEnd", "pixel", "srcX", "x"]):
    for scope in ("b", "f"):
        for inline in (False, True):
            if inline and perm[0] != "srcYEnd":
                continue
            nm = "i_" + scope + ("I" if inline else "N") + "_" + "".join(v[:2] for v in perm)
            REPL[nm] = [(OLD, _body(perm, scope, inline))]
