"""cftcnv wave 59 (C5): fn_80409D20 with retail's store order (y third)."""
SCORE = ["fn_80409D20"]
OLD = """        yv = 1.164f * (Float32)(i - 16);
        *y++ = yv;
        *cbg++ = -0.392f * (Float32)(i - 128);
        *cbb++ = 2.017f * (Float32)(i - 128);
"""
REPL = {"base": []}
REPL["y3"] = [(OLD, """        yv = 1.164f * (Float32)(i - 16);
        *cbg++ = -0.392f * (Float32)(i - 128);
        *cbb++ = 2.017f * (Float32)(i - 128);
        *y++ = yv;
""")]
