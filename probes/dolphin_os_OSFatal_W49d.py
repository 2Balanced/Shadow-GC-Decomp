"""Wave 49 (agent s1), round 4: clear-loop counters of other scopes and steps, aimed at making the
induction value of 24 * (i / 8) a late node (see round 3)."""
SCORE = ["ScreenReport"]
CL = "        for (i = 0; i < 24; ++i) {\n            j = 24 * (i / 8) + (i % 8);\n"
END = "            image[j + 16] = 0;\n        }\n"
REPL = {
    "block_l": [(CL, "        {\n        u32 l;\n        for (l = 0; l < 24; ++l) {\n            j = 24 * (l / 8) + (l % 8);\n"),
                (END, "            image[j + 16] = 0;\n        }\n        }\n")],
    "block_lj": [(CL, "        {\n        u32 l;\n        u32 m;\n        for (l = 0; l < 24; ++l) {\n            m = 24 * (l / 8) + (l % 8);\n"),
                 (END, "            image[m + 16] = 0;\n        }\n        }\n"),
                 ("            image[j + 0] = 0;\n            image[j + 8] = 0;\n", "            image[m + 0] = 0;\n            image[m + 8] = 0;\n")],
    "step1": [(CL, CL.replace("++i", "i += 1"))],
    "post": [(CL, CL.replace("++i", "i++"))],
    "u8i": [(CL, "        for (i = 0; i < 24; ++i) {\n            j = 24 * ((u8)i / 8) + (i % 8);\n")],
    "imgptr": [("            image[j + 0] = 0;\n            image[j + 8] = 0;\n            image[j + 16] = 0;\n",
                "            *(image + j + 0) = 0;\n            *(image + j + 8) = 0;\n            *(image + j + 16) = 0;\n")],
}
