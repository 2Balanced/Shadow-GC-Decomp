ALTS = {}
ALTS["pl"] = ("""    return fn_803C1EE8(hn->work->adxt) == 3;""", [
"""    s32 st = fn_803C1EE8(hn->work->adxt);
    return st == 3;""",
"""    return (fn_803C1EE8(hn->work->adxt) == 3) ? 1 : 0;""",
"""    s32 ret = (fn_803C1EE8(hn->work->adxt) == 3);
    return ret;""",
"""    if (fn_803C1EE8(hn->work->adxt) == 3) {
        return 1;
    }
    return 0;""",
])
ALTS["use"] = ("""fn_803EF2A0(hn, in) == 1 && SfdAdxIsPlaying(hn)) {""", [
"""fn_803EF2A0(hn, in) == 1 && SfdAdxIsPlaying(hn) != 0) {""",
"""fn_803EF2A0(hn, in) == 1 && SfdAdxIsPlaying(hn) == 1) {""",
])
