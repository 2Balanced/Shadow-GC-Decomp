"""Wave 49 (agent s1), round 5: forms that leave 24 * (i / 8) to the back end (a late temporary):
the term inside each store's address, a macro, an inline function's result, casts."""
SCORE = ["ScreenReport"]
CLB = """            j = 24 * (i / 8) + (i % 8);
            image[j + 0] = 0;
            image[j + 8] = 0;
            image[j + 16] = 0;
"""
def body(e):
    return "".join("            image[%s] = 0;\n" % e.replace("@", o) for o in ("0", "8", "16"))
FN = "static void ScreenReport(void *xfb,"
REPL = {
    "addr_whole": [(CLB, body("24 * (i / 8) + (i % 8) + @"))],
    "addr_mod_first": [(CLB, body("(i % 8) + 24 * (i / 8) + @"))],
    "addr_off_first": [(CLB, body("@ + 24 * (i / 8) + (i % 8)"))],
    "addr_paren": [(CLB, body("(24 * (i / 8) + (i % 8)) + @"))],
    "addr_j_mod": [(CLB, "            j = i % 8;\n" + body("24 * (i / 8) + j + @"))],
    "addr_j_row": [(CLB, "            j = i % 8;\n" + body("j + 24 * (i / 8) + @"))],
    "macro": [(FN, "#define ROW(i) (24 * ((i) / 8) + ((i) % 8))\n" + FN), (CLB, body("ROW(i) + @"))],
    "inline_fn": [(FN, "static inline u32 Row(u32 i) {\n    return 24 * (i / 8) + (i % 8);\n}\n\n" + FN),
                  (CLB, "            j = Row(i);\n            image[j + 0] = 0;\n            image[j + 8] = 0;\n            image[j + 16] = 0;\n")],
    "inline_fn_addr": [(FN, "static inline u32 Row(u32 i) {\n    return 24 * (i / 8) + (i % 8);\n}\n\n" + FN), (CLB, body("Row(i) + @"))],
    "inline_ptr": [(FN, "static inline u32 *Row(u32 *image, u32 i) {\n    return &image[24 * (i / 8) + (i % 8)];\n}\n\n" + FN),
                   (CLB, "            Row(image, i)[0] = 0;\n            Row(image, i)[8] = 0;\n            Row(image, i)[16] = 0;\n")],
    "cast_s32": [(CLB, CLB.replace("j = 24 * (i / 8) + (i % 8);", "j = (u32)(24 * (s32)(i / 8)) + (i % 8);"))],
    "cast_u16": [(CLB, CLB.replace("j = 24 * (i / 8) + (i % 8);", "j = 24 * (u16)(i / 8) + (i % 8);"))],
    "row_var_mul": [(CLB, CLB.replace("j = 24 * (i / 8) + (i % 8);", "j = (i / 8) * 24 + (i & 7);"))],
}
