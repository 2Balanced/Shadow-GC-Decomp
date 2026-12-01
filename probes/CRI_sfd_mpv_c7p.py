SCORE = ["fn_803F5AA8"]
A = """            v = tbl[j].a;
            if (v != -1) {
                tbl[k].b = v + tbl[j].b;"""
REPL = {}
V = {
"a": """            if (tbl[j].a != -1) {
                tbl[k].b = tbl[j].a + tbl[j].b;""",
"b": """            if (tbl[j].a != -1) {
                e->b = tbl[j].a + tbl[j].b;""",
"c": """            if (tbl[j].a != -1) {
                tbl[k].b = tbl[j].b + tbl[j].a;""",
"d": """            if ((v = tbl[j].a) != -1) {
                tbl[k].b = v + tbl[j].b;""",
}
for k, v in V.items():
    REPL[k] = [(A, v)]
    REPL[k + "2"] = [(A, v), ("    if (reset != 0) {\n        e->b = 0;", "    if (reset != 0) {\n        tbl[k].b = 0;")]
