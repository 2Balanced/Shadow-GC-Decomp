"""Wave 55 (R4): fn_8048A790 with the row written as row[x * 4 + i] (the pixel pointer a
strength-reduced induction variable) and the span end as an expression (a hoisted temporary):
fn_8048A96C matches; the standalone needs one more declared node (colsim: the cpPixels load or a
converted byte numbered among the declared locals). Block locals and kept copies."""
SCORE = ["fn_8048A790", "fn_8048A96C"]
PRAG = [("#pragma opt_propagation off\nRwImage *fn_8048A790", "RwImage *fn_8048A790"), ("#pragma opt_propagation reset\n", "")]
HEAD = """    s32 x;
    s32 srcX;
    s32 y;
    s32 xStep;
    s32 srcY;
    s32 yStep;
    s32 destWidth;
    s32 destHeight;
    s32 width;
    s32 height;
    RwRGBAReal color;

    destWidth = destImage->width;
    destHeight = destImage->height;
    srcY = 0;
    width = sourceImage->width;
    height = sourceImage->height;
    destImage->flags |= sourceImage->flags & 2;
    xStep = 65536.0f * ((f32)width / (f32)destWidth);
    yStep = 65536.0f * ((f32)height / (f32)destHeight);
    for (y = 0; y < destHeight; y++) {
"""
LOOP = """        srcX = 0;
        for (x = 0; x < destWidth; x++) {
            fn_8048A50C(sourceImage, srcX, srcX + xStep - 1, srcY, srcY + yStep - 1, &color);
            srcX += xStep;
            row[x * 4 + 0] = 255.0f * color.red + 0.5f;
            row[x * 4 + 1] = 255.0f * color.green + 0.5f;
            row[x * 4 + 2] = 255.0f * color.blue + 0.5f;
            row[x * 4 + 3] = 255.0f * color.alpha + 0.5f;
        }
        srcY += yStep;
    }
    return destImage;
"""
def body(decl, rowdef, head=HEAD, loop=LOOP):
    return "\n" + decl + head + rowdef + loop
B = {}
B["top"] = body("    u8 *row;\n", "        row = destImage->cpPixels + destImage->stride * y;\n")
B["blk"] = body("", "        u8 *row = destImage->cpPixels + destImage->stride * y;\n\n")
B["blkc"] = body("", "        u8 *const row = destImage->cpPixels + destImage->stride * y;\n\n")
B["blkbase"] = body("", "        u8 *base = destImage->cpPixels;\n        u8 *row = base + destImage->stride * y;\n\n")
B["blkbase2"] = body("", "        u8 *base;\n        u8 *row;\n\n        base = destImage->cpPixels;\n        row = base + destImage->stride * y;\n")
B["blkstride"] = body("", "        s32 stride = destImage->stride;\n        u8 *row = destImage->cpPixels + stride * y;\n\n")
B["blkoff"] = body("", "        s32 offset = destImage->stride * y;\n        u8 *row = destImage->cpPixels + offset;\n\n")
B["blkonly_base"] = body("", "        u8 *base = destImage->cpPixels;\n\n", loop=LOOP.replace("row[x * 4", "(base + destImage->stride * y)[x * 4"))
TOPD = "    u8 *row;\n"
TOPR = "        row = destImage->cpPixels + destImage->stride * y;\n"
def withbyte(decl, idx, typ):
    lp = LOOP
    old = "            row[x * 4 + %d] = 255.0f * " % idx
    comp = ["red", "green", "blue", "alpha"][idx]
    lp = lp.replace(old + "color.%s + 0.5f;\n" % comp, "            c = 255.0f * color.%s + 0.5f;\n            row[x * 4 + %d] = c;\n" % (comp, idx))
    return lp
for typ in ("u8", "s32", "u32"):
    for idx in range(4):
        # c declared at several positions in the declaration list
        for pos, anchor in (("first", "    s32 x;\n"), ("aftersrcx", "    s32 y;\n"), ("last", "    RwRGBAReal color;\n")):
            hd = HEAD.replace(anchor, "    %s c;\n" % typ + anchor) if pos != "last" else HEAD.replace(anchor, anchor + "    %s c;\n" % typ)
            B["byte_%s_%d_%s" % (typ, idx, pos)] = body(TOPD, TOPR, head=hd, loop=withbyte(None, idx, typ))
