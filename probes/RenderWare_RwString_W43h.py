# Wave 43: _rwStringStreamFindAndRead (fn_80483060): with the string reader's count as a default
# (declared after its output pointer), shapes of the unicode reader.
import os, itertools
SCORE = ["fn_80483060"]
OLD1 = "        count = (length > 64) ? 64 : length;"
NEW1 = "        count = 64;\n        if (length <= 64) {\n            count = length;\n        }"
DECL1_OLD = "    char buffer[64];\n    u32 count;\n    char *out;\n"
DECL1_NEW = "    char buffer[64];\n    char *out;\n    u32 count;\n"
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwString.c"), encoding="utf-8").read()
UHEAD = "static inline char *UnicodeStringStreamRead(char *string, RwStream *stream, u32 length) {"
_a = _src.index(UHEAD)
_b = _src.index("\n}\n", _a) + 3
UOLD = _src[_a:_b]
COUNTS = {
 "t": "        count = (length > 128) ? 128 : length;\n",
 "d": "        count = 128;\n        if (length <= 128) {\n            count = length;\n        }\n",
 "i": "        if (length > 128) {\n            count = 128;\n        } else {\n            count = length;\n        }\n",
}
ALLOCS = {
 # allocated set after the allocation
 "a1": ("    RwBool allocated = FALSE;\n", """    if (!string) {
        string = (char *)RwEngineInstance->memoryFuncs.rwmalloc(length, 0x30002);
        if (!string) {
            RWERROR((0x80000013, length));
            return NULL;
        }
        allocated = TRUE;
    }
"""),
 # allocated decided first
 "a2": ("    RwBool allocated;\n", """    allocated = FALSE;
    if (!string) {
        string = (char *)RwEngineInstance->memoryFuncs.rwmalloc(length, 0x30002);
        if (!string) {
            RWERROR((0x80000013, length));
            return NULL;
        }
        allocated = TRUE;
    }
"""),
 "a3": ("    RwBool allocated = FALSE;\n", """    if (string == NULL) {
        allocated = TRUE;
        string = (char *)RwEngineInstance->memoryFuncs.rwmalloc(length, 0x30002);
        if (!string) {
            RWERROR((0x80000013, length));
            return NULL;
        }
    }
"""),
}
LOOPS = {
 "l1": """        length -= count;
        for (i = 0; i < count / 2; i++) {
            out[i] = (char)buffer[i];
        }
        out += count / 2;
""",
 "l2": """        length -= count;
        count /= 2;
        for (i = 0; i < count; i++) {
            out[i] = (char)buffer[i];
        }
        out += count;
""",
 "l3": """        length -= count;
        for (i = 0; i < count / 2; i++) {
            *out++ = (char)buffer[i];
        }
""",
}
def ubody(cnt, alloc, loop, order):
    decl_alloc, alloc_code = ALLOCS[alloc]
    D = {"b": "    u16 buffer[64];\n", "c": "    u32 count;\n", "o": "    char *out;\n", "a": decl_alloc}
    decls = "".join(D[k] for k in order)
    return UHEAD + "\n" + decls + "\n" + alloc_code + """    out = string;
    while (length > 0) {
        u32 i;
""" + cnt + """        if (count != fn_80480D4C(stream, buffer, count)) {
            if (allocated) {
                RwEngineInstance->memoryFuncs.rwfree(string);
            }
            return NULL;
        }
""" + loop + """    }
    return string;
}
"""
REPL = {}
for ck in COUNTS:
    for ak in ALLOCS:
        for lk in LOOPS:
            for order in ("bcoa", "boca", "abco", "aocb", "obca", "cboa"):
                REPL["%s_%s_%s_%s" % (ck, ak, lk, order)] = [(OLD1, NEW1), (DECL1_OLD, DECL1_NEW), (UOLD, ubody(COUNTS[ck], ak, LOOPS[lk], order))]
