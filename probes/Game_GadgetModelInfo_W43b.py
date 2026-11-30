"""Wave 43: SetMaterialAlpha's alpha in r6 (GC/2.7 gives r0): the alpha or the colour reached
through inline functions."""
SCORE = ["SetMaterialAlpha__FP10RpMaterialPv"]
SIG = [("alpha", r"^lbz\s+(r\d+),0\(r4\)")]
F = "static RpMaterial *SetMaterialAlpha(RpMaterial *material, void *data) {\n"
OLD = F + "    if (data != 0) {\n        material->color.alpha = *(u8 *)data;\n    }\n    return material;\n}\n"
def v(helpers, body):
    return [(OLD, helpers + F + body + "    return material;\n}\n")]
REPL = {
  "set_rgba": v("static inline void SetAlpha(RwRGBA *color, u8 alpha) {\n    color->alpha = alpha;\n}\n",
                "    if (data != 0) {\n        SetAlpha(&material->color, *(u8 *)data);\n    }\n"),
  "set_rgba_int": v("static inline void SetAlpha(RwRGBA *color, int alpha) {\n    color->alpha = alpha;\n}\n",
                "    if (data != 0) {\n        SetAlpha(&material->color, *(u8 *)data);\n    }\n"),
  "set_mat": v("static inline void SetAlpha(RpMaterial *m, u8 alpha) {\n    m->color.alpha = alpha;\n}\n",
                "    if (data != 0) {\n        SetAlpha(material, *(u8 *)data);\n    }\n"),
  "set_mat_ptr": v("static inline void SetAlpha(RpMaterial *m, const u8 *alpha) {\n    m->color.alpha = *alpha;\n}\n",
                "    if (data != 0) {\n        SetAlpha(material, (const u8 *)data);\n    }\n"),
  "get_alpha": v("static inline u8 GetAlpha(const void *data) {\n    return *(const u8 *)data;\n}\n",
                "    if (data != 0) {\n        material->color.alpha = GetAlpha(data);\n    }\n"),
  "get_color": v("static inline RwRGBA *ColorOf(RpMaterial *m) {\n    return &m->color;\n}\n",
                "    if (data != 0) {\n        ColorOf(material)->alpha = *(u8 *)data;\n    }\n"),
  "get_color_alpha": v("static inline RwRGBA *ColorOf(RpMaterial *m) {\n    return &m->color;\n}\nstatic inline u8 GetAlpha(const void *data) {\n    return *(const u8 *)data;\n}\n",
                "    if (data != 0) {\n        ColorOf(material)->alpha = GetAlpha(data);\n    }\n"),
  "set_rgba3": v("static inline void SetAlpha(RwRGBA *color, u8 alpha, void *data) {\n    color->alpha = alpha;\n}\n",
                "    if (data != 0) {\n        SetAlpha(&material->color, *(u8 *)data, data);\n    }\n"),
  "rgba_local_inl": v("static inline void SetColor(RpMaterial *m, const RwRGBA *c) {\n    m->color.alpha = c->alpha;\n}\n",
                "    if (data != 0) {\n        RwRGBA color;\n        color.alpha = *(u8 *)data;\n        SetColor(material, &color);\n    }\n"),
  "set_rgba_ptrfirst": v("static inline void SetAlpha(u8 alpha, RwRGBA *color) {\n    color->alpha = alpha;\n}\n",
                "    if (data != 0) {\n        SetAlpha(*(u8 *)data, &material->color);\n    }\n"),
}
