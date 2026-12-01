SCORE = ["fn_803F5AA8"]
A = """        tbl[w->x164->pic.x14 % 64].b = v;
        w->x164->tc.v.x1e = tbl[w->x164->pic.x14 % 64].b;"""
REPL = {}
REPL["e"] = [(A, """        e = &tbl[w->x164->pic.x14 % 64];
        e->b = v;
        w->x164->tc.v.x1e = e->b;""")]
REPL["e2"] = [(A, """        (e = &tbl[w->x164->pic.x14 % 64])->b = v;
        w->x164->tc.v.x1e = e->b;""")]
