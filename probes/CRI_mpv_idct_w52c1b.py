import importlib.util, os
def _load(n):
    spec = importlib.util.spec_from_file_location(n, os.path.join('probes', n + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
A = _load('CRI_mpv_idct_w52c1a')
base = A.REPL["o1a"][0][1]
OLDC = """    mc->stride = sC;
    mc->coef = coef;
    src = ref->u + offC;
    mc->src = src;
    mc->src2 = src + (sC + hc);
    funcC(mc);
    mc->coef = coef + 0x20;
    src = ref->v + offC;
    mc->src = src;
    mc->src2 = src + (hc + sC);
    funcC(mc);
    mc->stride = sY;
    mc->coef = coef + 0x40;
    src = ref->y + offY;
    mc->src = src;
    mc->src2 = sY + (hy + src);
    funcY(mc);
"""
assert OLDC in base
NEW1 = """    mc->stride = sC;
    mc->coef = coef;
    {
        u8 *s = ref->u + offC;
        mc->src = s;
        mc->src2 = s + (sC + hc);
    }
    funcC(mc);
    mc->coef = coef + 0x20;
    {
        u8 *s = ref->v + offC;
        mc->src = s;
        mc->src2 = s + (sC + hc);
    }
    funcC(mc);
    mc->stride = sY;
    mc->coef = coef + 0x40;
    {
        u8 *s = ref->y + offY;
        mc->src = s;
        mc->src2 = sY + (hy + s);
    }
    funcY(mc);
"""
NEW2 = NEW1.replace("    }\n    funcC(mc);", "        funcC(mc);\n    }").replace("    }\n    funcY(mc);", "        funcY(mc);\n    }")
NEW3 = NEW2.replace("    mc->coef = coef;\n    {\n", "    {\n        mc->coef = coef;\n").replace("    mc->coef = coef + 0x20;\n    {\n", "    {\n        mc->coef = coef + 0x20;\n").replace("    mc->coef = coef + 0x40;\n    {\n", "    {\n        mc->coef = coef + 0x40;\n")
REPL = {}
for k, n in (("n1", NEW1), ("n2", NEW2), ("n3", NEW3)):
    REPL[k] = [(A.F, base.replace(OLDC, n))]
    REPL[k + "h"] = [(A.F, base.replace(OLDC, n.replace("(sC + hc);\n    }\n    funcC(mc);\n    mc->coef = coef + 0x20;", "(sC + hc);\n    }\n    funcC(mc);\n    mc->coef = coef + 0x20;").replace("s + (sC + hc);\n    }\n    funcC(mc);\n    mc->stride", "s + (hc + sC);\n    }\n    funcC(mc);\n    mc->stride")))]
SCORE = ["fn_803DF3A0"]