CALL0 = "            fn_8048A50C(sourceImage, srcX, srcX + xStep - 1, srcY, srcY + yStep - 1, &color);\n            srcX += xStep;\n"
def sx(loop, call):
    return loop.replace("        srcX = 0;\n", "").replace(CALL0, call)
def nodecl(head, *names):
    for n in names:
        head = head.replace("    s32 %s;\n" % n, "")
    return head
H1 = nodecl(HEAD, "srcX")
B["sx1"] = body(TOPD, TOPR, head=H1, loop=sx(LOOP, "            fn_8048A50C(sourceImage, x * xStep, x * xStep + xStep - 1, srcY, srcY + yStep - 1, &color);\n"))
B["sx2"] = body(TOPD, TOPR, head=H1, loop=sx(LOOP, "            fn_8048A50C(sourceImage, x * xStep, (x + 1) * xStep - 1, srcY, srcY + yStep - 1, &color);\n"))
B["sx3"] = body(TOPD, TOPR, head=H1, loop=sx(LOOP, "            fn_8048A50C(sourceImage, xStep * x, xStep * x + xStep - 1, srcY, srcY + yStep - 1, &color);\n"))
# srcY as y * yStep as well
H2 = nodecl(HEAD, "srcX", "srcY").replace("    srcY = 0;\n", "")
L2 = sx(LOOP, "            fn_8048A50C(sourceImage, x * xStep, x * xStep + xStep - 1, y * yStep, y * yStep + yStep - 1, &color);\n").replace("        srcY += yStep;\n", "")
B["sxy1"] = body(TOPD, TOPR, head=H2, loop=L2)
H3 = nodecl(HEAD, "srcY").replace("    srcY = 0;\n", "")
L3 = LOOP.replace("srcY, srcY + yStep - 1", "y * yStep, y * yStep + yStep - 1").replace("        srcY += yStep;\n", "")
B["sy1"] = body(TOPD, TOPR, head=H3, loop=L3)
PRAGS = ["opt_lifetimes off", "opt_dead_assignments off", "opt_common_subs off", "opt_loop_invariants off",
         "opt_pointer_analysis on", "opt_propagation off", "opt_strength_reduction off", "opt_dead_code off"]
import itertools as _it
PB = {}
_bodies = {"top": B["top"], "base": body("    u8 *row;\n    u8 *base;\n", "        base = destImage->cpPixels;\n        row = base + destImage->stride * y;\n")}
for bn, bv in _bodies.items():
    for r in (1, 2):
        for combo in _it.combinations(PRAGS, r):
            PB["pg_%s_%s" % (bn, "+".join(p.split()[0][4:] + p.split()[1] for p in combo))] = (bv, combo)
import re as _re
_src = open("src/RenderWare/RwImageResample.c", encoding="utf-8").read()
_m = _re.search(r"#pragma opt_propagation off\r?\nRwImage \*fn_8048A790\(.*?\n\}\r?\n#pragma opt_propagation reset\r?\n", _src, _re.S)
OLD = _m.group(0)
NL = "\r\n" if "\r\n" in OLD else "\n"
SIG = "RwImage *fn_8048A790(RwImage *destImage, const RwImage *sourceImage) {"
def fn(v, po):
    t = SIG + v + "}\n"
    if po:
        t = "#pragma opt_propagation off\n" + t + "#pragma opt_propagation reset\n"
    return t.replace("\n", NL)
REPL = {k: [(OLD, fn(v, 0))] for k, v in B.items()}
REPL.update({k + "_po": [(OLD, fn(v, 1))] for k, v in B.items()})

for _bn in ("blkstride", "blkbase", "blkoff", "blkbase2", "byte_s32_3_last", "byte_u8_0_last", "byte_s32_0_aftersrcx", "byte_u8_3_aftersrcx"):
    for _p in ("opt_lifetimes off", "opt_dead_assignments off", "opt_common_subs off", "opt_loop_invariants off", "opt_pointer_analysis on"):
        PB["pg2_%s_%s" % (_bn, _p.split()[0][4:])] = (B[_bn], (_p,))
