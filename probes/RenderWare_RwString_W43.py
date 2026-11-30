# Wave 43: _rwStringStreamFindAndRead (fn_80483060): the inlined string reader walking its own
# parameter (the base kept in a local), in every declaration order.
import itertools
SYMBOLS = {}
OLD_HEAD = "static inline char *StringStreamRead(char *string, RwStream *stream, u32 length) {"
SCORE = ["fn_80483060"]
DECL = {"b": "char buffer[64]", "c": "u32 count", "s": "char *base", "i": "u32 i"}
BODY_A = """
    if (!string) {
        string = (char *)RwEngineInstance->memoryFuncs.rwmalloc(length, 0x30002);
        if (!string) {
            RWERROR((0x80000013, length));
            return NULL;
        }
    }
    base = string;
    while (length > 0) {
        count = (length > 64) ? 64 : length;
        if (count != fn_80480D4C(stream, buffer, count)) {
            return NULL;
        }
        length -= count;
        for (i = 0; i < count; i++) {
            string[i] = buffer[i];
        }
        string += count;
    }
    return base;
}
"""
import os
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwString.c"), encoding="utf-8").read()
_a = _src.index(OLD_HEAD)
_b = _src.index("\n}\n", _a) + 3
OLD = _src[_a:_b]
REPL = {"asis": []}
for perm in itertools.permutations("bcsi"):
    decls = "".join("    %s;\n" % DECL[k] for k in perm)
    REPL["walk_" + "".join(perm)] = [(OLD, OLD_HEAD + "\n" + decls + BODY_A)]
