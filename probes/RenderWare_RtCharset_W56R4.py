"""Wave 56 (R4): fn_8047832C. Retail colours the per-character clipping values (top..v1) before
the loop-carried walkers (they get r4-r11, the walkers saved registers): pass 2 pushes the walkers
first, so the clipping values must be numbered above them, i.e. locals of an expanded inline."""
import os
SCORE = ["fn_8047832C"]
_o = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RtCharset.c"), encoding="utf-8").read().replace("\r\n", "\n")
A = _o.index("#pragma opt_strength_reduction off\ns32 fn_8047832C(")
E = _o.index("#pragma opt_strength_reduction reset\n", A)
FN = _o[A:E]
BODY_OLD = FN[FN.index("        s32 c;\n        s32 top;"):FN.index("        {\n            RwIm2DVertex *v = (RwIm2DVertex *)((u8 *)vertices + offset);")]

# V1: clipping, texture coordinates and positions in an inline returning 0 when clipped.
INL1 = """static inline RwBool CharsetQuadSet(RtCharsetDesc *desc, RwIm2DVertex *vertex, s32 c, s32 left, s32 top,
                                     s32 width, s32 height, f32 recipWidth, f32 recipHeight,
                                     f32 halfTexelU, f32 halfTexelV) {
    s32 bottom;
    s32 right;
    s32 u0;
    s32 v0;
    s32 u1;
    s32 v1;
    s32 tile;
    s32 column;

    bottom = top + desc->height;
    right = left + desc->width;
    if (top >= height || bottom <= 0 || left >= width || right <= 0) {
        return 0;
    }
    tile = (u32)(c - 32) / desc->tile_width;
    column = (c - 32) - tile * desc->tile_width;
    u0 = column * desc->width_internal;
    v0 = tile * desc->height_internal;
    u1 = u0 + desc->width;
    v1 = v0 + desc->height;
    if (top < 0) {
        v0 -= top;
        top = 0;
    }
    if (bottom > height - 1) {
        bottom = height - 1;
        v1 = v0 + (bottom - top);
    }
    if (left < 0) {
        u0 -= left;
        left = 0;
    }
    if (right > width - 1) {
        right = width - 1;
        u1 = u0 + (right - left);
    }
    {
        f32 tu0 = recipWidth * (f32)u0 + halfTexelU;
        f32 tv0 = recipHeight * (f32)v0 + halfTexelV;
        f32 tv1 = recipHeight * (f32)v1 + halfTexelV;
        f32 tu1 = recipWidth * (f32)u1 + halfTexelU;

        vertex[0].u = tu0;
        vertex[0].v = tv0;
        vertex[1].u = tu0;
        vertex[1].v = tv1;
        vertex[2].u = tu1;
        vertex[2].v = tv1;
        vertex[3].u = tu1;
        vertex[3].v = tv0;
    }
    vertex[0].x = (f32)left;
    vertex[0].y = (f32)top;
    vertex[1].x = (f32)left;
    vertex[1].y = (f32)bottom;
    vertex[2].x = (f32)right;
    vertex[2].y = (f32)bottom;
    vertex[3].x = (f32)right;
    vertex[3].y = (f32)top;
    return 1;
}

"""
BODY1 = """        s32 c;

        if (lbl_805EDE70 == (c = *str)) {
            continue;
        }
        if (!CharsetQuadSet(&desc, vertex, c, x + desc.width * i, y, width, height, recipWidth, recipHeight,
                            halfTexelU, halfTexelV)) {
            continue;
        }
"""
def mk(inl, body, pre=""):
    return [(FN, pre + inl + FN.replace(BODY_OLD, body))]

REPL = {
    "cur": [],
    "inl1": mk(INL1, BODY1),
}
# argument order variants: top before left
INL1b = INL1.replace("s32 c, s32 left, s32 top,", "s32 c, s32 top, s32 left,")
BODY1b = BODY1.replace("c, x + desc.width * i, y, width", "c, y, x + desc.width * i, width")
REPL["inl1b"] = mk(INL1b, BODY1b)
# i and x passed, left computed inside
INL1c = INL1.replace("s32 c, s32 left, s32 top,", "s32 c, s32 i, s32 x, s32 top,").replace(
    "    s32 bottom;\n    s32 right;\n", "    s32 bottom;\n    s32 left;\n    s32 right;\n").replace(
    "    bottom = top + desc->height;\n", "    bottom = top + desc->height;\n    left = x + desc->width * i;\n")
