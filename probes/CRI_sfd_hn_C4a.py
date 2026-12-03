"""SfdHnRestart tail (wave 50, C4)."""
SCORE = ["fn_803F9BF0"]
OLD = """    r = fn_803F9808(hn);
    lbl_805CABA8.f_190[27] = 0;
    if (r != 0) {
        goto end;
    }
    r = 0;
end:
    return r;
}"""
REPL = {
 "base": [],
 "plain": [(OLD, """    r = fn_803F9808(hn);
    lbl_805CABA8.f_190[27] = 0;
    if (r != 0) {
        return r;
    }
    return 0;
}""")],
 "eq": [(OLD, """    r = fn_803F9808(hn);
    lbl_805CABA8.f_190[27] = 0;
    if (r == 0) {
        return 0;
    }
    return r;
}""")],
 "tern": [(OLD, """    r = fn_803F9808(hn);
    lbl_805CABA8.f_190[27] = 0;
    return (r != 0) ? r : 0;
}""")],
 "ifelse": [(OLD, """    r = fn_803F9808(hn);
    lbl_805CABA8.f_190[27] = 0;
    if (r != 0) {
        return r;
    } else {
        return 0;
    }
}""")],
 "z": [(OLD, """    r = fn_803F9808(hn);
    lbl_805CABA8.f_190[27] = 0;
    if (r != 0) {
        return r;
    }
    r = 0;
    return r;
}""")],
 "r2": [(OLD, """    s32 r2;
    r2 = fn_803F9808(hn);
    lbl_805CABA8.f_190[27] = 0;
    r = r2;
    if (r != 0) {
        goto end;
    }
    r = 0;
end:
    return r;
}"""), ("""static inline s32 SfdHnRestart(SfdHn *hn) {
    s32 r;
""", """static inline s32 SfdHnRestart(SfdHn *hn) {
    s32 r;
""")],
}
