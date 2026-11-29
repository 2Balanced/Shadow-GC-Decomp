"""Wave 42, RenderWare/RpSkin: fn_8044C8C0 in place with the skin read through RpSkinGeometryGetSkin
(the result of fn_8044CCAC kept in `skin`: retail's direct `mr r31,r3` after RpSkinCreate)."""
SCORE = ["fn_8044C8C0"]
REPL = {
    "base": [],
    "gs": [("    if (fn_8044CCAC(geometry) == NULL) {\n        if (!fn_8047D868(stream, &numBones",
            "    skin = fn_8044CCAC(geometry);\n    if (skin == NULL) {\n        if (!fn_8047D868(stream, &numBones")],
}