BODY1c = BODY1.replace("c, x + desc.width * i, y, width", "c, i, x, y, width")
REPL["inl1c"] = mk(INL1c, BODY1c)

# V2: the clipping values declared at the top of the function, ahead of everything (highest index).
DECL_IN = """        s32 c;
        s32 top;
        s32 bottom;
        s32 left;
        s32 right;
        s32 u0;
        s32 v0;
        s32 u1;
        s32 v1;
        s32 tile;
        s32 column;

"""
HEAD = "    RtCharsetDesc desc;\n    s32 height;\n"
def mk2(decl_top, pos="first"):
    f = FN.replace(DECL_IN, "")
    if pos == "first":
        f = f.replace(HEAD, decl_top + HEAD)
    elif pos == "afterb":
        f = f.replace("    s32 b;\n\n    fn_80478AE8", "    s32 b;\n" + decl_top + "\n    fn_80478AE8")
    return [(FN, f)]
D_ALL = DECL_IN.replace("        ", "    ").replace("\n\n", "\n")
REPL["top_first"] = mk2(D_ALL)
REPL["top_afterb"] = mk2(D_ALL, "afterb")
D_NOC = D_ALL.replace("    s32 c;\n", "")
REPL["top_first_cin"] = [(FN, FN.replace(DECL_IN, "        s32 c;\n\n").replace(HEAD, D_NOC + HEAD))]

# V3: top_first with the walkers declared in retail's colouring order.
TF = REPL["top_first"][0][1]
WALK_OLD = """    s32 width;
    RwIm2DVertex *vertex;
    s32 count;
    s32 i;
    s32 numVertices;
    s32 offset;
    const char *str;
    u16 *idx;
    s32 b;
"""
assert WALK_OLD in TF
W = {"w": "    s32 width;\n", "v": "    RwIm2DVertex *vertex;\n", "c": "    s32 count;\n", "i": "    s32 i;\n",
     "n": "    s32 numVertices;\n", "o": "    s32 offset;\n", "s": "    const char *str;\n", "x": "    u16 *idx;\n",
     "b": "    s32 b;\n"}
def walk(order, base=None):
    t = base if base is not None else TF
    return [(FN, t.replace(WALK_OLD, "".join(W[k] for k in order)))]
for order in ("vnbxwios c", "cvnbxwios", "vnbxwiosc", "vcnbxwios"):
    REPL["w_" + order.replace(" ", "")] = walk(order.replace(" ", ""))

# V4: body declaration order (top of the function) and the character's type, on w_vnbxwiosc.
WB = walk("vnbxwiosc")[0][1]
BODY_DECL_OLD = D_ALL
assert BODY_DECL_OLD in WB
BD = {"c": "    s32 c;\n", "C": "    s8 c;\n", "K": "    char c;\n", "t": "    s32 top;\n", "B": "    s32 bottom;\n",
      "l": "    s32 left;\n", "r": "    s32 right;\n", "u": "    s32 u0;\n", "v": "    s32 v0;\n", "U": "    s32 u1;\n",
      "V": "    s32 v1;\n", "T": "    s32 tile;\n", "o": "    s32 column;\n"}
def body(order, src=None):
    t = src if src is not None else WB
    return [(FN, t.replace(BODY_DECL_OLD, "".join(BD[k] for k in order)))]
for order in ("ltrBcuUVTvo", "ltrBCuUVTvo", "ltrBKuUVTvo", "ctBlruvUVTo", "CtBlruvUVTo", "ltrBcuUVvTo"):
    REPL["b_" + order] = body(order)

# V5: no variable for the character: *str read in the test and in the tile (one CSE'd load).
def noc(src):
    t = src.replace("    s32 c;\n", "").replace("    s8 c;\n", "")
    t = t.replace("        if (lbl_805EDE70 == (c = *str)) {", "        if (lbl_805EDE70 == *str) {")
    t = t.replace("tile = (u32)(c - 32) / desc.tile_width;", "tile = (u32)(*str - 32) / desc.tile_width;")
    t = t.replace("column = (c - 32) - tile * desc.tile_width;", "column = (*str - 32) - tile * desc.tile_width;")
    return t
for k in ("w_vnbxwiosc", "b_ltrBcuUVTvo", "b_ctBlruvUVTo", "top_first"):
    REPL["noc_" + k] = [(FN, noc(REPL[k][0][1]))]

