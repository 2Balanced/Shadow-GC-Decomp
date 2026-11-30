# Wave 44: _rwStringStreamFindAndRead (fn_80483060): the unicode reader's parameter order, a local
# for the string it returns, a local for the remaining length, and the order of the output pointer
# and the allocation flag (character count as a variable throughout).
import os, itertools, importlib.util
_p = os.path.join(os.path.dirname(__file__), "RenderWare_RwString_W44.py")
_s = importlib.util.spec_from_file_location("w44", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCORE = ["fn_80483060"]
CALL = "            return UnicodeStringStreamRead(string, stream, length);"
P = {"s": ("char *string", "string"), "r": ("RwStream *stream", "stream"), "l": ("u32 length", "length")}
def body(porder, base, rem, oa):
    S = "base" if base else "string"
    L = "remaining" if rem else "length"
    head = "static inline char *UnicodeStringStreamRead(" + ", ".join(P[k][0] for k in porder) + ") {"
    loc = {"o": "    char *out;\n", "a": "    RwBool allocated = FALSE;\n"}
    d = "    u16 buffer[64];\n"
    if base == 1: d += "    char *base = string;\n"
    if rem == 1: d += "    u32 remaining = length;\n"
    d += "".join(loc[k] for k in oa)
    d += "    u32 count;\n    u32 i;\n    u32 chars;\n"
    if base == 2: d += "    char *base = string;\n"
    if rem == 2: d += "    u32 remaining = length;\n"
    return head + "\n" + d + """
    if (!%(S)s) {
        %(S)s = (char *)RwEngineInstance->memoryFuncs.rwmalloc(%(L)s, 0x30002);
        if (!%(S)s) {
            RWERROR((0x80000013, %(L)s));
            return NULL;
        }
        allocated = TRUE;
    }
    out = %(S)s;
    while (%(L)s > 0) {
        count = (%(L)s > 128) ? 128 : %(L)s;
        if (count != fn_80480D4C(stream, buffer, count)) {
            if (allocated) {
                RwEngineInstance->memoryFuncs.rwfree(%(S)s);
            }
            return NULL;
        }
        %(L)s -= count;
        chars = count / 2;
        for (i = 0; i < chars; i++) {
            out[i] = (char)buffer[i];
        }
        out += chars;
    }
    return %(S)s;
}
""" % {"S": S, "L": L}
REPL = {}
for porder in itertools.permutations("srl"):
    call = "            return UnicodeStringStreamRead(" + ", ".join(P[k][1] for k in porder) + ");"
    for base in (0, 1, 2):
        for rem in (0, 1, 2):
            for oa in ("oa", "ao"):
                REPL["p%s_b%d_r%d_%s" % ("".join(porder), base, rem, oa)] = [(_m.UOLD, body(porder, base, rem, oa)), (CALL, call)]
