# Wave 44: _rwStringStreamFindAndRead (fn_80483060): which feature of the unicode reader turns its
# saved-register order around (experiments; the reader stripped down to the string reader's shape,
# then the flag, the free and the character count put back one at a time).
import os, importlib.util
_p = os.path.join(os.path.dirname(__file__), "RenderWare_RwString_W44.py")
_s = importlib.util.spec_from_file_location("w44", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCORE = ["fn_80483060"]
def body(flag, free, half, cform="d", decl="oc"):
    d = "    u16 buffer[64];\n"
    if flag and decl.startswith("a"):
        d += "    RwBool allocated = FALSE;\n"
    d += "    char *out;\n    u32 count;\n" if "oc" in decl else "    u32 count;\n    char *out;\n"
    if half:
        d += "    u32 i;\n    u32 chars;\n"
    if flag and not decl.startswith("a"):
        d += "    RwBool allocated = FALSE;\n"
    cnt = {"d": "        count = 128;\n        if (length <= 128) {\n            count = length;\n        }\n",
           "t": "        count = (length > 128) ? 128 : length;\n"}[cform]
    return _m.UHEAD + "\n" + d + """
    if (!string) {
        string = (char *)RwEngineInstance->memoryFuncs.rwmalloc(length, 0x30002);
        if (!string) {
            RWERROR((0x80000013, length));
            return NULL;
        }
""" + ("        allocated = TRUE;\n" if flag else "") + """    }
    out = string;
    while (length > 0) {
""" + ("" if half else "        u32 i;\n") + cnt + """        if (count != fn_80480D4C(stream, buffer, count)) {
""" + ("            if (allocated) {\n                RwEngineInstance->memoryFuncs.rwfree(string);\n            }\n" if free else "") + """            return NULL;
        }
        length -= count;
""" + ("""        chars = count / 2;
        for (i = 0; i < chars; i++) {
            out[i] = (char)buffer[i];
        }
        out += chars;
""" if half else """        for (i = 0; i < count / 2; i++) {
            out[i] = (char)buffer[i];
        }
        out += count / 2;
""") + """    }
    return string;
}
"""
REPL = {}
for cf in "dt":
    for dk in ("oc", "co", "aoc", "aco"):
        for flag, free, half in ((0,0,0),(0,0,1),(1,0,0),(1,1,0),(1,1,1),(1,0,1)):
            if dk.startswith("a") and not flag: continue
            REPL["%s_%s_f%d%d%d" % (cf, dk, flag, free, half)] = [(_m.UOLD, body(flag, free, half, cf, dk))]
