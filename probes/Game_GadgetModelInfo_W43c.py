"""Wave 43, round 2: SetMaterialAlpha's alpha in r6 (GC/2.7 gives r0): the colour as RenderWare's
own macros reach it (a local RwRGBA copied in and out), pointers formed before the test, typed
data."""
SCORE = ["SetMaterialAlpha__FP10RpMaterialPv"]
SIG = [("alpha", r"^lbz\s+(r\d+),0\(r4\)"), ("n", r"^(blr)")]
F = "static RpMaterial *SetMaterialAlpha(RpMaterial *material, void *data) {\n"
OLD = F + "    if (data != 0) {\n        material->color.alpha = *(u8 *)data;\n    }\n    return material;\n}\n"
GET = ("static inline const RwRGBA *MaterialColor(const RpMaterial *m) {\n    return &m->color;\n}\n"
       "static inline RpMaterial *MaterialSetColor(RpMaterial *m, const RwRGBA *c) {\n"
       "    m->color = *c;\n    return m;\n}\n")


def v(helpers, body, ret="    return material;\n}\n"):
    return [(OLD, helpers + F + body + ret)]


REPL = {
    "rw_macros": v(GET, "    if (data != 0) {\n        RwRGBA color = *MaterialColor(material);\n"
                   "        color.alpha = *(u8 *)data;\n        MaterialSetColor(material, &color);\n    }\n"),
    "rw_macros_top": v(GET, "    RwRGBA color;\n    if (data != 0) {\n        color = *MaterialColor(material);\n"
                       "        color.alpha = *(u8 *)data;\n        MaterialSetColor(material, &color);\n    }\n"),
    "rw_macros_ret": v(GET, "    if (data != 0) {\n        RwRGBA color = *MaterialColor(material);\n"
                       "        color.alpha = *(u8 *)data;\n        return MaterialSetColor(material, &color);\n    }\n"),
    "rw_struct_assign": v("", "    if (data != 0) {\n        RwRGBA color = material->color;\n"
                          "        color.alpha = *(u8 *)data;\n        RwRGBA *dst = &material->color;\n        *dst = color;\n    }\n"),
    "alpha_ptr_before": v("", "    RwUInt8 *alpha = &material->color.alpha;\n    if (data != 0) {\n        *alpha = *(u8 *)data;\n    }\n"),
    "color_ptr_before": v("", "    RwRGBA *color = &material->color;\n    if (data != 0) {\n        color->alpha = *(u8 *)data;\n    }\n"),
    "alpha_decl_top": v("", "    u8 alpha;\n    if (data != 0) {\n        alpha = *(u8 *)data;\n        material->color.alpha = alpha;\n    }\n"),
    "index0": v("", "    if (data != 0) {\n        material->color.alpha = ((u8 *)data)[0];\n    }\n"),
    "comma_ret": v("", "    return data != 0 ? (material->color.alpha = *(u8 *)data, material) : material;\n}\n", ret=""),
    "early_ret": v("", "    if (data == 0) {\n        return material;\n    }\n    material->color.alpha = *(u8 *)data;\n"),
    "struct_data": v("struct UnkAlphaData {\n    u8 alpha;\n};\n",
                     "    const UnkAlphaData *a = (const UnkAlphaData *)data;\n    if (a != 0) {\n        material->color.alpha = a->alpha;\n    }\n"),
    "rgba_field_ptr": v("", "    if (data != 0) {\n        RwRGBA *color = &material->color;\n        u8 *alpha = (u8 *)data;\n        color->alpha = *alpha;\n    }\n"),
    "two_fields": v("", "    if (data != 0) {\n        u8 alpha = *(u8 *)data;\n        RwRGBA *color = &material->color;\n        color->alpha = alpha;\n    }\n"),
    "rwuint8_ptr": v("", "    RwUInt8 *alpha = (RwUInt8 *)data;\n    if (alpha != 0) {\n        material->color.alpha = *alpha;\n    }\n"),
}
