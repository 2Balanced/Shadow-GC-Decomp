SCORE = ["fn_803F5AA8"]
A = """        t = pic->x14;
        if (t < w->x164->pic.x14) {
            t += 0x400;
        }
        for (i = w->x164->pic.x14 + 1; i < t; i++) {"""
REPL = {}
REPL["vt"] = [(A, A.replace("t ", "v ").replace("t;", "v;").replace("(t ", "(v ").replace("t +=", "v +="))]
REPL["jt"] = [(A, A.replace("t ", "j ").replace("t;", "j;").replace("(t ", "(j ").replace("t +=", "j +="))]
REPL["kt"] = [(A, A.replace("t ", "k ").replace("t;", "k;").replace("(t ", "(k ").replace("t +=", "k +="))]
