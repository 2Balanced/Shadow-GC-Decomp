"""Wave 44 (agent w1), RenderWare/RpHAnim. fn_804472AC: the hierarchy's allocation. h2's inl1/inl2/two (the result through a `void *`) are
zero rows; h1's casts on the call expression are not.

Each section below is one table as it was run with the agent's one-process harness (the same
REPL shape tools/pprobe.py reads: name -> [(old, new), ...]). The anchors are the source as it
stood when the section was run; a section whose anchors are gone is skipped, not an error.
"""
import itertools

SRC = open("src/RenderWare/RpHAnim.c", newline="").read().replace("\r\n", "\n")
REPL = {}
SCORE = []


def _section(name, text):
    ns = {"SRC": SRC, "itertools": itertools}
    try:
        exec(text, ns)
    except Exception:  # the section's anchors are no longer in the source
        return
    for key, pairs in ns.get("V", {}).items():
        REPL[name + "_" + key] = pairs
    for sym in ns.get("SYMS", []):
        if sym not in SCORE:
            SCORE.append(sym)


_section('h1', r'''
SYMS = ["fn_804472AC"]
OLD = """    R1Hierarchy *hierarchy =
        ((R1Hierarchy *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x118))(lbl_805F1440[1], 0x3011E);
    int i;
"""
V = {}
for rt in ["void *", "u32", "s32", "int", "u8 *"]:
    V["ret_" + rt.replace(" ", "").replace("*", "p")] = [(OLD, """    R1Hierarchy *hierarchy =
        (R1Hierarchy *)((%s(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x118))(lbl_805F1440[1], 0x3011E);
    int i;
""" % rt)]
    V["asg_" + rt.replace(" ", "").replace("*", "p")] = [(OLD, """    R1Hierarchy *hierarchy;
    int i;
    hierarchy = (R1Hierarchy *)((%s(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x118))(lbl_805F1440[1], 0x3011E);
""" % rt)]
''')

_section('h2', r'''
SYMS = ["fn_804472AC"]
SIG = "R1Hierarchy *fn_804472AC(int count, int *flagsTable, int *ids, int flags, int keyFrameSize) {\n"
OLD = SIG + """    R1Hierarchy *hierarchy =
        ((R1Hierarchy *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x118))(lbl_805F1440[1], 0x3011E);
    int i;
"""
CALL = "((R1Hierarchy *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x118))(lbl_805F1440[1], 0x3011E)"
INL1 = "static inline void *R1FreeListAlloc(u32 list, u32 hint) {\n    return ((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x118))(list, hint);\n}\n"
INL2 = "static inline void *R1FreeListAlloc(u32 list, u32 hint) {\n    void *p = ((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x118))(list, hint);\n    return p;\n}\n"
INL3 = "static inline R1Hierarchy *R1HierarchyAlloc(void) {\n    return " + CALL + ";\n}\n"
INL4 = "static inline R1Hierarchy *R1HierarchyAlloc(void) {\n    R1Hierarchy *h;\n    h = " + CALL + ";\n    return h;\n}\n"
V = {
 "deadinit": [(OLD, SIG + "    R1Hierarchy *hierarchy = NULL;\n    int i;\n    hierarchy = " + CALL + ";\n")],
 "inl1": [(OLD, INL1 + SIG + "    R1Hierarchy *hierarchy = (R1Hierarchy *)R1FreeListAlloc(lbl_805F1440[1], 0x3011E);\n    int i;\n")],
 "inl2": [(OLD, INL2 + SIG + "    R1Hierarchy *hierarchy = (R1Hierarchy *)R1FreeListAlloc(lbl_805F1440[1], 0x3011E);\n    int i;\n")],
 "inl3": [(OLD, INL3 + SIG + "    R1Hierarchy *hierarchy = R1HierarchyAlloc();\n    int i;\n")],
 "inl4": [(OLD, INL4 + SIG + "    R1Hierarchy *hierarchy = R1HierarchyAlloc();\n    int i;\n")],
 "inl4b": [(OLD, INL4 + SIG + "    R1Hierarchy *hierarchy;\n    int i;\n    hierarchy = R1HierarchyAlloc();\n")],
 "two": [(OLD, SIG + "    R1Hierarchy *hierarchy;\n    void *memory0;\n    int i;\n    memory0 = " + CALL + ";\n    hierarchy = (R1Hierarchy *)memory0;\n")],
 "onestmt": [(OLD, SIG + "    R1Hierarchy *hierarchy;\n    int i;\n"),
             ("    hierarchy->m_interpolator = fn_804779DC(count, keyFrameSize);", "    (hierarchy = " + CALL + ")->m_interpolator = fn_804779DC(count, keyFrameSize);")],
 "ret_reassign": [(OLD, OLD), ("    hierarchy->m_parentHierarchy = hierarchy;\n    return hierarchy;", "    hierarchy->m_parentHierarchy = hierarchy;\n    return hierarchy;")],
}
''')
