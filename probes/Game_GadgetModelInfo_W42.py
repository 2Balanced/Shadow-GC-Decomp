"""Wave 42: SetMaterialAlpha's alpha in r6 (GC/2.7: r0): the colour copied, changed and stored
back, other casts of the data."""
SCORE = ["SetMaterialAlpha__FP10RpMaterialPv"]
F = "static RpMaterial *SetMaterialAlpha(RpMaterial *material, void *data) {\n"
OLD = F + "    if (data != 0) {\n        material->color.alpha = *(u8 *)data;\n    }\n    return material;\n}\n"
def body(b):
    return [(OLD, F + b + "    return material;\n}\n")]
REPL = {
    "copy_back": body("    if (data != 0) {\n        RwRGBA color = material->color;\n        color.alpha = *(u8 *)data;\n        material->color = color;\n    }\n"),
    "copy_back_top": body("    RwRGBA color = material->color;\n    if (data != 0) {\n        color.alpha = *(u8 *)data;\n        material->color = color;\n    }\n"),
    "char_cast": body("    if (data != 0) {\n        material->color.alpha = *(char *)data;\n    }\n"),
    "s8_cast": body("    if (data != 0) {\n        material->color.alpha = *(s8 *)data;\n    }\n"),
    "int_cast": body("    if (data != 0) {\n        material->color.alpha = (int)*(u8 *)data;\n    }\n"),
    "u32_mask": body("    if (data != 0) {\n        material->color.alpha = *(u8 *)data & 0xFF;\n    }\n"),
    "rgba_ptr_data": body("    if (data != 0) {\n        material->color.alpha = ((RwRGBA *)data)->red;\n    }\n"),
    "ternary": body("    material->color.alpha = data != 0 ? *(u8 *)data : material->color.alpha;\n"),
}