_COMP = ["red", "green", "blue", "alpha"]
def _st(i):
    return "            row[x * 4 + %d] = 255.0f * color.%s + 0.5f;\n" % (i, _COMP[i])
for _typ in ("u8", "s32"):
    for _i in range(3):
        _j = _i + 1
        _new = ("            c = 255.0f * color.%s + 0.5f;\n" % _COMP[_i]) + _st(_j) + ("            row[x * 4 + %d] = c;\n" % _i)
        for _pos, _anc in (("first", "    s32 x;\n"), ("aftersrcx", "    s32 y;\n"), ("last", "    s32 height;\n")):
            _hd = HEAD.replace(_anc, ("    %s c;\n" % _typ + _anc) if _pos != "last" else (_anc + "    %s c;\n" % _typ))
            B["xc_%s_%d_%s" % (_typ, _i, _pos)] = body(TOPD, TOPR, head=_hd, loop=LOOP.replace(_st(_i) + _st(_j), _new))
            PB["xc_%s_%d_%s" % (_typ, _i, _pos)] = (B["xc_%s_%d_%s" % (_typ, _i, _pos)], ())
_C0 = "            fn_8048A50C(sourceImage, srcX, srcX + xStep - 1, srcY, srcY + yStep - 1, &color);\n"
_V = {
 "ib_end": ("", "            s32 srcXEnd = srcX + xStep - 1;\n\n            fn_8048A50C(sourceImage, srcX, srcXEnd, srcY, srcY + yStep - 1, &color);\n"),
 "fn_end": ("    s32 srcXEnd;\n", "            srcXEnd = srcX + xStep - 1;\n            fn_8048A50C(sourceImage, srcX, srcXEnd, srcY, srcY + yStep - 1, &color);\n"),
 "ib_col": ("", None),
}
for _k, (_d, _c) in _V.items():
    if _c is None:
        continue
    for _pos in ("first", "last"):
        _hd = HEAD if not _d else (HEAD.replace("    s32 x;\n", _d + "    s32 x;\n") if _pos == "first" else HEAD.replace("    s32 height;\n", "    s32 height;\n" + _d))
        if not _d and _pos == "last":
            continue
        for _pg in ((), ("opt_lifetimes off",), ("opt_dead_assignments off",), ("opt_common_subs off",)):
            PB["e_%s_%s_%s" % (_k, _pos, "".join(p.split()[0][4:] for p in _pg))] = (body(TOPD, TOPR, head=_hd, loop=LOOP.replace(_C0, _c)), _pg)
_L3 = LOOP.replace("        for (x = 0; x < destWidth; x++) {\n", "        for (x = 0; x < destWidth; x++) {\n            pixel = row + x * 4;\n")
for _i in range(4):
    _L3 = _L3.replace("row[x * 4 + %d]" % _i, "pixel[%d]" % _i)
_L3b = _L3.replace("            pixel = row + x * 4;\n", "").replace("            pixel[0] =", "            pixel = row + x * 4;\n            pixel[0] =")
for _dn, _d in (("prb", "    u8 *pixel;\n    u8 *row;\n    u8 *base;\n"), ("rpb", "    u8 *row;\n    u8 *pixel;\n    u8 *base;\n"), ("pr", "    u8 *pixel;\n    u8 *row;\n")):
    _rd = "        base = destImage->cpPixels;\n        row = base + destImage->stride * y;\n" if "base" in _d else TOPR
    for _ln, _l in (("a", _L3), ("b", _L3b)):
        for _pg in ((), ("opt_propagation off",)):
            PB["p3_%s_%s_%s" % (_dn, _ln, "po" if _pg else "")] = (body(_d, _rd, loop=_l), _pg)
def fnp(v, combo):
    t = SIG + v + "}\n"
    t = "".join("#pragma %s\n" % c for c in combo) + t + "".join("#pragma %s reset\n" % c.split()[0] for c in combo)
    return t.replace("\n", NL)
REPL.update({k: [(OLD, fnp(v, c))] for k, (v, c) in PB.items()})
