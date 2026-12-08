"""cftcnv wave 59 (C5): fn_80408740's first loop unrolled by hand (two entries per pass)."""
SCORE = ["fn_80408740"]
OLD = """    i = 0;
    while (i < 256) {
        cb[i][3] = 2.017f * (Float32)(i - 128) + 0.5f;
        cb[i][2] = -0.392f * (Float32)(i - 128) + 0.5f;
        cb[i][1] = 0.0f;
        cb[i][0] = 0.0f;
        cr[i][3] = 0.0f;
        cr[i][2] = -0.813f * (Float32)(i - 128) + 0.5f;
        cr[i][1] = 1.596f * (Float32)(i - 128) + 0.5f;
        cr[i][0] = 0.0f;
        i++;
    }
"""
B = """        cb[I][3] = 2.017f * (Float32)(I - 128) + 0.5f;
        cb[I][2] = -0.392f * (Float32)(I - 128) + 0.5f;
        cb[I][1] = 0.0f;
        cb[I][0] = 0.0f;
        cr[I][3] = 0.0f;
        cr[I][2] = -0.813f * (Float32)(I - 128) + 0.5f;
        cr[I][1] = 1.596f * (Float32)(I - 128) + 0.5f;
        cr[I][0] = 0.0f;
"""
REPL = {"base": []}
REPL["u2"] = [(OLD, "    i = 0;\n    while (i < 256) {\n" + B.replace("I", "i") + B.replace("I", "(i + 1)") + "        i += 2;\n    }\n")]
REPL["u2b"] = [(OLD, "    i = 0;\n    while (i < 256) {\n" + B.replace("I", "i") + "        i++;\n" + B.replace("I", "i") + "        i++;\n    }\n")]
REPL["u2p"] = [(OLD, "    i = 0;\n    while (i < 256) {\n" + B.replace("I", "i") + "        cb++;\n        cr++;\n" + B.replace("I", "i").replace("i - 128", "i - 127") + "        cb++;\n        cr++;\n        i += 2;\n    }\n".replace("cb[i]", "cb[0]"))]
