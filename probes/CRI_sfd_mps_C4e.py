SCORE = ["fn_803F1CB0"]
N0 = """        n = hn->x008;
        lim = hn->xa64;
        if (n <= 0) {
            n = hn->ent[hn->sjin].size;
        }"""
D0 = "    s32 n;\n    void *mps;\n"
REPL = {}
def v(name, body, decl="    SfdMpsEnt *e;\n"):
    REPL[name] = [(N0, body), (D0, D0 + decl)]
v("o1", """        e = &hn->ent[hn->sjin];
        n = hn->x008;
        lim = hn->xa64;
        if (n <= 0) {
            n = e->size;
        }""")
v("o2", """        n = hn->x008;
        e = &hn->ent[hn->sjin];
        lim = hn->xa64;
        if (n <= 0) {
            n = e->size;
        }""")
v("o3", """        n = hn->x008;
        lim = hn->xa64;
        e = &hn->ent[hn->sjin];
        if (n <= 0) {
            n = e->size;
        }""")
v("o4", """        n = hn->x008;
        lim = hn->xa64;
        if (n <= 0) {
            n = e->size;
        }""".replace("        n = hn->x008;", "        e = &hn->ent[hn->sjin];\n        n = hn->x008;"), "    SfdMpsEnt *e;\n")
v("o5", """        s32 sz = hn->ent[hn->sjin].size;
        n = hn->x008;
        lim = hn->xa64;
        if (n <= 0) {
            n = sz;
        }""", "")
for i, (nm, b) in enumerate(REPL.copy().items()):
    pass
v("q1", """        e = (SfdMpsHn *)((u8 *)hn + hn->sjin * sizeof(SfdMpsEnt));
        n = hn->x008;
        lim = hn->xa64;
        if (n <= 0) {
            n = e->ent[0].size;
        }""", "    SfdMpsHn *e;\n")
v("q2", """        n = hn->x008;
        e = (SfdMpsHn *)((u8 *)hn + hn->sjin * sizeof(SfdMpsEnt));
        lim = hn->xa64;
        if (n <= 0) {
            n = e->ent[0].size;
        }""", "    SfdMpsHn *e;\n")
v("q3", """        s32 sz = ((SfdMpsHn *)((u8 *)hn + hn->sjin * sizeof(SfdMpsEnt)))->ent[0].size;
        n = hn->x008;
        lim = hn->xa64;
        if (n <= 0) {
            n = sz;
        }""", "")
QB = REPL["q1"][0]
for k, (old, new) in {"r1": ("    s32 lim;\n    s32 n;\n", "    s32 lim;\n    SfdMpsHn *e;\n    s32 n;\n"), "r2": ("    s32 a;\n    s32 b;\n", "    SfdMpsHn *e;\n    s32 a;\n    s32 b;\n"), "r3": ("    s32 c;\n    s32 lim;\n", "    s32 c;\n    SfdMpsHn *e;\n    s32 lim;\n"), "r4": ("    SfdMpsSys sys;\n    SfdMpsInfo *info;\n", "    SfdMpsSys sys;\n    SfdMpsInfo *info;\n    SfdMpsHn *e;\n")}.items():
    REPL[k] = [QB, (old, new)]
    REPL[k + "b"] = [REPL["q2"][0], (old, new)]
