# Wave 44: _rwStringStreamFindAndRead (fn_80483060): the unicode reader's remaining length as a
# local declared last (W44d/W44e, 5 rows: the parameter keeps a register of its own up to the
# loop). The parameter's type, a pointer to the caller's length, the allocation's size argument.
import os, itertools, importlib.util
_p = os.path.join(os.path.dirname(__file__), "RenderWare_RwString_W44.py")
_s = importlib.util.spec_from_file_location("w44", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCORE = ["fn_80483060"]
CALL = "            return UnicodeStringStreamRead(string, stream, length);"
def body(ptype, init, first):
    head = "static inline char *UnicodeStringStreamRead(char *string, RwStream *stream, %s) {" % ptype
    d = "    u16 buffer[64];\n    char *out;\n    RwBool allocated = FALSE;\n    u32 count;\n    u32 i;\n    u32 chars;\n    u32 remaining = %s;\n" % init
    return head + "\n" + d + """
    if (!string) {
        string = (char *)RwEngineInstance->memoryFuncs.rwmalloc(%(F)s, 0x30002);
        if (!string) {
            RWERROR((0x80000013, %(F)s));
            return NULL;
        }
        allocated = TRUE;
    }
    out = string;
    while (remaining > 0) {
        count = (remaining > 128) ? 128 : remaining;
        if (count != fn_80480D4C(stream, buffer, count)) {
            if (allocated) {
                RwEngineInstance->memoryFuncs.rwfree(string);
            }
            return NULL;
        }
        remaining -= count;
        chars = count / 2;
        for (i = 0; i < chars; i++) {
            out[i] = (char)buffer[i];
        }
        out += chars;
    }
    return string;
}
""" % {"F": first}
REPL = {
 "ptr": [(_m.UOLD, body("u32 *length", "*length", "remaining")), (CALL, CALL.replace("length)", "&length)"))],
 "cptr": [(_m.UOLD, body("const u32 *length", "*length", "remaining")), (CALL, CALL.replace("length)", "&length)"))],
 "const": [(_m.UOLD, body("const u32 length", "length", "remaining"))],
 "s32": [(_m.UOLD, body("s32 length", "length", "remaining"))],
 "s32c": [(_m.UOLD, body("s32 length", "(u32)length", "remaining"))],
 "u16x": [(_m.UOLD, body("u32 length", "length * sizeof(char)", "remaining"))],
 "plus0": [(_m.UOLD, body("u32 length", "length + 0", "remaining"))],
 "size": [(_m.UOLD, body("u32 length", "length", "remaining * sizeof(char)"))],
}