# V6: strength reduction ON, the walkers written as indexing (string[i], vertices[numVertices],
# indices[...]): retail's walking copies would then be the reducer's induction variables (back-end
# temporaries, numbered above every declared local).
HEAD6 = """s32 fn_8047832C(const char *string, s32 length, RtCharset *charSet, s32 x, s32 y, RwIm2DVertex *vertices,
                u16 *indices, u16 base, RwBool hideSpaces) {
%(decl)s
    fn_80478AE8(&desc, &height);
    recipHeight = 1.0f / (f32)charSet->height;
    recipWidth = 1.0f / (f32)charSet->width;
    {
        RwRaster *fb = RWSRCGLOBAL(curCamera)->frameBuffer;

        height = fb->height;
        width = fb->width;
    }
    z = RWSRCGLOBAL(zBufferNear);
    halfTexelV = recipHeight * 0.5f;
    halfTexelU = recipWidth * 0.5f;
    if (!hideSpaces) {
        lbl_805EDE70 = 0;
    }
%(init)s
    for (i = 0; (u32)i < (u32)length; i++) {
%(bdecl)s
        if (lbl_805EDE70 == %(ch)s) {
            continue;
        }
        top = y;
        bottom = y + desc.height;
        left = x + desc.width * i;
        right = left + desc.width;
        if (top >= height || bottom <= 0 || left >= width || right <= 0) {
            continue;
        }
        tile = (u32)(%(ch)s - 32) / desc.tile_width;
        column = (%(ch)s - 32) - tile * desc.tile_width;
        u0 = column * desc.width_internal;
        v0 = tile * desc.height_internal;
        u1 = u0 + desc.width;
        v1 = v0 + desc.height;
        if (top < 0) {
            v0 -= top;
            top = 0;
        }
        if (bottom > height - 1) {
            bottom = height - 1;
            v1 = v0 + (bottom - top);
        }
        if (left < 0) {
            u0 -= left;
            left = 0;
        }
        if (right > width - 1) {
            right = width - 1;
            u1 = u0 + (right - left);
        }
        {
            f32 tu0 = recipWidth * (f32)u0 + halfTexelU;
            f32 tv0 = recipHeight * (f32)v0 + halfTexelV;
            f32 tv1 = recipHeight * (f32)v1 + halfTexelV;
            f32 tu1 = recipWidth * (f32)u1 + halfTexelU;

            vertex[0].u = tu0;
            vertex[0].v = tv0;
            vertex[1].u = tu0;
            vertex[1].v = tv1;
            vertex[2].u = tu1;
            vertex[2].v = tv1;
            vertex[3].u = tu1;
            vertex[3].v = tv0;
        }
        vertex[0].x = (f32)left;
        vertex[0].y = (f32)top;
        vertex[1].x = (f32)left;
        vertex[1].y = (f32)bottom;
        vertex[2].x = (f32)right;
        vertex[2].y = (f32)bottom;
        vertex[3].x = (f32)right;
        vertex[3].y = (f32)top;
%(zc)s
%(idx)s
%(inc)s
    }
    return count;
}
"""
DECL6 = """    RtCharsetDesc desc;
    s32 height;
    f32 recipHeight;
    f32 recipWidth;
    f32 halfTexelV;
    f32 halfTexelU;
    f32 z;
    s32 width;
    RwIm2DVertex *vertex;
    s32 count;
    s32 i;
    s32 numVertices;
"""
BDECL6 = """        s32 top;
        s32 bottom;
        s32 left;
        s32 right;
        s32 u0;
        s32 v0;
        s32 u1;
        s32 v1;
        s32 tile;
        s32 column;
"""
INIT6 = """    vertex = vertices;
    count = 0;
    numVertices = 0;"""
ZC_ARR = """        vertices[numVertices].z = z;
        vertices[numVertices].emissiveColor.red = 255;
        vertices[numVertices].emissiveColor.green = 255;
        vertices[numVertices].emissiveColor.blue = 255;
        vertices[numVertices].emissiveColor.alpha = 255;
        vertices[numVertices + 1].z = z;
        vertices[numVertices + 1].emissiveColor.red = 255;
        vertices[numVertices + 1].emissiveColor.green = 255;
        vertices[numVertices + 1].emissiveColor.blue = 255;
        vertices[numVertices + 1].emissiveColor.alpha = 255;
        vertices[numVertices + 2].z = z;
        vertices[numVertices + 2].emissiveColor.red = 255;
        vertices[numVertices + 2].emissiveColor.green = 255;
        vertices[numVertices + 2].emissiveColor.blue = 255;
        vertices[numVertices + 2].emissiveColor.alpha = 255;
        vertices[numVertices + 3].z = z;
        vertices[numVertices + 3].emissiveColor.red = 255;
        vertices[numVertices + 3].emissiveColor.green = 255;
        vertices[numVertices + 3].emissiveColor.blue = 255;
        vertices[numVertices + 3].emissiveColor.alpha = 255;"""
