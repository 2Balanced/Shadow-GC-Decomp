"""fn_803EDED0 len register (wave 50, C4)."""
SCORE = ["fn_803EDED0"]
A = """    len -= 18;
    for (i = 0; i < len; i += 18) {
        if (fn_803A8DA8(p, lbl_80518598, 18) != 0) {
            work->read = fn_803EE000;
            break;
        }
        p += 18;
    }"""
REPL = {
 "inv": [(A, """    for (i = 0; i < len - 18; i += 18) {
        if (fn_803A8DA8(p, lbl_80518598, 18) != 0) {
            work->read = fn_803EE000;
            break;
        }
        p += 18;
    }""")],
 "whl": [(A, """    len -= 18;
    i = 0;
    while (i < len) {
        if (fn_803A8DA8(p, lbl_80518598, 18) != 0) {
            work->read = fn_803EE000;
            break;
        }
        p += 18;
        i += 18;
    }""")],
 "buf": [(A, A.replace("(p,", "(buf,").replace("p += 18", "buf += 18")), ("    u8 *p = buf;\n", "")],
 "bufinv": [(A, A.replace("(p,", "(buf,").replace("p += 18", "buf += 18").replace("    len -= 18;\n","").replace("i < len","i < len - 18")), ("    u8 *p = buf;\n", "")],
 "end": [(A, A.replace("    len -= 18;\n","    end = len - 18;\n").replace("i < len","i < end")), ("    s32 err;\n    u8 *p", "    s32 err;\n    s32 end;\n    u8 *p")],
 "end0": [(A, A.replace("    len -= 18;\n","    end = len - 18;\n").replace("i < len","i < end")), ("    SfdAdxInfo *ai;\n", "    s32 end;\n    SfdAdxInfo *ai;\n")],
 "pp": [(A, A.replace("        p += 18;\n    }", "    }").replace("i += 18) {", "i += 18, p += 18) {"))],
 "dowhile": [(A, """    len -= 18;
    i = 0;
    if (i < len) {
        do {
            if (fn_803A8DA8(p, lbl_80518598, 18) != 0) {
                work->read = fn_803EE000;
                break;
            }
            p += 18;
            i += 18;
        } while (i < len);
    }""")],
}
