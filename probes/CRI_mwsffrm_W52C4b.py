SCORE = ["fn_804026E8"]
VID = "    if (fn_80401D54(sfh, &vid) != 1 || vid != 1) {\n        fn_80401FC0(sfh);\n        return;\n    }\n"
OPEN = "    sfh = fn_80401FEC(buf, len);\n    if (sfh == NULL) {\n        return;\n    }\n"
REPL = {}
REPL["base"] = []
REPL["bq"] = [(OPEN, "    {\n        void *q = fn_80401FEC(buf, len);\n        sfh = q;\n    }\n    if (sfh == NULL) {\n        return;\n    }\n")]
REPL["bv"] = [(VID, "    {\n        Sint32 r = fn_80401D54(sfh, &vid);\n        if (r != 1 || vid != 1) {\n            fn_80401FC0(sfh);\n            return;\n        }\n    }\n")]
REPL["bv2"] = [(VID, "    {\n        Sint32 r = fn_80401D54(sfh, &vid);\n        Sint32 v = vid;\n        if (r != 1 || v != 1) {\n            fn_80401FC0(sfh);\n            return;\n        }\n    }\n")]
REPL["bqv"] = REPL["bq"] + REPL["bv"]
REPL["bqv2"] = REPL["bq"] + REPL["bv2"]
REPL["bq2"] = [(OPEN, "    {\n        void *q = fn_80401FEC(buf, len);\n        if (q == NULL) {\n            return;\n        }\n        sfh = q;\n    }\n")]
