"""Wave 43, RenderWare/RpHAnim: fn_804472AC, the new hierarchy and the key frame size in one
register."""
SCORE = ["fn_804472AC"]
T = """R1Hierarchy *fn_804472AC(int count, int *flagsTable, int *ids, int flags, int keyFrameSize) {
    R1Hierarchy *hierarchy =
        ((R1Hierarchy *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x118))(lbl_805F1440[1], 0x3011E);
    int i;
    hierarchy->m_interpolator = fn_804779DC(count, keyFrameSize);
"""
V = {
 "a": """R1Hierarchy *fn_804472AC(int count, int *flagsTable, int *ids, int flags, int keyFrameSize) {
    int i;
    R1Hierarchy *hierarchy =
        ((R1Hierarchy *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x118))(lbl_805F1440[1], 0x3011E);
    hierarchy->m_interpolator = fn_804779DC(count, keyFrameSize);
""",
 "b": """R1Hierarchy *fn_804472AC(int count, int *flagsTable, int *ids, int flags, int keyFrameSize) {
    R1Hierarchy *hierarchy;
    int i;

    hierarchy =
        ((R1Hierarchy *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x118))(lbl_805F1440[1], 0x3011E);
    hierarchy->m_interpolator = fn_804779DC(count, keyFrameSize);
""",
 "c": """R1Hierarchy *fn_804472AC(int count, int *flagsTable, int *ids, int flags, int keyFrameSize) {
    R1Hierarchy *hierarchy =
        ((R1Hierarchy *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x118))(lbl_805F1440[1], 0x3011E);
    int i;
    void *interpolator = fn_804779DC(count, keyFrameSize);
    hierarchy->m_interpolator = interpolator;
""",
 "d": """R1Hierarchy *fn_804472AC(int count, int *flagsTable, int *ids, int flags, int keyFrameSize) {
    int i;
    R1Hierarchy *hierarchy;

    hierarchy =
        ((R1Hierarchy *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x118))(lbl_805F1440[1], 0x3011E);
    hierarchy->m_interpolator = fn_804779DC(count, keyFrameSize);
""",
 "e": """R1Hierarchy *fn_804472AC(int count, int *flagsTable, int *ids, int flags, int keyFrameSize) {
    R1Hierarchy *hierarchy;
    int i;

    hierarchy =
        ((R1Hierarchy *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x118))(lbl_805F1440[1], 0x3011E);
    i = keyFrameSize;
    hierarchy->m_interpolator = fn_804779DC(count, i);
""",
}
REPL = {k: [(T, v)] for k, v in V.items()}