IDX_ARR = """        indices[count * 6 + 0] = base + numVertices;
        indices[count * 6 + 1] = base + numVertices + 1;
        indices[count * 6 + 2] = base + numVertices + 2;
        indices[count * 6 + 3] = base + numVertices;
        indices[count * 6 + 4] = base + numVertices + 2;
        indices[count * 6 + 5] = base + numVertices + 3;"""
INC6 = """        vertex += 4;
        numVertices += 4;
        count++;"""
def v6(decl=DECL6, init=INIT6, bdecl=BDECL6, ch="string[i]", zc=ZC_ARR, idx=IDX_ARR, inc=INC6, sr=True):
    t = HEAD6 % dict(decl=decl, init=init, bdecl=bdecl, ch=ch, zc=zc, idx=idx, inc=inc)
    if not sr:
        t = "#pragma opt_strength_reduction off\n" + t
    return [(FN, t)]
REPL["sr_a"] = v6()
REPL["sr_a_off"] = v6(sr=False)
# indices walked by a pointer and the base as an int
IDX_P = """        idx[0] = b;
        idx[1] = b + 1;
        idx[2] = b + 2;
        idx[3] = b;
        idx[4] = b + 2;
        idx[5] = b + 3;
        b += 4;
        idx += 6;"""
REPL["sr_b"] = v6(decl=DECL6 + "    u16 *idx;\n    s32 b;\n", init=INIT6 + "\n    idx = indices;\n    b = base;", idx=IDX_P)
IDX_C = IDX_ARR.replace("base + numVertices", "base + count * 4")
REPL["sr_c"] = v6(idx=IDX_C)

# V7: the half texel products with the constant first (retail: fmuls rD, recip, half).
def half(t):
    return t.replace("halfTexelV = recipHeight * 0.5f;", "halfTexelV = 0.5f * recipHeight;").replace(
        "halfTexelU = recipWidth * 0.5f;", "halfTexelU = 0.5f * recipWidth;")
for k in ("cur", "noc_w_vnbxwiosc"):
    REPL["h_" + k] = [(FN, half(REPL[k][0][1] if REPL[k] else FN))]

# V8: float set-up statement orders (retail: fmuls rD, recip, half for both products).
NB = REPL["noc_w_vnbxwiosc"][0][1]
SETUP = """    recipHeight = 1.0f / (f32)charSet->height;
    recipWidth = 1.0f / (f32)charSet->width;
    {
        RwRaster *fb = RWSRCGLOBAL(curCamera)->frameBuffer;

        height = fb->height;
        width = fb->width;
    }
    z = RWSRCGLOBAL(zBufferNear);
    halfTexelV = recipHeight * 0.5f;
    halfTexelU = recipWidth * 0.5f;
"""
assert SETUP in NB
FB = """    {
        RwRaster *fb = RWSRCGLOBAL(curCamera)->frameBuffer;

        height = fb->height;
        width = fb->width;
    }
"""
S_A = """    recipHeight = 1.0f / (f32)charSet->height;
    halfTexelV = recipHeight * 0.5f;
    recipWidth = 1.0f / (f32)charSet->width;
    halfTexelU = recipWidth * 0.5f;
""" + FB + "    z = RWSRCGLOBAL(zBufferNear);\n"
S_B = """    recipHeight = 1.0f / (f32)charSet->height;
    recipWidth = 1.0f / (f32)charSet->width;
    halfTexelV = recipHeight * 0.5f;
    halfTexelU = recipWidth * 0.5f;
""" + FB + "    z = RWSRCGLOBAL(zBufferNear);\n"
S_C = """    halfTexelV = (recipHeight = 1.0f / (f32)charSet->height) * 0.5f;
    halfTexelU = (recipWidth = 1.0f / (f32)charSet->width) * 0.5f;
""" + FB + "    z = RWSRCGLOBAL(zBufferNear);\n"
for n, s in (("fa", S_A), ("fb", S_B), ("fc", S_C)):
    REPL[n] = [(FN, NB.replace(SETUP, s))]

