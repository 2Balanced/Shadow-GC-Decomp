"""fn_803FD3B0: hn + 0xE48 kept in its own register (wave 55, C5): the offset as a named local
kept by opt_propagation off reaches code generation as a sum, which is not folded into the loads."""
SCORE = ["fn_803FD3B0"]
BODY_OLD = """s32 fn_803FD3B0(SfdHn *hn, s32 *t, s32 *unit) {
    *t = hn->f_0FBC;
    *unit = hn->f_0FC0;
    if (*unit == 1) {
        return 0;
    }
    if (*unit == hn->f_0E78) {
        *t += hn->f_0E74;
    } else {
        HnTimeAdd((SfdHnTime *)&hn->f_0E48, t, *unit);
    }
    return 0;
}
"""
REPL = {"base": []}
B1 = """#pragma opt_propagation off
s32 fn_803FD3B0(SfdHn *hn, s32 *t, s32 *unit) {
    s32 off = 0xE48;
    SfdHnTime *tm = (SfdHnTime *)((u8 *)hn + off);

    *t = hn->f_0FBC;
    *unit = hn->f_0FC0;
    if (*unit == 1) {
        return 0;
    }
    if (*unit == hn->f_0E78) {
        *t += hn->f_0E74;
    } else {
        HnTimeAdd(tm, t, *unit);
    }
    return 0;
}
#pragma opt_propagation reset
"""
REPL["k1"] = [(BODY_OLD, B1)]
