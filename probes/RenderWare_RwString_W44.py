# Wave 44: _rwStringStreamFindAndRead (fn_80483060): the unicode reader's character count (half the
# byte count) as a variable of its own, in every declaration order, with both count forms.
import os, itertools
SCORE = ["fn_80483060"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwString.c"), encoding="utf-8").read()
UHEAD = "static inline char *UnicodeStringStreamRead(char *string, RwStream *stream, u32 length) {"
_a = _src.index(UHEAD)
_b = _src.index("\n}\n", _a) + 3
UOLD = _src[_a:_b]
COUNTS = {
 "t": "        count = (length > 128) ? 128 : length;\n",
 "d": "        count = 128;\n        if (length <= 128) {\n            count = length;\n        }\n",
}
D = {"c": "    u32 count;\n", "o": "    char *out;\n", "a": "    RwBool allocated = FALSE;\n", "h": "    u32 chars;\n", "i": "    u32 i;\n"}
def ubody(cnt, order, iscope):
    decls = "    u16 buffer[64];\n" + "".join(D[k] for k in order)
    return UHEAD + "\n" + decls + """
    if (!string) {
        string = (char *)RwEngineInstance->memoryFuncs.rwmalloc(length, 0x30002);
        if (!string) {
            RWERROR((0x80000013, length));
            return NULL;
        }
        allocated = TRUE;
    }
    out = string;
    while (length > 0) {
""" + ("        u32 i;\n" if iscope else "") + cnt + """        if (count != fn_80480D4C(stream, buffer, count)) {
            if (allocated) {
                RwEngineInstance->memoryFuncs.rwfree(string);
            }
            return NULL;
        }
        length -= count;
        chars = count / 2;
        for (i = 0; i < chars; i++) {
            out[i] = (char)buffer[i];
        }
        out += chars;
    }
    return string;
}
"""
REPL = {}
for ck in COUNTS:
    for perm in itertools.permutations("coah"):
        REPL["%s_%s_in" % (ck, "".join(perm))] = [(UOLD, ubody(COUNTS[ck], perm, True))]
    for perm in itertools.permutations("coahi"):
        REPL["%s_%s" % (ck, "".join(perm))] = [(UOLD, ubody(COUNTS[ck], perm, False))]
