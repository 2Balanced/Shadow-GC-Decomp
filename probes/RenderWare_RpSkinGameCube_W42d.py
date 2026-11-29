"""Wave 42, RenderWare/RpSkinGameCube: fn_8044DA3C (reinstance callback) parameter shapes."""
SCORE = ["fn_8044DA3C"]
OLD = """R2Atomic *fn_8044DA3C(void *object, R2ResEntry **repEntry) {
    R2SkinInstance *instance;
    R2Atomic *atomic = object;
    R2Geometry *geometry;
"""
V = {
 "p1": """R2Atomic *fn_8044DA3C(R2Atomic *atomic, R2ResEntry **repEntry) {
    R2SkinInstance *instance;
    R2Geometry *geometry;
""",
 "p2": """R2Atomic *fn_8044DA3C(void *object, R2ResEntry **repEntry) {
    R2Atomic *atomic = object;
    R2SkinInstance *instance;
    R2Geometry *geometry;
""",
 "p3": """R2Atomic *fn_8044DA3C(void *object, R2ResEntry **repEntry) {
    R2SkinInstance *instance;
    R2Geometry *geometry;
    R2Atomic *atomic = object;
""",
 "p4": """R2Atomic *fn_8044DA3C(const void *object, R2ResEntry **repEntry) {
    R2SkinInstance *instance;
    R2Atomic *atomic = (R2Atomic *)object;
    R2Geometry *geometry;
""",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
CALLER = ("    if (fn_8044DA3C(context, (R2ResEntry **)node) == NULL) return NULL;", "    if (fn_8044DA3C((R2Atomic *)context, (R2ResEntry **)node) == NULL) return NULL;")
REPL = {"p1": [(OLD, V["p1"]), CALLER],
        "p5": [(OLD, V["p1"].replace("R2Atomic *atomic,", "R2Atomic *const atomic,")), CALLER],
        "p6": [(OLD, """R2Atomic *fn_8044DA3C(void *object, R2ResEntry **repEntry) {
    R2SkinInstance *instance;
    R2Atomic *const atomic = object;
    R2Geometry *geometry;
""")]}
