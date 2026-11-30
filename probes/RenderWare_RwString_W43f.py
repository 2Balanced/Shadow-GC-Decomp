# Wave 43: _rwStringStreamFindAndRead (fn_80483060): the readers' count forms x the string reader's
# count/out order x the unicode reader's declaration orders.
import itertools
SCORE = ["fn_80483060"]
OLD1 = "        count = (length > 64) ? 64 : length;"
OLD2 = "        count = (length > 128) ? 128 : length;"
FORMS = {
    "t": "        count = (length > %d) ? %d : length;",
    "i": "        if (length > %d) {\n            count = %d;\n        } else {\n            count = length;\n        }",
    "d": "        count = %d;\n        if (length <= %d) {\n            count = length;\n        }",
    "m": "        count = length;\n        if (count > %d) {\n            count = %d;\n        }",
}
DECL1_OLD = "    char buffer[64];\n    u32 count;\n    char *out;\n"
DECL2_OLD = "    u16 buffer[64];\n    u32 count;\n    char *out;\n    RwBool allocated = FALSE;\n"
D2 = {"b": "    u16 buffer[64];\n", "c": "    u32 count;\n", "o": "    char *out;\n", "a": "    RwBool allocated = FALSE;\n"}
REPL = {}
for f1k, f1 in FORMS.items():
    for d1 in ("co", "oc"):
        decl1 = "    char buffer[64];\n" + ("    u32 count;\n    char *out;\n" if d1 == "co" else "    char *out;\n    u32 count;\n")
        for f2k, f2 in FORMS.items():
            for perm in itertools.permutations("bcoa"):
                decl2 = "".join(D2[k] for k in perm)
                REPL["%s%s_%s%s" % (f1k, d1, f2k, "".join(perm))] = [(OLD1, f1 % (64, 64)), (DECL1_OLD, decl1), (OLD2, f2 % (128, 128)), (DECL2_OLD, decl2)]
