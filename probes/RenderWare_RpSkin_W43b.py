"""Wave 43, RenderWare/RpSkin: fn_8044C8C0, weights and shift as induction variables of j."""
SCORE = ["fn_8044C8C0"]
L = """            weight = &weights->w[0];
            for (j = 0, shift = 0; j < skin->maxWeights; j++) {
                if (*weight != 0) {
                    bone = (u8)(*indices >> (shift));
"""
E = """                weight++;
                shift += 8;
            }
            weights++;
"""
V = {
 "w1": (L.replace("            weight = &weights->w[0];\n", "").replace("for (j = 0, shift = 0;", "for (j = 0;").replace("*weight != 0", "weights->w[j] != 0").replace("(shift)", "(j * 8)"),
        "            }\n            weights++;\n"),
 "w2": (L.replace("            weight = &weights->w[0];\n", "").replace("for (j = 0, shift = 0;", "for (j = 0;").replace("*weight != 0", "weights->w[j] != 0").replace("(shift)", "(j << 3)"),
        "            }\n            weights++;\n"),
 "w3": (L.replace("for (j = 0, shift = 0;", "for (j = 0;").replace("(shift)", "(j * 8)"),
        "                weight++;\n            }\n            weights++;\n"),
 "w4": (L.replace("            weight = &weights->w[0];\n", "").replace("for (j = 0, shift = 0;", "for (j = 0, shift = 0;").replace("*weight != 0", "weights->w[j] != 0"),
        "                shift += 8;\n            }\n            weights++;\n"),
}
REPL = {k: [(L, a), (E, b)] for k, (a, b) in V.items()}
