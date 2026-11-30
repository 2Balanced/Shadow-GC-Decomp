# Wave 43: _rwStringStreamFindAndRead (fn_80483060): the two readers' chunk counts written in
# different forms (each reader on its own), with the string reader's count/out declaration order.
SCORE = ["fn_80483060"]
OLD1 = "        count = (length > 64) ? 64 : length;"
OLD2 = "        count = (length > 128) ? 128 : length;"
FORMS = {
    "tern": "        count = (length > %d) ? %d : length;",
    "ifelse": "        if (length > %d) {\n            count = %d;\n        } else {\n            count = length;\n        }",
    "default": "        count = %d;\n        if (length <= %d) {\n            count = length;\n        }",
    "tern2": "        count = (length <= %d) ? length : %d;",
    "min": "        count = length;\n        if (count > %d) {\n            count = %d;\n        }",
    "ifelse2": "        if (length <= %d) {\n            count = length;\n        } else {\n            count = %d;\n        }",
}
def fill(f, n):
    if "length <= %d) ? length" in f or "if (length <= %d) {\n            count = length;\n        } else" in f:
        return f % (n, n)
    return f % (n, n)
DECL1_OLD = "    char buffer[64];\n    u32 count;\n    char *out;\n"
REPL = {}
for f1k, f1 in FORMS.items():
    for f2k, f2 in FORMS.items():
        for d1 in ("co", "oc"):
            decl1 = "    char buffer[64];\n" + ("    u32 count;\n    char *out;\n" if d1 == "co" else "    char *out;\n    u32 count;\n")
            REPL["%s_%s_%s" % (f1k, f2k, d1)] = [(OLD1, fill(f1, 64)), (OLD2, fill(f2, 128)), (DECL1_OLD, decl1)]
