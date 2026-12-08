SCORE = ["fn_803F5134"]
INL0 = """    for (i = 0; i < n; i++) {
        SfdMpvFrmInit(&fr[i], &buf[i]);
    }
}
"""
C1 = "        SfdMpvInitFrmsN(fr, w->wk, 2);\n"
REPL = {"base": []}
REPL["v1"] = [(INL0, "    for (i = 0; i < n; i++, fr++) {\n        SfdMpvFrmInit(fr, &buf[i]);\n    }\n}\n")]
REPL["v2"] = [(INL0, "    for (i = 0; i < n; i++, fr++) {\n        SfdMpvFrmInit(fr, &buf[i]);\n    }\n}\n"),
              (C1, "        for (i = 0; i < 2; i++) {\n            SfdMpvFrmInit(&fr[i], &w->wk[i]);\n        }\n")]
REPL["v3"] = [(INL0, "    for (i = 0; i < n; i++, fr++, buf++) {\n        SfdMpvFrmInit(fr, buf);\n    }\n}\n")]
REPL["v4"] = [(INL0, "    for (i = 0; i < n; i++) {\n        SfdMpvFrmInit(fr, &buf[i]);\n        fr++;\n    }\n}\n")]
REPL["v5"] = [(INL0, "    for (i = 0; i < n; i++) {\n        SfdMpvFrmInit(&fr[i], buf++);\n    }\n}\n")]
REPL["v6"] = [(INL0, "    for (i = 0; i < n; i++, buf++) {\n        SfdMpvFrmInit(&fr[i], buf);\n    }\n}\n")]
REPL["v7"] = [(INL0, "    for (i = 0; i < n; i++) {\n        SfdMpvFrmInit(fr++, &buf[i]);\n    }\n}\n")]
