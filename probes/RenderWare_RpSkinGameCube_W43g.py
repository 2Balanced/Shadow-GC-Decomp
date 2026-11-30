"""Wave 43, RenderWare/RpSkinGameCube: fn_8044DA3C, the object's copy ahead of the globals' address."""
SCORE = ["fn_8044DA3C"]
T = """R2Atomic *fn_8044DA3C(void *object, R2ResEntry **repEntry) {
    R2SkinInstance *instance;
    R2Atomic *atomic = object;
    R2Geometry *geometry;
    R2Skin *skin;
"""
V = {
 "a": """R2Atomic *fn_8044DA3C(R2Atomic *atomic, R2ResEntry **repEntry) {
    R2SkinInstance *instance;
    R2Geometry *geometry;
    R2Skin *skin;
""",
 "b": """R2Atomic *fn_8044DA3C(void *object, R2ResEntry **repEntry) {
    R2Atomic *atomic = object;
    R2SkinInstance *instance;
    R2Geometry *geometry;
    R2Skin *skin;
""",
 "c": """R2Atomic *fn_8044DA3C(void *object, R2ResEntry **repEntry) {
    R2SkinInstance *instance;
    R2Atomic *atomic = object;
    R2Geometry *geometry;
    R2Skin *skin;
    R2SkinGlobals *globals = &lbl_8056D708;
""",
}
REPL = {k: [(T, v)] for k, v in V.items()}
REPL["c"].append(("    skin = SKIN_OF(geometry);\n    if (skin->maxWeights > 1 || skin->unk2C == 3) {\n        instance = &((R2SkinResEntry *)*repEntry)->instance;",
                  "    skin = R2_PLUGIN(R2Skin, geometry, globals->geometryOffset);\n    if (skin->maxWeights > 1 || skin->unk2C == 3) {\n        instance = &((R2SkinResEntry *)*repEntry)->instance;"))
REPL["a"].append(("    if (fn_8044DA3C(context, (R2ResEntry **)node) == NULL) return NULL;",
                  "    if (fn_8044DA3C((R2Atomic *)context, (R2ResEntry **)node) == NULL) return NULL;"))
