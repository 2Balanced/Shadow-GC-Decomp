"""Wave 56 (R6): fn_8044D6E8 - every statement order of the format set-up (with the vertex loop
through indices, W56R6a)."""
import itertools
exec(open("probes/RenderWare_RpSkinGameCube_W56R6a.py").read())
ST = {
 "C": "        job.componentSize = sizes[desc->type[0]];\n",
 "U": "        job.unk14 = sizes[desc->type[1]];\n",
 "6": "        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);\n",
 "7": "        gqr7 = types[desc->type[1]] | (normalFrac[desc->type[1]] << 8);\n",
 "a": "        gqr6 |= gqr6 << 16;\n",
 "b": "        gqr7 |= gqr7 << 16;\n",
 "E": "        job.unk18 = desc->frac[1] != 0 ? job.unk14 * 6 : 0;\n",
}
REPL = {}
for p in itertools.permutations("CU67abE"):
    s = "".join(p)
    if s.index("6") > s.index("a") or s.index("7") > s.index("b") or s.index("U") > s.index("E"):
        continue
    REPL["o" + s] = [(LOOP, IDX), (SET0, "".join(ST[c] for c in s))]
