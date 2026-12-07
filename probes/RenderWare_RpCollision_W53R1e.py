"""Wave 53 (R1): fn_80441188 (30 rows): colsim (floats) wants the tree descent's p1 numbered after
the t1/t0 loads (a back-end temporary): p1 written as an expression (common subexpression)."""
SCORE = ["fn_80441188"]
_src = open("src/RenderWare/RpCollision.c", "rb").read().decode().replace("\r\n", "\n")
a = _src.index("                while (leaves.top->node->count == 0xFF) {\n")
b = _src.index("                start = leaves.top->node->index;\n")
BLK = _src[a:b]
D = "                    float p1 = leaves.top->t1 * delta + start;\n"
E = "(leaves.top->t1 * delta + start)"
def sub(blk, decl, name, expr):
    blk = blk.replace(decl, "")
    import re
    return re.sub(r"\b%s\b" % name, expr, blk)
REPL = {
 "p1": [(BLK, sub(BLK, D, "p1", E))],
 "p0": [(BLK, sub(BLK, "                    float p0 = leaves.top->t0 * delta + start;\n", "p0", "(leaves.top->t0 * delta + start)"))],
}
REPL["p01"] = [(BLK, sub(sub(BLK, D, "p1", E), "                    float p0 = leaves.top->t0 * delta + start;\n", "p0", "(leaves.top->t0 * delta + start)"))]
