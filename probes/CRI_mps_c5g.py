OLD = """    if (*(const unsigned char *)&mps_endian != 1) {
        for (;;) {
            ((void (*)(void))-1)();
        }
    }
"""
REPL = {
    "e1": [(OLD, OLD.replace("        }\n    }\n", "        }\n        return -1;\n    }\n"))],
    "e2": [(OLD, OLD.replace("        }\n    }\n", "        }\n        return 0;\n    }\n"))],
    "e3": [(OLD, OLD.replace("        }\n    }\n", "        }\n        return;\n    }\n"))],
    "e4": [(OLD, "    if (*(const unsigned char *)&mps_endian != 1) {\n        while (1) {\n            ((void (*)(void))-1)();\n        }\n    }\n")],
}
SCORE = ["fn_803D4F90"]
