"""Wave 46 (r1): fn_8049B8BC / fn_8049B92C, the aligned size (retail r4) against the stack pointer
(r5): the pointer's load created ahead of the alignment."""
SCORE = ["fn_8049B8BC", "fn_8049B92C"]
T = """    size = (size + 3) & ~3;
    lbl_805EDF58[0] -= size;
    if (lbl_805EDF58[0] < lbl_805EDF58[1]) {"""
B = """    size = (size + 3) & ~3;
    lbl_805EDF58[1] += size;
    if (lbl_805EDF58[1] > lbl_805EDF58[0]) {"""
TV = {
 "A": "    lbl_805EDF58[0] = lbl_805EDF58[0] - (size = (size + 3) & ~3);\n    if (lbl_805EDF58[0] < lbl_805EDF58[1]) {",
 "B": "    lbl_805EDF58[0] -= (size = (size + 3) & ~3);\n    if (lbl_805EDF58[0] < lbl_805EDF58[1]) {",
 "C": "    u8 *top = lbl_805EDF58[0];\n    size = (size + 3) & ~3;\n    lbl_805EDF58[0] = top - size;\n    if (lbl_805EDF58[0] < lbl_805EDF58[1]) {",
 "D": "    if ((lbl_805EDF58[0] -= (size = (size + 3) & ~3)) < lbl_805EDF58[1]) {",
 "E": "    lbl_805EDF58[0] = lbl_805EDF58[0] + -(s32)(size = (size + 3) & ~3);\n    if (lbl_805EDF58[0] < lbl_805EDF58[1]) {",
}
BV = {k: v.replace("[0]", "[X]").replace("[1]", "[0]").replace("[X]", "[1]").replace(" - (", " + (").replace("-= (", "+= (").replace(" < ", " > ").replace("top - size", "top + size").replace("+ -(s32)", "+ ") for k, v in TV.items()}
REPL = {}
for k in TV:
    REPL[k] = [(T, TV[k]), (B, BV[k])]
T2 = T + """
        lbl_805EDF58[0] += size;"""
B2 = B + """
        lbl_805EDF58[1] -= size;"""
REPL = {
 "cse": [(T2, "    lbl_805EDF58[0] -= (size + 3) & ~3;\n    if (lbl_805EDF58[0] < lbl_805EDF58[1]) {\n        lbl_805EDF58[0] += (size + 3) & ~3;"),
         (B2, "    lbl_805EDF58[1] += (size + 3) & ~3;\n    if (lbl_805EDF58[1] > lbl_805EDF58[0]) {\n        lbl_805EDF58[1] -= (size + 3) & ~3;")],
 "cse2": [(T2, "    lbl_805EDF58[0] = lbl_805EDF58[0] - ((size + 3) & ~3);\n    if (lbl_805EDF58[0] < lbl_805EDF58[1]) {\n        lbl_805EDF58[0] = lbl_805EDF58[0] + ((size + 3) & ~3);"),
          (B2, "    lbl_805EDF58[1] = lbl_805EDF58[1] + ((size + 3) & ~3);\n    if (lbl_805EDF58[1] > lbl_805EDF58[0]) {\n        lbl_805EDF58[1] = lbl_805EDF58[1] - ((size + 3) & ~3);")],
}
REPL = {}
for t in ("RwInt32", "u32", "s32", "int", "unsigned short"):
    REPL["p_" + t.replace(" ", "_")] = [("void *fn_8049B8BC(RwUInt32 size) {", "void *fn_8049B8BC(%s size) {" % t), ("void *fn_8049B92C(RwUInt32 size) {", "void *fn_8049B92C(%s size) {" % t)]
G = "u8 *lbl_805EDF58[2] = {0, 0};"
for t in ("char", "RwInt8", "s8"):
    REPL["g_" + t] = [(G, G.replace("u8 *", t + " *"))]
REPL["g_struct"] = [(G, "struct { u8 *top; u8 *bottom; } lbl_805EDF58s = {0, 0};\n#define lbl_805EDF58 ((u8 **)&lbl_805EDF58s)")]
