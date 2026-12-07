SCORE = ["fn_803F5134"]
OLD = """        for (n = 0; n < 16; n++) {
            if (off > total) {
                break;
            }
            off += fsize;
        }
"""
V = {
"L3": "        for (n = 0; n < 16;) {\n            if (off > total) {\n                break;\n            }\n            off += fsize;\n            n++;\n        }\n",
"L5": "        n = 0;\n        do {\n            if (off > total) {\n                break;\n            }\n            off += fsize;\n        } while (++n < 16);\n",
"L10": "        for (n = 0; n < 16 && off <= total; n++, off += fsize) {\n        }\n",
"L11": "        for (n = 0; n < 16; n++) {\n            if (off > total) {\n                goto done;\n            }\n            off += fsize;\n        }\n    done:\n",
"L12": "        n = 0;\n        while (n < 16) {\n            if (off > total) {\n                break;\n            }\n            n++;\n            off += fsize;\n        }\n",
"L13": "        n = 0;\n        for (;;) {\n            if (n >= 16 || off > total) {\n                break;\n            }\n            off += fsize;\n            n++;\n        }\n",
"L14": "        for (n = 0; n < 16; n++) {\n            if (off <= total) {\n                off += fsize;\n            } else {\n                break;\n            }\n        }\n",
"L15": "        for (n = 0; n < 16; n++) {\n            if (off > total) {\n                break;\n            }\n            off += fsize;\n        }\n        n = n;\n",
}
REPL = {}
for k, v in V.items():
    REPL[k] = [(OLD, v)]
