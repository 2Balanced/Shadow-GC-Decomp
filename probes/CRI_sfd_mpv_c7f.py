SCORE = ["fn_803F8E1C"]
A = """    s32 i;
    fn_803F1358(lock);
    w = hn->work;
    fr = w->frm;
    for (i = 0; i < w->x178; i++, fr++) {
        if (fr->x000 == 0 && fr->x004 == 0) {
            fr->x000 = 1;
            break;
        }
    }
    if (i == w->x178) {"""
REPL = {}
for nm, d in (("a", "    s32 i;\n    s32 n;\n"), ("b", "    s32 n;\n    s32 i;\n")):
    for nm2, init in (("1", "    w = hn->work;\n    n = w->x178;\n    fr = w->frm;\n"), ("2", "    w = hn->work;\n    fr = w->frm;\n    n = w->x178;\n")):
        REPL[nm + nm2] = [(A, d + "    fn_803F1358(lock);\n" + init + """    for (i = 0; i < n; i++, fr++) {
        if (fr->x000 == 0 && fr->x004 == 0) {
            fr->x000 = 1;
            break;
        }
    }
    if (i == n) {""")]
