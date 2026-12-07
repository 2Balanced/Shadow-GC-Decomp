"""Wave 55 (R5): fn_80465ED4 - memcpy is implicitly declared in this unit; a prototype whose size
parameter is another integer type makes the size conversion an expression the inner loop hoists
(wave 44: int/long conversions are hoisted), numbering it with the loop's own temporaries."""
SCORE = ["fn_80465ED4"]
ANCH = "u32 *fn_80465ED4("
SZ = "        u32 size = rwElementSize("
REPL = {}
PROTOS = {
 "ul": "void *memcpy(void *dst, const void *src, unsigned long size);\n",
 "ui": "void *memcpy(void *dst, const void *src, unsigned int size);\n",
 "si": "void *memcpy(void *dst, const void *src, int size);\n",
 "sl": "void *memcpy(void *dst, const void *src, long size);\n",
 "us": "void *memcpy(void *dst, const void *src, unsigned short size);\n",
}
for k, p in PROTOS.items():
    REPL[k] = [(ANCH, p + ANCH)]
    for t in ("s32", "int", "unsigned int"):
        REPL[k + "_" + t.replace(" ", "")] = [(ANCH, p + ANCH), (SZ, SZ.replace("u32 size", t + " size"))]
for t in ("s32", "int", "unsigned int"):
    REPL["none_" + t.replace(" ", "")] = [(SZ, SZ.replace("u32 size", t + " size"))]
