"""Wave 54 (agent G4): fn_80025E2C: a's components as late-declared named locals (low index, coloured
late) and the propagation pragma."""
SCORE = ["fn_80025E2C"]
IN0 = """        n.x = c->y * a->z - c->z * a->y;
        n.y = c->z * a->x - c->x * a->z;
        n.z = c->x * a->y - c->y * a->x;
        float eps2 = 0.0001f * (mc * ma);"""
DA = "float da = c->x * a->x + c->y * a->y + c->z * a->z;"
NOP = [("#pragma opt_propagation off\nextern \"C\" bool fn_80025E2C", "extern \"C\" bool fn_80025E2C"), ("#pragma opt_propagation reset\n", "")]
def azv(decl_in_block, names=("z",)):
    b = IN0; d = DA
    for c in names:
        b = b.replace("a->%s" % c, "a%s" % c); d = d.replace("a->%s" % c, "a%s" % c)
    pre = "".join("        float a%s = a->%s;\n" % (c, c) for c in names)
    return [(IN0, pre + b), (DA, d)]
REPL = {"cur": [], "noprop": NOP, "az": azv(1), "ay_az": azv(1, ("y", "z")), "az_ay": azv(1, ("z", "y")),
        "az_np": azv(1) + NOP}
