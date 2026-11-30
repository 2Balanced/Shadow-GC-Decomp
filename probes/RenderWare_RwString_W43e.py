# Wave 43: _rwStringStreamFindAndRead (fn_80483060): with the string reader's count written as a
# default (64, then the length when it is smaller) declared after its output pointer, the unicode
# reader's count forms and declaration orders.
import itertools
SCORE = ["fn_80483060"]
OLD1 = "        count = (length > 64) ? 64 : length;"
NEW1 = "        count = 64;\n        if (length <= 64) {\n            count = length;\n        }"
DECL1_OLD = "    char buffer[64];\n    u32 count;\n    char *out;\n"
DECL1_NEW = "    char buffer[64];\n    char *out;\n    u32 count;\n"
OLD2 = "        count = (length > 128) ? 128 : length;"
FORMS = {
    "tern": "        count = (length > 128) ? 128 : length;",
    "ifelse": "        if (length > 128) {\n            count = 128;\n        } else {\n            count = length;\n        }",
    "default": "        count = 128;\n        if (length <= 128) {\n            count = length;\n        }",
    "min": "        count = length;\n        if (count > 128) {\n            count = 128;\n        }",
}
DECL2_OLD = "    u16 buffer[64];\n    u32 count;\n    char *out;\n    RwBool allocated = FALSE;\n"
D2 = {"b": "    u16 buffer[64];\n", "c": "    u32 count;\n", "o": "    char *out;\n", "a": "    RwBool allocated = FALSE;\n"}
REPL = {}
for fk, f in FORMS.items():
    for perm in itertools.permutations("bcoa"):
        decl2 = "".join(D2[k] for k in perm)
        REPL["%s_%s" % (fk, "".join(perm))] = [(OLD1, NEW1), (DECL1_OLD, DECL1_NEW), (OLD2, f), (DECL2_OLD, decl2)]