# V9: the reciprocals as expressions (no variables): the products' operand order.
def norecip(t):
    t = t.replace("    f32 recipHeight;\n    f32 recipWidth;\n", "")
    t = t.replace("    recipHeight = 1.0f / (f32)charSet->height;\n    recipWidth = 1.0f / (f32)charSet->width;\n", "")
    t = t.replace("recipHeight", "(1.0f / (f32)charSet->height)").replace("recipWidth", "(1.0f / (f32)charSet->width)")
    return t
REPL["fd"] = [(FN, norecip(NB))]

# V10: half a texel as a division by two.
REPL["fe"] = [(FN, NB.replace("halfTexelV = recipHeight * 0.5f;", "halfTexelV = recipHeight / 2.0f;").replace("halfTexelU = recipWidth * 0.5f;", "halfTexelU = recipWidth / 2.0f;"))]
REPL["ff"] = [(FN, NB.replace("halfTexelV = recipHeight * 0.5f;", "halfTexelV = 0.5f / (f32)charSet->height;").replace("halfTexelU = recipWidth * 0.5f;", "halfTexelU = 0.5f / (f32)charSet->width;"))]

# V11 (on fe): which half-texel values are variables. colsim (class 3) wants halfTexelV numbered
# above everything and halfTexelU below the texture coordinates.
FE = REPL["fe"][0][1]
def hv(t, v=True, u=False, ublock=False, vblock=False):
    if v:
        t = t.replace("    f32 halfTexelV;\n", "").replace("    halfTexelV = recipHeight / 2.0f;\n", "")
        t = t.replace("+ halfTexelV;", "+ recipHeight / 2.0f;")
    if u:
        t = t.replace("    f32 halfTexelU;\n", "").replace("    halfTexelU = recipWidth / 2.0f;\n", "")
        t = t.replace("+ halfTexelU;", "+ recipWidth / 2.0f;")
    if ublock:
        t = t.replace("    f32 halfTexelU;\n", "").replace("    halfTexelU = recipWidth / 2.0f;\n", "")
        t = t.replace("            f32 tu1 = recipWidth * (f32)u1 + halfTexelU;\n",
                      "            f32 tu1 = recipWidth * (f32)u1 + halfTexelU;\n            f32 halfTexelU = recipWidth / 2.0f;\n")
    return t
REPL["hv1"] = [(FN, hv(FE))]
REPL["hv2"] = [(FN, hv(FE, u=True))]
REPL["hv3"] = [(FN, hv(FE, v=False, u=True))]

# V12 (on fe): the outer float declaration order (colsim class 3: halfV < halfU < z < {recipW, recipH}).
FDECL = "    f32 recipHeight;\n    f32 recipWidth;\n    f32 halfTexelV;\n    f32 halfTexelU;\n    f32 z;\n"
assert FDECL in FE
FD = {"H": "    f32 recipHeight;\n", "W": "    f32 recipWidth;\n", "v": "    f32 halfTexelV;\n", "u": "    f32 halfTexelU;\n", "z": "    f32 z;\n"}
for o in ("HWzuv", "WHzuv"):
    REPL["fo_" + o] = [(FN, FE.replace(FDECL, "".join(FD[k] for k in o)))]

# V13 (on fe): the texture coordinates declared at the top with the other floats.
TEXBLK = """        {
            f32 tu0 = recipWidth * (f32)u0 + halfTexelU;
            f32 tv0 = recipHeight * (f32)v0 + halfTexelV;
            f32 tv1 = recipHeight * (f32)v1 + halfTexelV;
            f32 tu1 = recipWidth * (f32)u1 + halfTexelU;

            vertex[0].u = tu0;
            vertex[0].v = tv0;
            vertex[1].u = tu0;
            vertex[1].v = tv1;
            vertex[2].u = tu1;
            vertex[2].v = tv1;
            vertex[3].u = tu1;
            vertex[3].v = tv0;
        }
"""
TEXFLAT = """        tu0 = recipWidth * (f32)u0 + halfTexelU;
        tv0 = recipHeight * (f32)v0 + halfTexelV;
        tv1 = recipHeight * (f32)v1 + halfTexelV;
        tu1 = recipWidth * (f32)u1 + halfTexelU;
        vertex[0].u = tu0;
        vertex[0].v = tv0;
        vertex[1].u = tu0;
        vertex[1].v = tv1;
        vertex[2].u = tu1;
        vertex[2].v = tv1;
        vertex[3].u = tu1;
        vertex[3].v = tv0;
"""
assert TEXBLK in FE
FD.update({"a": "    f32 tu0;\n", "b": "    f32 tv0;\n", "c": "    f32 tv1;\n", "d": "    f32 tu1;\n"})
def fdo(o, base=FE):
    return [(FN, base.replace(FDECL, "".join(FD[k] for k in o)).replace(TEXBLK, TEXFLAT))]
