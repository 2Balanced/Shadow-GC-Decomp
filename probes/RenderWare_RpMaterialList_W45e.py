"""Wave 45 (w1), RpMaterialList fn_8045B924: the size helper's space as a local copy of its
parameter, declared after the size."""
SCORE = ["fn_8045B924", "fn_8045B7AC"]
OLD = """static inline RpMaterialList *RpMaterialListSetSize(RpMaterialList *matList, s32 space) {
    if (matList->space < space) {
        RpMaterial **materials;
        u32 size = space * sizeof(RpMaterial *);
"""
REPL = {}
for pk, p in (("c", "const s32 count"), ("n", "s32 count")):
    REPL["a_" + pk] = [(OLD, """static inline RpMaterialList *RpMaterialListSetSize(RpMaterialList *matList, %s) {
    RpMaterial **materials;
    u32 size;
    s32 space = count;
    if (matList->space < space) {
        size = space * sizeof(RpMaterial *);
""" % p)]
    REPL["b_" + pk] = [(OLD, """static inline RpMaterialList *RpMaterialListSetSize(RpMaterialList *matList, %s) {
    u32 size;
    s32 space = count;
    if (matList->space < space) {
        RpMaterial **materials;
        size = space * sizeof(RpMaterial *);
""" % p)]
    REPL["c_" + pk] = [(OLD, """static inline RpMaterialList *RpMaterialListSetSize(RpMaterialList *matList, %s) {
    s32 space = count;
    if (matList->space < space) {
        RpMaterial **materials;
        u32 size = space * sizeof(RpMaterial *);
""" % p)]
