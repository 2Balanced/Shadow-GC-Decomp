# Wave 43: _rwStringStreamFindAndRead (fn_80483060): shapes of the inlined string reader's copy
# (a running position, the count at block scope, the count as a block local of the loop).
import itertools, os
OLD_HEAD = "static inline char *StringStreamRead(char *string, RwStream *stream, u32 length) {"
SCORE = ["fn_80483060"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwString.c"), encoding="utf-8").read()
_a = _src.index(OLD_HEAD)
_b = _src.index("\n}\n", _a) + 3
OLD = _src[_a:_b]
ALLOC = """    if (!string) {
        string = (char *)RwEngineInstance->memoryFuncs.rwmalloc(length, 0x30002);
        if (!string) {
            RWERROR((0x80000013, length));
            return NULL;
        }
    }
"""
SHAPES = {
 # running position
 "pos": ({"b": "char buffer[64]", "c": "u32 count", "p": "u32 pos", "i": "u32 i"}, ALLOC + """    pos = 0;
    while (length > 0) {
        count = (length > 64) ? 64 : length;
        if (count != fn_80480D4C(stream, buffer, count)) {
            return NULL;
        }
        length -= count;
        for (i = 0; i < count; i++) {
            string[pos + i] = buffer[i];
        }
        pos += count;
    }
    return string;
}
"""),
 # count local to the loop block
 "blk": ({"b": "char buffer[64]", "o": "char *out"}, ALLOC + """    out = string;
    while (length > 0) {
        u32 count = (length > 64) ? 64 : length;
        u32 i;

        if (count != fn_80480D4C(stream, buffer, count)) {
            return NULL;
        }
        length -= count;
        for (i = 0; i < count; i++) {
            out[i] = buffer[i];
        }
        out += count;
    }
    return string;
}
"""),
 # count and out at function scope, i too
 "fun": ({"b": "char buffer[64]", "c": "u32 count", "o": "char *out", "i": "u32 i"}, ALLOC + """    out = string;
    while (length > 0) {
        count = (length > 64) ? 64 : length;
        if (count != fn_80480D4C(stream, buffer, count)) {
            return NULL;
        }
        length -= count;
        for (i = 0; i < count; i++) {
            out[i] = buffer[i];
        }
        out += count;
    }
    return string;
}
"""),
 # pointers walking both
 "ptr": ({"b": "char buffer[64]", "c": "u32 count", "o": "char *out", "i": "u32 i", "s": "char *src"}, ALLOC + """    out = string;
    while (length > 0) {
        count = (length > 64) ? 64 : length;
        if (count != fn_80480D4C(stream, buffer, count)) {
            return NULL;
        }
        length -= count;
        src = buffer;
        for (i = 0; i < count; i++) {
            *out++ = *src++;
        }
    }
    return string;
}
"""),
}
REPL = {"asis": []}
for sk, (decl, body) in SHAPES.items():
    for perm in itertools.permutations(sorted(decl)):
        decls = "".join("    %s;\n" % decl[k] for k in perm)
        REPL[sk + "_" + "".join(perm)] = [(OLD, OLD_HEAD + "\n" + decls + "\n" + body)]
