"""Wave 52 (R4): fn_8047832C, the quad loop as a static inline called after the set-up, taking
the string, vertices, indices and base it walks as parameters (retail copies them at the loop and
converts the base there), with the frame buffer read once."""
import itertools, os
SCORE = ["fn_8047832C"]
_o = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RtCharset.c"), encoding="utf-8").read().replace("\r\n", "\n")
SIG = """s32 fn_8047832C(const char *string, s32 length, RtCharset *charSet, s32 x, s32 y, RwIm2DVertex *vertices,
                u16 *indices, u16 base, RwBool hideSpaces) {"""
A = _o.index(SIG)
E = _o.index("\n}\n", A) + 3
FN = _o[A:E]
LS = FN.index("    vertex = vertices;\n")
LOOP = FN[LS:FN.index("    return count;\n")]
HEAD = """    RtCharsetDesc desc;
    s32 height;
    f32 recipHeight;
    f32 recipWidth;
    f32 halfTexelV;
    f32 halfTexelU;
    f32 z;
    s32 width;
"""
SETUP = """    fn_80478AE8(&desc, &height);
    recipHeight = 1.0f / (f32)charSet->height;
    recipWidth = 1.0f / (f32)charSet->width;
%s    z = RWSRCGLOBAL(zBufferNear);
    halfTexelV = recipHeight * 0.5f;
    halfTexelU = recipWidth * 0.5f;
    if (!hideSpaces) {
        lbl_805EDE70 = 0;
    }
"""
FB = {"twice": "    height = RWSRCGLOBAL(curCamera)->frameBuffer->height;\n    width = RWSRCGLOBAL(curCamera)->frameBuffer->width;\n",
      "once": "    {\n        RwRaster *fb = RWSRCGLOBAL(curCamera)->frameBuffer;\n\n        height = fb->height;\n        width = fb->width;\n    }\n"}
LOCALS = """    RwIm2DVertex *vertex;
    s32 count;
    u32 i;
    s32 numVertices;
    s32 offset;

"""
PARAMS = ("const char *string, u32 length, s32 x, s32 y, RwIm2DVertex *vertices, u16 *indices, %s base, "
          "const RtCharsetDesc *descp, s32 height, s32 width, f32 z, f32 recipWidth, f32 recipHeight, f32 halfTexelU, f32 halfTexelV")
ARGS = "string, length, x, y, vertices, indices, base, &desc, height, width, z, recipWidth, recipHeight, halfTexelU, halfTexelV"
REPL = {"cur": []}
for fbk, fb in FB.items():
    for bt in ("s32", "u32", "u16", "RwInt32"):
        body = LOOP.replace("desc.", "descp->")
        inl = ("#pragma inline_max_size(2000)\nstatic inline s32 CharsetQuads(" + PARAMS % bt + ") {\n" + LOCALS + body
               + "    return count;\n}\n\n")
        new = (inl + SIG + "\n" + HEAD + "\n" + SETUP % fb + "    return CharsetQuads(" + ARGS + ");\n}\n")
        REPL["%s_%s" % (fbk, bt)] = [(FN, new)]