for o in ("HWzabcuvd", "HWzabcuvd", "WHzabcuvd", "HWzbacuvd", "HzWabcuvd", "HWzacbuvd", "HWzabcvud", "HWzabcuvd"):
    REPL["fl_" + o] = fdo(o)

# V14 (on fl_HWzabcuvd): the set-up statement order (int temporaries of the set-up block).
FL = REPL["fl_HWzabcuvd"][0][1]
SET14 = """    recipHeight = 1.0f / (f32)charSet->height;
    recipWidth = 1.0f / (f32)charSet->width;
    {
        RwRaster *fb = RWSRCGLOBAL(curCamera)->frameBuffer;

        height = fb->height;
        width = fb->width;
    }
    z = RWSRCGLOBAL(zBufferNear);
    halfTexelV = recipHeight / 2.0f;
    halfTexelU = recipWidth / 2.0f;
"""
assert SET14 in FL
P = {"H": "    recipHeight = 1.0f / (f32)charSet->height;\n", "W": "    recipWidth = 1.0f / (f32)charSet->width;\n",
     "F": FB, "z": "    z = RWSRCGLOBAL(zBufferNear);\n", "v": "    halfTexelV = recipHeight / 2.0f;\n",
     "u": "    halfTexelU = recipWidth / 2.0f;\n"}
for o in ("FHWzvu", "HFWzvu", "zHWFvu", "HWzFvu", "FzHWvu", "HvWuFz", "HWvuFz"):
    REPL["st_" + o] = [(FN, FL.replace(SET14, "".join(P[k] for k in o)))]

# V15 (on fl_HWzabcuvd): the frame buffer read twice through the camera (CSE temporaries, no fb variable).
FB2 = """    height = RWSRCGLOBAL(curCamera)->frameBuffer->height;
    width = RWSRCGLOBAL(curCamera)->frameBuffer->width;
"""
REPL["fb2"] = [(FN, FL.replace(FB, FB2))]
FB3 = """    {
        RwCamera *camera = RWSRCGLOBAL(curCamera);

        height = camera->frameBuffer->height;
        width = camera->frameBuffer->width;
    }
"""
REPL["fb3"] = [(FN, FL.replace(FB, FB3))]
FB4 = """    {
        RwCamera *camera = RWSRCGLOBAL(curCamera);
        RwRaster *fb = camera->frameBuffer;

        height = fb->height;
        width = fb->width;
    }
"""
REPL["fb4"] = [(FN, FL.replace(FB, FB4))]
FB5 = """    {
        RwRaster *fb;
        RwCamera *camera = RWSRCGLOBAL(curCamera);

        fb = camera->frameBuffer;
        height = fb->height;
        width = fb->width;
    }
"""
REPL["fb5"] = [(FN, FL.replace(FB, FB5))]
FB6 = """    {
        RwRaster *fb = ((RwCamera *)RWSRCGLOBAL(curCamera))->frameBuffer;

        height = fb->height;
        width = fb->width;
    }
"""
REPL["fb6"] = [(FN, FL.replace(FB, FB6))]
REPL["fb4p"] = [(FN, "#pragma opt_propagation off\n" + REPL["fb4"][0][1] + "#pragma opt_propagation reset\n")]
REPL["flp"] = [(FN, "#pragma opt_propagation off\n" + FL + "#pragma opt_propagation reset\n")]

