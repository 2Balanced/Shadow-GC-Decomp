# Wave 42: RwImageGammaCorrect (fn_804894B8): the colour loop's form (retail unrolls it by four).
OLD = """    while (count--) {
        dst->red = gamma[src->red];
        dst->green = gamma[src->green];
        dst->blue = gamma[src->blue];
        dst->alpha = src->alpha;
        dst++;
        src++;
    }"""
V = {
    "for_i": """    s32 i;

    for (i = 0; i < count; i++) {
        dst->red = gamma[src->red];
        dst->green = gamma[src->green];
        dst->blue = gamma[src->blue];
        dst->alpha = src->alpha;
        dst++;
        src++;
    }""",
    "for_idx": """    s32 i;

    for (i = 0; i < count; i++) {
        dst[i].red = gamma[src[i].red];
        dst[i].green = gamma[src[i].green];
        dst[i].blue = gamma[src[i].blue];
        dst[i].alpha = src[i].alpha;
    }""",
    "for_inc": """    s32 i;

    for (i = 0; i < count; i++, dst++, src++) {
        dst->red = gamma[src->red];
        dst->green = gamma[src->green];
        dst->blue = gamma[src->blue];
        dst->alpha = src->alpha;
    }""",
    "while_gt": """    while (count > 0) {
        dst->red = gamma[src->red];
        dst->green = gamma[src->green];
        dst->blue = gamma[src->blue];
        dst->alpha = src->alpha;
        dst++;
        src++;
        count--;
    }""",
    "for_down": """    for (; count > 0; count--) {
        dst->red = gamma[src->red];
        dst->green = gamma[src->green];
        dst->blue = gamma[src->blue];
        dst->alpha = src->alpha;
        dst++;
        src++;
    }""",
}
REPL = {"base": []}
for k, v in V.items():
    rep = [(OLD, v)]
    if "s32 i;" in v:
        rep.append(("    const u8 *gamma = IMAGEGLOBAL(gammaTable);\n\n" + v, "    const u8 *gamma = IMAGEGLOBAL(gammaTable);\n" + v))
    REPL[k] = [(OLD, v)]
SCORE = ["fn_804894B8"]
ANCH = "/* Puts the red, green and blue of count colours through the gamma table. */"
for p in ("opt_unroll_count 4", "opt_unroll_count 8", "opt_unroll_instr_count 64", "opt_unroll_instr_count 128",
          "opt_unroll_instr_count 100", "opt_unroll_instr_count 50", "unroll 4", "opt_unroll_loops on"):
    REPL["pragma_" + p.replace(" ", "_")] = [(ANCH, "#pragma " + p + "\n" + ANCH)]
ANCH2 = "/* RwImageGammaCorrect. */"
for p in ("opt_unroll_count 4", "opt_unroll_instr_count 100", "opt_unroll_instr_count 60", "opt_unroll_instr_count 80",
          "opt_unroll_instr_count 40", "opt_unroll_instr_count 30", "opt_unroll_count 3"):
    REPL["use_" + p.replace(" ", "_")] = [(ANCH2, "#pragma " + p + "\n" + ANCH2)]
BODY = """        dst->red = gamma[src->red];
        dst->green = gamma[src->green];
        dst->blue = gamma[src->blue];
        dst->alpha = src->alpha;
        dst++;
        src++;
"""
FORMS = {
    "cnt_ne": "    for (; count != 0; count--) {\n" + BODY + "    }",
    "cnt_post_gt": "    while (count-- > 0) {\n" + BODY + "    }",
    "cnt_pre": "    while (--count >= 0) {\n" + BODY + "    }",
    "cnt_u": "    u32 n = count;\n\n    while (n--) {\n" + BODY + "    }",
    "cnt_i_ne": "    s32 i;\n\n    for (i = count; i != 0; i--) {\n" + BODY + "    }",
    "cnt_i_gt": "    s32 i;\n\n    for (i = count; i > 0; i--) {\n" + BODY + "    }",
    "cnt_i_up_u": "    u32 i;\n\n    for (i = 0; i < (u32)count; i++) {\n" + BODY + "    }",
}
for k, v in FORMS.items():
    REPL[k] = [(OLD, v)]
