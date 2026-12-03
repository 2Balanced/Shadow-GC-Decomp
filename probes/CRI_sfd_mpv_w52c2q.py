SCORE = ["fn_803F770C", "fn_803F7368", "fn_803F42F4"]
REPL = {}
BS = chr(92)
def L(s):
    return s.ljust(97) + BS + "\n"
A = L("        if ((code = fn_803D7224(p)) & (mask)) {")
B = L("            pos = (si).c1.data + (si).c1.len - n1 + i;")
OLD = A + B
REPL["t1"] = [(OLD, L("        if ((t = fn_803D7224(p)) & (mask)) {") + L("            code = t;") + B)]
REPL["t2"] = [(OLD, L("        t = fn_803D7224(p);") + L("        if (t & (mask)) {") + L("            code = t;") + B)]
REPL["t3"] = [(OLD, L("        if ((t = fn_803D7224(p)) & (mask)) {") + B + L("            code = t;"))]
REPL["base"] = [(OLD, OLD)]
