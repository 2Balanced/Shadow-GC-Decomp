P1 = """    BS_PEEK(v, 5);
    if (v != 7) {
        return 0;
    }
    BS_SKIP(5);
    n = mba - 1;"""
P1N = P1.replace("(v, 5)", "(t, 5)").replace("v != 7", "t != 7")
P2 = """    BS_PEEK(v, 5);
    if (v != 7) {
        return 0;
    }
    BS_SKIP(5);
    q = """
P2N = P2.replace("(v, 5)", "(t, 5)").replace("v != 7", "t != 7")
def at(after):
    return ("    u32 %s;\n" % after.split()[-1].rstrip(";") if False else after, after + "    u32 t;\n")
REPL = {}
for nm in ["elen", "nxt", "cur", "top", "n", "e", "w0", "w1", "v", "bits", "type"]:
    typ = {"elen": "s32", "n": "s32", "bits": "s32", "e": "u32"}.get(nm, "u32")
    line = "    %s %s;\n" % (typ, nm)
    REPL["t_" + nm] = [(P1, P1N), (line, line + "    u32 t;\n")]
    REPL["tt_" + nm] = [(P1, P1N), (P2, P2N), (line, line + "    u32 t;\n")]
SCORE = ["fn_803D72D4"]
OLDD = """    s32 elen;
    u32 nxt;
    u32 cur;
    u32 top;
    s32 n;
    u32 e;
    u32 w0;
    u32 w1;
"""
def d(*names):
    t = {"elen": "s32", "n": "s32"}
    return "".join("    %s %s;\n" % (t.get(x, "u32"), x) for x in names)
REPL = {
    "s1": [(P1, P1N), (OLDD, d("elen", "cur", "nxt", "top", "n", "e", "t", "w0", "w1"))],
    "s2": [(P1, P1N), (OLDD, d("elen", "cur", "nxt", "top", "n", "e", "w0", "w1", "t"))],
    "s3": [(P1, P1N), (OLDD, d("elen", "cur", "nxt", "t", "top", "n", "e", "w0", "w1"))],
    "s4": [(P1, P1N), (P2, P2N), (OLDD, d("elen", "cur", "nxt", "top", "n", "e", "t", "w0", "w1"))],
    "s5": [(OLDD, d("elen", "cur", "nxt", "top", "n", "e", "w0", "w1"))],
}
