SCORE = ["fn_803FD104"]
END = "    *unit = hn->time_unit;\n    return 0;\n}\n\ns32 fn_803FD0C0("
NE = "    *unit = hn->time_unit;\n}\n\ns32 fn_803FD0C0("
D = """        d = a - hn->time_last;
        if (d < 0) {
            d = hn->time_wrap + d + 1;
        }
"""
REPL = {
 "a": [(END, NE)],
 "b": [(END, NE), (D, D.replace("hn->time_wrap + d + 1", "(hn->time_wrap + d) + 1"))],
 "c": [(END, NE), (D, D.replace("hn->time_wrap + d + 1", "d + hn->time_wrap + 1"))],
 "d": [(END, NE), (D, D.replace("            d = hn->time_wrap + d + 1;\n", "            d += hn->time_wrap;\n            d++;\n"))],
 "e": [(END, NE), (D, D.replace("hn->time_wrap + d + 1", "d + (hn->time_wrap + 1)"))],
}
E = REPL["e"]
C = "    if (run && hn->time_last != -5) {\n"
FN = "s32 fn_803FD104(SfdHn *hn, s32 *t, s32 *unit) {\n"
REPL["f"] = E + [(C, "    if (run && *(s32 *)((u8 *)hn + 0x1008) != -5) {\n")]
REPL["g"] = E + [(C, "    if (run && TimeValid(hn)) {\n"), (FN, "static inline s32 TimeValid(SfdHn *hn) {\n    return hn->time_last != -5;\n}\n\n" + FN)]
REPL["h"] = E + [(C, "    if (run) {\n        if (hn->time_last == -5) {\n            goto skip;\n        }\n"), ("        hn->time_acc += d;\n    }\n    hn->time_last = a;\n", "        hn->time_acc += d;\n    }\nskip:\n    hn->time_last = a;\n")]
REPL["i"] = E + [(C, "    if (run && (s32)hn->time_last != -5) {\n")]
REPL["j"] = E + [(C, "    if (run && (u32)hn->time_last != (u32)-5) {\n")]
REPL["k"] = E + [(C, "    if (run != 0 && hn->time_last != -5) {\n")]
BODY = """    if (run && hn->time_last != -5) {
        d = a - hn->time_last;
        if (d < 0) {
            d = hn->time_wrap + d + 1;
        }
        hn->time_acc += d;
    }
"""
INL = """static inline void HnTimeStep(SfdHn *h, s32 a) {
    s32 d = a - h->time_last;

    if (d < 0) {
        d = d + (h->time_wrap + 1);
    }
    h->time_acc += d;
}

"""
INL2 = INL.replace("    s32 d = a - h->time_last;\n\n", "    s32 d;\n\n    d = a - h->time_last;\n")
REPL["s1"] = REPL["a"] + [(BODY, "    if (run && hn->time_last != -5) {\n        HnTimeStep(hn, a);\n    }\n"), (FN, INL + FN)]
REPL["s2"] = REPL["a"] + [(BODY, "    if (run && hn->time_last != -5) {\n        HnTimeStep(hn, a);\n    }\n"), (FN, INL.replace("d + (h->time_wrap + 1)", "h->time_wrap + d + 1") + FN)]
REPL["s3"] = REPL["a"] + [(BODY, "    if (run && hn->time_last != -5) {\n        HnTimeStep(hn, a);\n    }\n"), (FN, INL2 + FN)]
RUN = """    if (hn->f_0048 != 4) {
        run = 0;
    } else if (hn->f_0050 != 0) {
        run = 0;
    } else if (hn->f_0970 != 0) {
        run = 0;
    } else {
        run = 1;
    }
    if (run && hn->time_last != -5) {
"""
REPL["r1"] = REPL["e"] + [(RUN, "    if (HnRunning(hn) && hn->time_last != -5) {\n")]
REPL["r2"] = REPL["e"] + [(RUN, "    if (HnRunning(hn)) {\n        if (hn->time_last != -5) {\n"), ("        hn->time_acc += d;\n    }\n    hn->time_last = a;\n", "        hn->time_acc += d;\n        }\n    }\n    hn->time_last = a;\n")]
REPL["r3"] = REPL["e"] + [(RUN, "    run = HnRunning(hn);\n    if (run && hn->time_last != -5) {\n")]
