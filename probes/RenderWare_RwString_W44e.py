# Wave 44: _rwStringStreamFindAndRead (fn_80483060): the unicode reader's remaining length as a
# local declared after the others (5 rows in W44d: the copy is not merged with the parameter);
# ways of forming the copy, and copy propagation switched off around the reader and the function.
import os, itertools, importlib.util
_p = os.path.join(os.path.dirname(__file__), "RenderWare_RwString_W44.py")
_s = importlib.util.spec_from_file_location("w44", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCORE = ["fn_80483060"]
_src = _m._src
FA = _src.index("/* _rwStringStreamFindAndRead:")
FOLD = _src[FA:]
def body(remform, tail):
    d = "    u16 buffer[64];\n    char *out;\n    RwBool allocated = FALSE;\n    u32 count;\n    u32 i;\n    u32 chars;\n"
    pre = ""
    if remform == "init": d += "    u32 remaining = length;\n"
    elif remform == "assign": d += "    u32 remaining;\n"; pre = "    remaining = length;\n"
    elif remform == "late": d += "    u32 remaining;\n"
    first = "length" if remform == "late" else "remaining"
    return _m.UHEAD + "\n" + d + "\n" + pre + """    if (!string) {
        string = (char *)RwEngineInstance->memoryFuncs.rwmalloc(%(F)s, 0x30002);
        if (!string) {
            RWERROR((0x80000013, %(F)s));
            return NULL;
        }
        allocated = TRUE;
    }
    out = string;
""" % {"F": first} + ("    remaining = length;\n" if remform == "late" else "") + tail
TAILW = """    while (remaining > 0) {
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
"""
TAILF = TAILW.replace("    while (remaining > 0) {", "    for (; remaining > 0; remaining -= count) {").replace("        remaining -= count;\n", "")
REPL = {}
for rk in ("init", "assign", "late"):
    for tk, tl in (("w", TAILW), ("f", TAILF)):
        b = body(rk, tl)
        REPL["%s_%s" % (rk, tk)] = [(_m.UOLD, b)]
        for pk in ("opt_propagation", "opt_common_subs", "opt_lifetimes", "opt_dead_assignments"):
            REPL["%s_%s_%s_inl" % (rk, tk, pk)] = [(_m.UOLD, "#pragma %s off\n" % pk + b + "#pragma %s reset\n" % pk)]
            REPL["%s_%s_%s_fn" % (rk, tk, pk)] = [(_m.UOLD, b), (FOLD, "#pragma %s off\n" % pk + FOLD + "#pragma %s reset\n" % pk)]
