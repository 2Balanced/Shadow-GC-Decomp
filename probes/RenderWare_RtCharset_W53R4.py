"""Wave 53 (R4): fn_80478C14 (RtCharsetSetColors). Retail colours in the order stride/pixels,
colours, result, image, charSet, then the drawing's locals: the parameters above the locals.
The body as an inline expansion (its parameters become expansion locals)."""
SCORE = ["fn_80478C14"]
SIG = "RtCharset *fn_80478C14(RtCharset *charSet, const RwRGBA *foreGround, const RwRGBA *backGround) {\n"
DECL = "    RtCharset *result = 0;\n    void *image;\n    s32 stride;\n    u8 *pixels;\n"
WRAP = "RtCharset *fn_80478C14(RtCharset *charSet, const RwRGBA *foreGround, const RwRGBA *backGround) {\n    return CharsetSetColors(charSet, foreGround, backGround);\n}\n#pragma opt_strength_reduction reset\n"
END = "    return result;\n}\n#pragma opt_strength_reduction reset\n"
ISIG = "#pragma inline_max_size(4096)\nstatic inline RtCharset *CharsetSetColors(RtCharset *charSet, const RwRGBA *foreGround, const RwRGBA *backGround) {\n"
REPL = {"cur": []}
D = {"r": "    RtCharset *result = 0;\n", "i": "    void *image;\n", "s": "    s32 stride;\n", "p": "    u8 *pixels;\n"}
for perm in ("risp", "spir", "psir", "irsp", "rips", "spri"):
    for w in ("", "c", "fb", "cfb"):
        decl = "".join(D[x] for x in perm)
        writes = ""
        if "c" in w: writes += "    charSet = (RtCharset *)charSet;\n"
        if "fb" in w: writes += "    foreGround = (const RwRGBA *)foreGround;\n    backGround = (const RwRGBA *)backGround;\n"
        REPL["I_%s_%s" % (perm, w or "0")] = [(SIG + DECL, ISIG + decl + writes), (END, "    return result;\n}\n" + WRAP)]
