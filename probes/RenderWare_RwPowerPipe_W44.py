"""Wave 44 (w5): fn_8049B8BC (and its twin fn_8049B92C): spellings of the aligned size, searched
with pragma pairs by tools/shapesearch.py (retail: stack top r5, aligned size r4)."""
OLD = """    size = (size + 3) & ~3;
    lbl_805EDF58[0] -= size;
    if (lbl_805EDF58[0] < lbl_805EDF58[1]) {
        lbl_805EDF58[0] += size;
        RW_ERROR(0x80000013);
        return NULL;
    }
    return lbl_805EDF58[0];
"""
SIG = "void *fn_8049B8BC(RwUInt32 size) {"
T = "        RW_ERROR(0x80000013);\n        return NULL;\n    }\n"
REPL = {
    "local": [(OLD, "    RwUInt32 aligned = (size + 3) & ~3;\n\n    lbl_805EDF58[0] -= aligned;\n    if (lbl_805EDF58[0] < lbl_805EDF58[1]) {\n        lbl_805EDF58[0] += aligned;\n" + T + "    return lbl_805EDF58[0];\n")],
    "expr": [(OLD, "    lbl_805EDF58[0] -= (size + 3) & ~3;\n    if (lbl_805EDF58[0] < lbl_805EDF58[1]) {\n        lbl_805EDF58[0] += (size + 3) & ~3;\n" + T + "    return lbl_805EDF58[0];\n")],
    "inl": [(OLD, "    lbl_805EDF58[0] -= RxAlign4(size);\n    if (lbl_805EDF58[0] < lbl_805EDF58[1]) {\n        lbl_805EDF58[0] += RxAlign4(size);\n" + T + "    return lbl_805EDF58[0];\n"),
            (SIG, "static inline RwUInt32 RxAlign4(RwUInt32 size) {\n    return (size + 3) & ~3;\n}\n\n" + SIG)],
    "inlres": [(OLD, "    size = RxAlign4(size);\n    lbl_805EDF58[0] -= size;\n    if (lbl_805EDF58[0] < lbl_805EDF58[1]) {\n        lbl_805EDF58[0] += size;\n" + T + "    return lbl_805EDF58[0];\n"),
            (SIG, "static inline RwUInt32 RxAlign4(RwUInt32 size) {\n    RwUInt32 aligned = size + 3;\n\n    aligned &= ~3;\n    return aligned;\n}\n\n" + SIG)],
    "top": [(OLD, "    u8 *top;\n\n    size = (size + 3) & ~3;\n    top = lbl_805EDF58[0] - size;\n    lbl_805EDF58[0] = top;\n    if (top < lbl_805EDF58[1]) {\n        lbl_805EDF58[0] = top + size;\n" + T + "    return top;\n")],
    "top2": [(OLD, "    u8 *top = lbl_805EDF58[0];\n\n    size = (size + 3) & ~3;\n    top -= size;\n    lbl_805EDF58[0] = top;\n    if (top < lbl_805EDF58[1]) {\n        lbl_805EDF58[0] = top + size;\n" + T + "    return top;\n")],
    "top3": [(OLD, "    u8 *top = lbl_805EDF58[0];\n    RwUInt32 aligned = (size + 3) & ~3;\n\n    top -= aligned;\n    lbl_805EDF58[0] = top;\n    if (top < lbl_805EDF58[1]) {\n        lbl_805EDF58[0] = top + aligned;\n" + T + "    return top;\n")],
    "minus": [(OLD, "    size = (size + 3) & ~3;\n    lbl_805EDF58[0] = lbl_805EDF58[0] - size;\n    if (lbl_805EDF58[0] < lbl_805EDF58[1]) {\n        lbl_805EDF58[0] = lbl_805EDF58[0] + size;\n" + T + "    return lbl_805EDF58[0];\n")],
    "allocinl": [(OLD, "    void *result = RxStackTake(size);\n\n    if (result == NULL) {\n        RW_ERROR(0x80000013);\n        return NULL;\n    }\n    return result;\n"),
            (SIG, "static inline void *RxStackTake(RwUInt32 size) {\n    size = (size + 3) & ~3;\n    lbl_805EDF58[0] -= size;\n    if (lbl_805EDF58[0] < lbl_805EDF58[1]) {\n        lbl_805EDF58[0] += size;\n        return NULL;\n    }\n    return lbl_805EDF58[0];\n}\n\n" + SIG)],
}
