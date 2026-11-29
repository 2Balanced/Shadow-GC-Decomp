# Wave 42 probes for RenderWare/RwGameCubeDevice: fn_80493C84 (render mode choice).
SYMBOLS = {"fn_80493C84": "void fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {"}

REST = """        lbl_805F15E4 = used;
        lbl_805F15E8 = used;
        sDlVideoModes[3].width = lbl_805F164C->gx.fbWidth;
        sDlVideoModes[3].height = lbl_805F164C->gx.efbHeight;
        switch (format) {
        case 0:
        case 1:
            sDlVideoModes[3].depth = 24;
            break;
        case 2:
            sDlVideoModes[3].depth = 16;
            break;
        default:
            RW_ERROR_STRING(2, "Invalid pixel format");
            break;
        }
    } else {
        switch (VIGetTvFormat()) {
        case 0:
            lbl_805F164C = (RwDlRenderMode *)&GXNtsc480IntDf;
            lbl_805F15EC = 0;
            break;
        case 1:
        case 5:
            lbl_805F164C = (RwDlRenderMode *)&GXPal528IntDf;
            lbl_805F15EC = 1;
            break;
        case 2:
            lbl_805F164C = (RwDlRenderMode *)&GXMpal480IntDf;
            lbl_805F15EC = 2;
            break;
        default:
            RW_ERROR_STRING(2, "Invalid TV format");
            break;
        }
    }
"""
COPY = """        sDlRenderMode = *mode;
        lbl_805F164C = &sDlRenderMode;
        lbl_805F15EC = 0x2A;
"""
BODIES = {"fn_80493C84": {
    "init_first": "    if (mode != NULL) {\n        RwInt32 used = format;\n\n" + COPY + "        if (lbl_805F164C->gx.aa != 0) {\n            used = 2;\n        }\n" + REST,
    "init_first2": "    if (mode != NULL) {\n        RwInt32 used = format;\n\n" + COPY + "        if (lbl_805F164C->gx.aa) {\n            used = 2;\n        }\n" + REST,
    "outer_init": "    RwInt32 used = format;\n\n    if (mode != NULL) {\n" + COPY + "        if (lbl_805F164C->gx.aa != 0) {\n            used = 2;\n        }\n" + REST,
    "assign_first": "    if (mode != NULL) {\n        RwInt32 used;\n\n        used = format;\n" + COPY + "        if (lbl_805F164C->gx.aa != 0) {\n            used = 2;\n        }\n" + REST,
    "sdl_aa": "    if (mode != NULL) {\n        RwInt32 used = format;\n\n" + COPY + "        if (sDlRenderMode.gx.aa != 0) {\n            used = 2;\n        }\n" + REST,
}}
BODIES["fn_80493C84"].update({
    "tern_eq": "    if (mode != NULL) {\n        RwInt32 used;\n" + COPY + "        used = (lbl_805F164C->gx.aa == 0) ? format : 2;\n" + REST,
    "tern_not": "    if (mode != NULL) {\n        RwInt32 used;\n" + COPY + "        used = !lbl_805F164C->gx.aa ? format : 2;\n" + REST,
    "if_else": "    if (mode != NULL) {\n        RwInt32 used;\n" + COPY + "        if (lbl_805F164C->gx.aa == 0) {\n            used = format;\n        } else {\n            used = 2;\n        }\n" + REST,
    "if_else2": "    if (mode != NULL) {\n        RwInt32 used;\n" + COPY + "        if (lbl_805F164C->gx.aa != 0) {\n            used = 2;\n        } else {\n            used = format;\n        }\n" + REST,
    "assign_after": "    if (mode != NULL) {\n        RwInt32 used;\n" + COPY + "        used = format;\n        if (lbl_805F164C->gx.aa != 0) {\n            used = 2;\n        }\n" + REST,
})
_V = {}
for typ in ("u8", "s32", "RwBool"):
    for order in ("ua", "au"):
        for pos in ("before", "after"):
            decl = {"u": "        RwInt32 used;\n", "a": "        %s aa;\n" % typ}
            d = decl[order[0]] + decl[order[1]] + "\n"
            if pos == "before":
                body = d + "        used = format;\n" + COPY + "        aa = lbl_805F164C->gx.aa;\n        if (aa) {\n            used = 2;\n        }\n"
            else:
                body = d + COPY + "        used = format;\n        aa = lbl_805F164C->gx.aa;\n        if (aa) {\n            used = 2;\n        }\n"
            _V["loc_%s_%s_%s" % (typ, order, pos)] = "    if (mode != NULL) {\n" + body + REST
