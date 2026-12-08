"""cftcnv wave 59 (C5): fn_80408740's entry block order (loop forms that might split the
preheader from the entry block)."""
SCORE = ["fn_80408740"]
NL = chr(10)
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
    j = 0;
"""
BODY = """        cb[i][3] = 2.017f * (Float32)(i - 128) + 0.5f;
        cb[i][2] = -0.392f * (Float32)(i - 128) + 0.5f;
        cb[i][1] = 0.0f;
        cb[i][0] = 0.0f;
        cr[i][3] = 0.0f;
        cr[i][2] = -0.813f * (Float32)(i - 128) + 0.5f;
        cr[i][1] = 1.596f * (Float32)(i - 128) + 0.5f;
        cr[i][0] = 0.0f;
"""
REPL = {"base": []}
REPL["dowhile"] = [(OLD, "    i = 0;\n    do {\n" + BODY + "        i++;\n    } while (i < 256);\n    j = 0;\n")]
REPL["goto"] = [(OLD, "    i = 0;\nloop:\n" + BODY + "    i++;\n    if (i < 256) goto loop;\n    j = 0;\n")]
REPL["idx"] = [(OLD, OLD.replace("cb[i]", "tbl[i + 0x100]").replace("cr[i]", "tbl[i + 0x200]"))]
REPL["noconv"] = [(OLD, OLD.replace("(Float32)(i - 128)", "(Float32)i"))]
REPL["nofl"] = [(OLD, OLD.replace("2.017f * (Float32)(i - 128) + 0.5f", "0.5f").replace("-0.392f * (Float32)(i - 128) + 0.5f", "-0.392f").replace("-0.813f * (Float32)(i - 128) + 0.5f", "-0.813f").replace("1.596f * (Float32)(i - 128) + 0.5f", "1.596f"))]