# V16 (on fb4p): the body's declaration order (retail: left r4, top r5, right r6, bottom r7, v0 r8,
# u0 r9, u1 r10, v1 r11: coloured in that order, i.e. declared in that order).
FBP = REPL["fb4p"][0][1]
BODY_TOP = """    s32 top;
    s32 bottom;
    s32 left;
    s32 right;
    s32 u0;
    s32 v0;
    s32 u1;
    s32 v1;
    s32 tile;
    s32 column;
"""
assert BODY_TOP in FBP
for o in ("ltrBvuUVTo", "ltrBvuUVoT", "TolTrBvuUV", "ltrBTovuUV", "ltrBvuUV", "ltBrvuUVTo"):
    t = "".join(BD[k] for k in o)
    if "T" not in o:
        t += BD["T"] + BD["o"]
    REPL["bo_" + o] = [(FN, FBP.replace(BODY_TOP, t))]

# V17 (on bo_ltBrvuUVTo): strength reduction on; the string and the first vertex's offset left to the
# reducer (colsim's greedy wants str and offset numbered with the back end's temporaries).
BO = REPL["bo_ltBrvuUVTo"][0][1]
def srv(t, sr=True, nostr=False, nooff=False):
    if sr:
        t = t.replace("#pragma opt_strength_reduction off\ns32 fn_8047832C(", "s32 fn_8047832C(")
        t = t.replace("    return count;\n}\n#pragma opt_strength_reduction reset\n", "    return count;\n}\n")
    if nostr:
        t = t.replace("    const char *str;\n", "").replace("    str = string;\n", "")
        t = t.replace("i++, str++) {", "i++) {").replace("== *str)", "== string[i])").replace("(*str - 32)", "(string[i] - 32)")
    if nooff:
        t = t.replace("    s32 offset;\n", "").replace("    offset = 0;\n", "")
        t = t.replace("RwIm2DVertex *v = (RwIm2DVertex *)((u8 *)vertices + offset);", "RwIm2DVertex *v = &vertices[numVertices];")
        t = t.replace("        offset += 4 * sizeof(RwIm2DVertex);\n", "")
    return [(FN, t)]
REPL["s1"] = srv(BO)
REPL["s2"] = srv(BO, nostr=True)
REPL["s3"] = srv(BO, nooff=True)
REPL["s4"] = srv(BO, nostr=True, nooff=True)
REPL["s2o"] = srv(BO, sr=False, nostr=True)
REPL["s3o"] = srv(BO, sr=False, nooff=True)
REPL["s4o"] = srv(BO, sr=False, nostr=True, nooff=True)

# V18 (on s4o, body ltrB): the frame height read into a named local each character, declared between
# the walkers idx and width (retail colours it r25 between idx r26 and width r24).
S4 = REPL["s4o"][0][1].replace(BD["l"] + BD["t"] + BD["B"] + BD["r"], BD["l"] + BD["t"] + BD["r"] + BD["B"])
WK = "    RwIm2DVertex *vertex;\n    s32 numVertices;\n    s32 b;\n    u16 *idx;\n    s32 width;\n    s32 i;\n    s32 count;\n"
assert WK in S4
def hloc(t, decl_after="idx", where="top"):
    t = t.replace(WK, WK.replace("    u16 *idx;\n", "    u16 *idx;\n    s32 h;\n") if decl_after == "idx" else WK.replace("    s32 width;\n", "    s32 width;\n    s32 h;\n"))
    t = t.replace("        if (top >= height ||", "        if (top >= h ||").replace("        if (bottom > height - 1) {\n            bottom = height - 1;",
                                                                             "        if (bottom > h - 1) {\n            bottom = h - 1;")
    if where == "top":
        t = t.replace("        top = y;\n", "        h = height;\n        top = y;\n")
    else:
        t = t.replace("        top = y;\n        bottom = y + desc.height;\n", "        top = y;\n        h = height;\n        bottom = y + desc.height;\n")
    return [(FN, t)]
REPL["s4b"] = [(FN, S4)]
REPL["h1"] = hloc(S4)
REPL["h2"] = hloc(S4, where="mid")
REPL["h3"] = hloc(S4, decl_after="width")

# V19 (on h1): the tile and column forms (colsim: tile and the tile * tile_width product numbered
# after the width_internal load).
H1 = REPL["h1"][0][1]
TC = """        tile = (u32)(string[i] - 32) / desc.tile_width;
        column = (string[i] - 32) - tile * desc.tile_width;
"""
assert TC in H1
TCS = {
 "mod": """        tile = (u32)(string[i] - 32) / desc.tile_width;
        column = (u32)(string[i] - 32) % desc.tile_width;
""",
 "mods": """        column = (u32)(string[i] - 32) % desc.tile_width;
        tile = (u32)(string[i] - 32) / desc.tile_width;
""",
 "inl": """        column = (string[i] - 32) - (u32)(string[i] - 32) / desc.tile_width * desc.tile_width;
        tile = (u32)(string[i] - 32) / desc.tile_width;
""",
}
for k, v in TCS.items():
    REPL["tc_" + k] = [(FN, H1.replace(TC, v))]
