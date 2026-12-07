SCORE = ["fn_803FD578"]
OLD = """    if (fn_803FC0D8(hn, 0x47) == 1) {
        d = (hn->f_0FD8 - hn->f_1000) / lib->f_190[10];
    } else {
        d = (hn->time_acc - hn->f_1000) / hn->time_unit;
    }
"""
D = "    s32 lim;\n    s32 d;\n"
A1 = """    if (fn_803FC0D8(hn, 0x47) == 1) {
        d = hn->f_0FD8 - hn->f_1000;
        u = lib->f_190[10];
    } else {
        d = hn->time_acc - hn->f_1000;
        u = hn->time_unit;
    }
    d /= u;
"""
B1 = """    if (fn_803FC0D8(hn, 0x47) == 1) {
        u = lib->f_190[10];
        d = hn->f_0FD8 - hn->f_1000;
    } else {
        u = hn->time_unit;
        d = hn->time_acc - hn->f_1000;
    }
    d = d / u;
"""
REPL = {
 "a": [(D, "    s32 lim;\n    s32 d;\n    s32 u;\n"), (OLD, A1)],
 "b": [(D, "    s32 lim;\n    s32 d;\n    s32 u;\n"), (OLD, B1)],
 "c": [(D, "    s32 lim;\n    s32 u;\n    s32 d;\n"), (OLD, A1)],
 "d": [(D, "    s32 lim;\n    s32 u;\n    s32 d;\n"), (OLD, B1)],
}
V = {
 "e": ("        d = hn->f_0FD8 - hn->f_1000;\n        u = lib->f_190[10];\n", "        d = hn->time_acc;\n        d -= hn->f_1000;\n        u = hn->time_unit;\n"),
 "f": ("        d = hn->f_0FD8 - hn->f_1000;\n        u = lib->f_190[10];\n", "        d = -hn->f_1000 + hn->time_acc;\n        u = hn->time_unit;\n"),
 "g": ("        d = -hn->f_1000 + hn->f_0FD8;\n        u = lib->f_190[10];\n", "        d = hn->time_acc - hn->f_1000;\n        u = hn->time_unit;\n"),
 "h": ("        d = hn->f_0FD8;\n        d -= hn->f_1000;\n        u = lib->f_190[10];\n", "        d = hn->time_acc;\n        d -= hn->f_1000;\n        u = hn->time_unit;\n"),
}
for k, (x, y) in V.items():
    for dk, dd in (("1", "    s32 lim;\n    s32 d;\n    s32 u;\n"), ("2", "    s32 lim;\n    s32 u;\n    s32 d;\n")):
        REPL[k + dk] = [(D, dd), (OLD, "    if (fn_803FC0D8(hn, 0x47) == 1) {\n" + x + "    } else {\n" + y + "    }\n    d /= u;\n")]
