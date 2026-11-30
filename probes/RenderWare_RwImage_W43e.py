# Wave 43: the path search (fn_804886CC): shapes of the inlined scratch-buffer helper (ImageScratch)
# and of the buffer sizes passed to it.
import os
NL = chr(10)
SCORE = ["fn_804886CC", "fn_804885DC"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwImage.c"), encoding="utf-8").read()
HEAD = "static inline char *ImageScratch(s32 size) {"
_a = _src.index(HEAD)
_b = _src.index(NL + "}" + NL, _a) + 3
OLD = _src[_a:_b]
V = {
 "memtop": """static inline char *ImageScratch(s32 size) {
    char *mem;

    if (size > IMAGEGLOBAL(scratchMemSize)) {
        if (IMAGEGLOBAL(scratchMem)) {
            mem = (char *)RwEngineInstance->memoryFuncs.rwrealloc(IMAGEGLOBAL(scratchMem), size,
                                                                  0x1040018);
        } else {
            mem = (char *)RwEngineInstance->memoryFuncs.rwmalloc(size, 0x1040018);
        }
        if (!mem) {
            RWERROR((0x80000013, size));
            return NULL;
        }
        IMAGEGLOBAL(scratchMem) = mem;
        IMAGEGLOBAL(scratchMemSize) = size;
    }
    return IMAGEGLOBAL(scratchMem);
}
""",
 "result": """static inline char *ImageScratch(s32 size) {
    char *result = IMAGEGLOBAL(scratchMem);

    if (size > IMAGEGLOBAL(scratchMemSize)) {
        char *mem;

        if (IMAGEGLOBAL(scratchMem)) {
            mem = (char *)RwEngineInstance->memoryFuncs.rwrealloc(IMAGEGLOBAL(scratchMem), size,
                                                                  0x1040018);
        } else {
            mem = (char *)RwEngineInstance->memoryFuncs.rwmalloc(size, 0x1040018);
        }
        if (!mem) {
            RWERROR((0x80000013, size));
            return NULL;
        }
        IMAGEGLOBAL(scratchMem) = mem;
        IMAGEGLOBAL(scratchMemSize) = size;
        result = mem;
    }
    return result;
}
""",
}
REPL = {"asis": []}
for k, v in V.items():
    REPL[k] = [(OLD, v)]
# the size in a local of the caller
C_OLD = "        char *buffer = ImageScratch(RWSTRLEN(name) + extraSize);\n"
C_NEW = "        s32 size = RWSTRLEN(name) + extraSize;\n        char *buffer = ImageScratch(size);\n"
if C_OLD in _src:
    REPL["callsize"] = [(C_OLD, C_NEW)]
    for k, v in V.items():
        REPL[k + "_callsize"] = [(OLD, v), (C_OLD, C_NEW)]
