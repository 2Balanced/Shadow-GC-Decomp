"""Wave 49 (agent s1), round 2: retail initialises the clear loop's counter before its induction
value (li r4,0; li r5,0), this source after it: loop forms that put the counter's
initialisation in a block of its own."""
SCORE = ["ScreenReport"]
CL = """        for (i = 0; i < 24; ++i) {
            j = 24 * (i / 8) + (i % 8);
            image[j + 0] = 0;
            image[j + 8] = 0;
            image[j + 16] = 0;
        }
"""
BODY = """            j = 24 * (i / 8) + (i % 8);
            image[j + 0] = 0;
            image[j + 8] = 0;
            image[j + 16] = 0;
"""
REPL = {
    "dowhile": [(CL, "        i = 0;\n        do {\n" + BODY + "        } while (++i < 24);\n")],
    "dowhile2": [(CL, "        i = 0;\n        do {\n" + BODY + "            ++i;\n        } while (i < 24);\n")],
    "while": [(CL, "        i = 0;\n        while (i < 24) {\n" + BODY + "            ++i;\n        }\n")],
    "ne": [(CL, CL.replace("i < 24", "i != 24"))],
    "le": [(CL, CL.replace("i < 24", "i <= 23"))],
    "goto": [(CL, "        i = 0;\n    clear:\n" + BODY.replace("            ", "        ") + "        if (++i < 24) goto clear;\n")],
    "init_early": [("        if (xfbW - 48 < xpos) {\n", "        i = 0;\n        if (xfbW - 48 < xpos) {\n"), (CL, CL.replace("for (i = 0;", "for (;"))],
}