BODIES["fn_80493C84"].update(_V)
REST2 = REST.replace("        lbl_805F15E4 = used;\n        lbl_805F15E8 = used;\n", "")
BODIES["fn_80493C84"].update({
    "chain": "    if (mode != NULL) {\n" + COPY + "        lbl_805F15E8 = lbl_805F15E4 = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n" + REST2,
    "chain2": "    if (mode != NULL) {\n" + COPY + "        lbl_805F15E4 = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n        lbl_805F15E8 = lbl_805F15E4;\n" + REST2,
    "chain3": "    if (mode != NULL) {\n        RwInt32 used;\n\n" + COPY + "        lbl_805F15E4 = used = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n        lbl_805F15E8 = used;\n" + REST2,
    "fmtcopy": "    if (mode != NULL) {\n        RwInt32 used = format;\n\n" + COPY + "        used = (lbl_805F164C->gx.aa != 0) ? 2 : used;\n" + REST,
    "fmtcopy2": "    if (mode != NULL) {\n        RwInt32 used = format;\n\n" + COPY + "        if (lbl_805F164C->gx.aa != 0) used = 2;\n" + REST,
})
COPYS = {
    "c0": COPY,
    "c1": "        lbl_805F164C = &sDlRenderMode;\n        *lbl_805F164C = *mode;\n        lbl_805F15EC = 0x2A;\n",
    "c2": "        dst = &sDlRenderMode;\n        *dst = *mode;\n        lbl_805F164C = dst;\n        lbl_805F15EC = 0x2A;\n",
    "c3": "        *(lbl_805F164C = &sDlRenderMode) = *mode;\n        lbl_805F15EC = 0x2A;\n",
}
_W = {}
for cn, cp in COPYS.items():
    for un in ("u0", "u1", "u2"):
        d = "        RwInt32 used;\n" + ("        RwDlRenderMode *dst;\n" if cn == "c2" else "") + "\n"
        if un == "u0":
            b = d + "        used = format;\n" + cp + "        if (lbl_805F164C->gx.aa != 0) {\n            used = 2;\n        }\n"
        elif un == "u1":
            b = d + cp + "        used = format;\n        if (lbl_805F164C->gx.aa != 0) {\n            used = 2;\n        }\n"
        else:
            b = d + cp + "        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n"
        _W["cp_%s_%s" % (cn, un)] = "    if (mode != NULL) {\n" + b + REST
BODIES["fn_80493C84"].update(_W)
XTRA = {"fn_80493C84": ""}
_INL = {
    "inl_b": "static inline RwInt32 DlFrameFormat(RwInt32 format) {\n    if (lbl_805F164C->gx.aa) {\n        format = 2;\n    }\n    return format;\n}\n\n",
    "inl_b2": "static inline RwInt32 DlFrameFormat(RwInt32 format) {\n    if (lbl_805F164C->gx.aa != 0) {\n        format = 2;\n    }\n    return format;\n}\n\n",
    "inl_a": "static inline RwInt32 DlFrameFormat(RwInt32 format) {\n    if (lbl_805F164C->gx.aa) {\n        return 2;\n    }\n    return format;\n}\n\n",
    "inl_c": "static inline RwInt32 DlFrameFormat(RwInt32 format) {\n    RwInt32 used = format;\n\n    if (lbl_805F164C->gx.aa) {\n        used = 2;\n    }\n    return used;\n}\n\n",
}
for k, v in _INL.items():
    for st in ("one", "two"):
        if st == "one":
            b = "    if (mode != NULL) {\n        RwInt32 used;\n\n" + COPY + "        used = DlFrameFormat(format);\n" + REST
        else:
            b = "    if (mode != NULL) {\n" + COPY + "        lbl_805F15E8 = lbl_805F15E4 = DlFrameFormat(format);\n" + REST2
        BODIES["fn_80493C84"][k + "_" + st] = b
import os as _os
_src = open(_os.path.join(_os.path.dirname(__file__), "..", "src", "RenderWare", "RwGameCubeDevice.c"), encoding="utf-8").read()
_a = _src.index("void fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {")
_b = _src.index("/* Attaches the driver's raster", _a)
_OLDFN = _src[_a:_b]
REPL = {}
for k, v in _INL.items():
    for st in ("one", "two"):
        REPL[k + "_" + st] = [(_OLDFN, v + "void fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {\n" + BODIES["fn_80493C84"][k + "_" + st] + "}\n\n")]
    del BODIES["fn_80493C84"][k + "_one"], BODIES["fn_80493C84"][k + "_two"]
SCORE = ["fn_80493C84"]
