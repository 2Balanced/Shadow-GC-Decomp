SCORE = ["fn_803F6A70"]
X = """        hn->tm.x1F0 += a2;
        d = fn_80402344(hn->tm.x1F0, hn->tm.tc3c.x28, b2) - hn->tm.x164;
"""
VB = """        {
            SfdMpvTc *p = &hn->tm.tc68;
            SfdMpvTc *q = &hn->tm.tc3c;
            tc = p++;
            base = q++;
        }
        if (tc->valid == 0) {
            d = 0;
        } else {
            SfdMpvTcNext(tc, &v);
            v.tref = 0;
            fn_803FCE40(&v, &a, &b);
            d = a - base->x24;
        }
"""
REPL = {"base": []}
REPL["e"] = [(X, "        d = hn->tm.tc3c.x28;\n        hn->tm.x1F0 += a2;\n        d = fn_80402344(hn->tm.x1F0, d, b2) - hn->tm.x164;\n")]
REPL["e3"] = [(X, "        d = fn_80402344(hn->tm.x1F0 += a2, hn->tm.tc3c.x28, b2) - hn->tm.x164;\n")]
REPL["vtc"] = [(VB, VB.replace("            SfdMpvTcNext(tc, &v);\n", "            SfdMpvTcNext(&hn->tm.tc68, &v);\n"))]
REPL["vtc2"] = [(VB, """        {
            SfdMpvTc *q = &hn->tm.tc3c;
            base = q++;
        }
        if (hn->tm.tc68.valid == 0) {
            d = 0;
        } else {
            SfdMpvTcNext(&hn->tm.tc68, &v);
            v.tref = 0;
            fn_803FCE40(&v, &a, &b);
            d = a - base->x24;
        }
""")]
REPL["e_vtc2"] = REPL["e"] + REPL["vtc2"]
