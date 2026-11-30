"""Wave 45 (w1), RpMaterialList fn_8045B924: the size helper's space and byte size registers."""
SCORE = ["fn_8045B924", "fn_8045B7AC"]
OLD = """    if (matList->space < space) {
        RpMaterial **materials;
        u32 size = space * sizeof(RpMaterial *);
"""
REPL = {
 "s32size": [(OLD, OLD.replace("u32 size", "s32 size"))],
 "size_first": [(OLD, """    if (matList->space < space) {
        u32 size = space * sizeof(RpMaterial *);
        RpMaterial **materials;
""")],
 "size_top": [(OLD, """    u32 size;
    if (matList->space < space) {
        RpMaterial **materials;
        size = space * sizeof(RpMaterial *);
""")],
 "mat_top": [(OLD, """    RpMaterial **materials;
    if (matList->space < space) {
        u32 size = space * sizeof(RpMaterial *);
""")],
 "both_top": [(OLD, """    RpMaterial **materials;
    u32 size;
    if (matList->space < space) {
        size = space * sizeof(RpMaterial *);
""")],
 "both_top2": [(OLD, """    u32 size;
    RpMaterial **materials;
    if (matList->space < space) {
        size = space * sizeof(RpMaterial *);
""")],
}