# tile and column declared in other orders
REPL["tc_ot"] = [(FN, H1.replace("    s32 tile;\n    s32 column;\n", "    s32 column;\n    s32 tile;\n"))]

# V20 (on tc_mods): the counters' initialisation order (retail: count, i, numVertices, offset).
TM = REPL["tc_mods"][0][1]
INI = "    count = 0;\n    numVertices = 0;\n    for (i = 0; (u32)i < (u32)length; i++) {\n"
assert INI in TM
REPL["in1"] = [(FN, TM.replace(INI, "    count = 0;\n    i = 0;\n    numVertices = 0;\n    for (; (u32)i < (u32)length; i++) {\n"))]
REPL["in2"] = [(FN, TM.replace(INI, "    count = 0;\n    for (i = 0, numVertices = 0; (u32)i < (u32)length; i++) {\n"))]
REPL["in3"] = [(FN, TM.replace(INI, "    numVertices = 0;\n    count = 0;\n    for (i = 0; (u32)i < (u32)length; i++) {\n"))]
REPL["in4"] = [(FN, TM.replace(INI, "    count = 0;\n    for (numVertices = 0, i = 0; (u32)i < (u32)length; i++) {\n"))]
REPL["in5"] = [(FN, TM.replace(INI, "    numVertices = 0;\n    for (count = 0, i = 0; (u32)i < (u32)length; i++) {\n"))]

# V21 (on in2): where the tile is computed.
I2 = REPL["in2"][0][1]
TCB = """        column = (u32)(string[i] - 32) % desc.tile_width;
        tile = (u32)(string[i] - 32) / desc.tile_width;
        u0 = column * desc.width_internal;
        v0 = tile * desc.height_internal;
"""
assert TCB in I2
VAR = {
 "a": """        column = (u32)(string[i] - 32) % desc.tile_width;
        u0 = column * desc.width_internal;
        tile = (u32)(string[i] - 32) / desc.tile_width;
        v0 = tile * desc.height_internal;
""",
 "b": """        column = (u32)(string[i] - 32) % desc.tile_width;
        u0 = column * desc.width_internal;
        v0 = (u32)(string[i] - 32) / desc.tile_width * desc.height_internal;
""",
 "c": """        u0 = (u32)(string[i] - 32) % desc.tile_width * desc.width_internal;
        v0 = (u32)(string[i] - 32) / desc.tile_width * desc.height_internal;
""",
 "d": """        tile = (u32)(string[i] - 32) / desc.tile_width;
        column = (u32)(string[i] - 32) % desc.tile_width;
        u0 = column * desc.width_internal;
        v0 = tile * desc.height_internal;
""",
}
for k, v in VAR.items():
    REPL["tp_" + k] = [(FN, I2.replace(TCB, v))]

# V22 (on in2): retail keeps column/u0 in one register and tile/v0 in another: one variable each.
CO = {
 "a": """        u0 = (u32)(string[i] - 32) % desc.tile_width;
        v0 = (u32)(string[i] - 32) / desc.tile_width;
        u0 *= desc.width_internal;
        v0 *= desc.height_internal;
""",
 "b": """        u0 = (u32)(string[i] - 32) % desc.tile_width;
        v0 = (u32)(string[i] - 32) / desc.tile_width;
        u0 = u0 * desc.width_internal;
        v0 = v0 * desc.height_internal;
""",
 "c": """        v0 = (u32)(string[i] - 32) / desc.tile_width;
        u0 = (u32)(string[i] - 32) % desc.tile_width;
        u0 *= desc.width_internal;
        v0 *= desc.height_internal;
""",
 "d": """        u0 = (u32)(string[i] - 32) % desc.tile_width;
        u0 *= desc.width_internal;
        v0 = (u32)(string[i] - 32) / desc.tile_width;
        v0 *= desc.height_internal;
""",
}
NODECL = I2.replace("    s32 tile;\n", "").replace("    s32 column;\n", "")
for k, v in CO.items():
    REPL["co_" + k] = [(FN, I2.replace(TCB, v))]
    REPL["cn_" + k] = [(FN, NODECL.replace(TCB, v))]
