"""Wave 56 (R6): fn_8044F9E4 on W56R6j's e_d (10 rows: only the second expansion's n and counter
webs swapped) - other forms of the second call."""
exec(open("probes/RenderWare_RpSkinGameCube_W56R6j.py").read())
B = REPL["e_d"]
C2b = "        n = SkinNumGeometryArrays(geometry, &j, 0);\n"
D0 = "    s32 j; /* SkinNumGeometryArrays' counter */\n"
REPL = {"base": B}
for k, v in {
    "k_top": [(C2b, "        n = SkinNumGeometryArrays(geometry, &k, 0);\n"), (D0, D0 + "    s32 k;\n")],
    "k_top0": [(C2b, "        n = SkinNumGeometryArrays(geometry, &k, 0);\n"), (D0, "    s32 k;\n" + D0)],
    "k_blk": [(C2b, "        s32 k;\n\n        n = SkinNumGeometryArrays(geometry, &k, 0);\n")],
    "n_n": [(C2b, "        n = SkinNumGeometryArrays(geometry, &j, n);\n")],
    "n_i": [(C2b, "        n = SkinNumGeometryArrays(geometry, &j, i);\n")],
    "j_n": [(C2b, "        n = SkinNumGeometryArrays(geometry, &j, j);\n")],
}.items():
    REPL[k] = B + v
