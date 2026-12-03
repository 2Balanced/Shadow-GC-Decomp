SCORE = ["fn_803D1568"]
A = "/* Create. */\nSfxAHn *fn_803D1568(void) {"
BODY = "    hn->param0 = 0;\n    hn->param1 = 0x1F;\n    hn->param2 = 100;\n    hn->busy = 1;\n    hn->alpha0 = 0;\n    hn->alpha1 = 0x7F;\n    hn->alpha2 = 0xFF;\n    sfxa_pool.count++;\n    hn->used = 1;\n"
OLD = "    SfxAHn *hn = sfxa_search_free();\n    if (hn == 0) {\n        return hn;\n    }\n" + BODY + "    return hn;\n"
IND = BODY.replace("    ", "        ")
REPL = {
 "single": [(OLD, "    SfxAHn *hn = sfxa_search_free();\n    if (hn != 0) {\n" + IND + "    }\n    return hn;\n")],
 "init": [(A, "static inline void sfxa_InitHn(SfxAHn *hn) {\n" + BODY + "}\n\n" + A), (OLD, "    SfxAHn *hn = sfxa_search_free();\n    if (hn != 0) {\n        sfxa_InitHn(hn);\n    }\n    return hn;\n")],
 "init2": [(A, "static inline void sfxa_InitHn(SfxAHn *hn) {\n" + BODY + "}\n\n" + A), (OLD, "    SfxAHn *hn = sfxa_search_free();\n    if (hn == 0) {\n        return 0;\n    }\n    sfxa_InitHn(hn);\n    return hn;\n")],
 "init3": [(A, "static inline SfxAHn *sfxa_InitHn(SfxAHn *hn) {\n" + BODY + "    return hn;\n}\n\n" + A), (OLD, "    SfxAHn *hn = sfxa_search_free();\n    if (hn == 0) {\n        return 0;\n    }\n    return sfxa_InitHn(hn);\n")],
 "ret0": [(OLD, OLD.replace("        return hn;\n    }\n", "        return 0;\n    }\n"))],
 "ret0g": [(OLD, "    SfxAHn *hn = sfxa_search_free();\n    if (hn == 0) {\n        goto end;\n    }\n" + BODY + "end:\n    return hn;\n")],
}
