"""Wave 56 (R6): fn_8044D6E8 - order o6aC7bUE of W56R6b; colsim wants desc->frac[0]'s load numbered
ahead of the types array's address."""
exec(open("probes/RenderWare_RpSkinGameCube_W56R6a.py").read())
S6 = "        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);\n"
S7 = "        gqr7 = types[desc->type[1]] | (normalFrac[desc->type[1]] << 8);\n"
BASE = """        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);
        gqr6 |= gqr6 << 16;
        job.componentSize = sizes[desc->type[0]];
        gqr7 = types[desc->type[1]] | (normalFrac[desc->type[1]] << 8);
        gqr7 |= gqr7 << 16;
        job.unk14 = sizes[desc->type[1]];
        job.unk18 = desc->frac[1] != 0 ? job.unk14 * 6 : 0;
"""
def V(*pairs):
    b = BASE
    for x, y in pairs:
        assert x in b
        b = b.replace(x, y, 1)
    return [(LOOP, IDX), (SET0, b)]
REPL = {
 "base": V(),
 "sw6": V((S6, "        gqr6 = (desc->frac[0] << 8) | types[desc->type[0]];\n")),
 "sw67": V((S6, "        gqr6 = (desc->frac[0] << 8) | types[desc->type[0]];\n"),
           (S7, "        gqr7 = (normalFrac[desc->type[1]] << 8) | types[desc->type[1]];\n")),
 "sw7": V((S7, "        gqr7 = (normalFrac[desc->type[1]] << 8) | types[desc->type[1]];\n")),
}
