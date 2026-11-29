# Wave 42: _rwStringStreamFindAndRead (fn_80483060): the inlined readers' chunk count (retail keeps
# it in r31 in the first reader), its assignment and the declaration orders.
import itertools
OLD1 = "        count = (length > 64) ? 64 : length;"
OLD2 = "        count = (length > 128) ? 128 : length;"
FORMS = {
    "tern": ("        count = (length > %d) ? %d : length;", 2),
    "ifelse": ("        if (length > %d) {\n            count = %d;\n        } else {\n            count = length;\n        }", 2),
    "default": ("        count = %d;\n        if (length <= %d) {\n            count = length;\n        }", 2),
    "tern2": ("        count = (length <= %d) ? length : %d;", 2),
    "min": ("        count = length;\n        if (count > %d) {\n            count = %d;\n        }", 2),
}
DECL1_OLD = "    char buffer[64];\n    u32 count;\n    char *out;\n"
DECL2_OLD = "    u16 buffer[64];\n    u32 count;\n    char *out;\n    RwBool allocated = FALSE;\n"
REPL = {}
for fk, (fmt, n) in FORMS.items():
    f1 = fmt % (64, 64)
    f2 = fmt % (128, 128)
    for d1 in ("co", "oc"):
        decl1 = "    char buffer[64];\n" + ("    u32 count;\n    char *out;\n" if d1 == "co" else "    char *out;\n    u32 count;\n")
        REPL["%s_%s" % (fk, d1)] = [(OLD1, f1), (OLD2, f2), (DECL1_OLD, decl1)]
SCORE = ["fn_80483060"]
OLDCALL = "        if (type == 2) {\n            return StringStreamRead(string, stream, length);\n        } else if (type == 0x13) {"
INLINED = """        if (type == 2) {
            char buffer[64];
            u32 count;
            char *out;

            if (!string) {
                string = (char *)RwEngineInstance->memoryFuncs.rwmalloc(length, 0x30002);
                if (!string) {
                    RWERROR((0x80000013, length));
                    return NULL;
                }
            }
            out = string;
            while (length > 0) {
                u32 i;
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
        } else if (type == 0x13) {"""
REPL["direct"] = [(OLDCALL, INLINED)]
REPL["direct_oc"] = [(OLDCALL, INLINED.replace("            u32 count;\n            char *out;\n", "            char *out;\n            u32 count;\n"))]
OUTER = "    u32 type;\n    u32 length;\n    u32 version;\n"
for perm in itertools.permutations(["    u32 type;\n", "    u32 length;\n", "    u32 version;\n", "    u32 count;\n", "    char *out;\n"]):
    name = "top_" + "".join(p.strip()[4:6].strip(" *;") for p in perm)
    REPL[name] = [(OLDCALL, INLINED.replace("            u32 count;\n            char *out;\n", "")), (OUTER, "".join(perm))]
