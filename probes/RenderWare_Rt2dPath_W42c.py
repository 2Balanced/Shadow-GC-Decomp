# Wave 42: statement orders of Rt2dPathClose's difference computation (fn_80475260).
import itertools
SYMBOLS = {"fn_80475260": "Rt2dPath *fn_80475260(Rt2dPath *path) {"}
exec(open("probes/RenderWare_Rt2dPath_W42.py").read().split("B = {}")[0].split("SYMBOLS")[0])
G = {}
exec(open("probes/RenderWare_Rt2dPath_W42.py").read().split("B = {}")[0], G)
HEAD, TAIL, RELOAD = G["HEAD"], G["TAIL"], G["RELOAD"]
B = {}
stmts = {"s": "    start = first->pos;\n", "y": "    dy = start.y - last->pos.y;\n", "x": "    dx = last->pos.x - start.x;\n"}
conds = {"c1": "0.0f != dy || 0.0f != dx", "c2": "dy != 0.0f || dx != 0.0f", "c3": "!(0.0f == dy && 0.0f == dx)"}
for order in ["syx", "sxy"]:
    for cn, c in conds.items():
        for decl in ["    RwV2d start;\n    f32 dx;\n    f32 dy;\n", "    f32 dy;\n    f32 dx;\n    RwV2d start;\n"]:
            name = "%s_%s_%d" % (order, cn, len(decl.split("\n")[0]))
            B[name] = HEAD + decl + "\n" + "".join(stmts[k] for k in order) + "    if (" + c + ") {\n        fn_80474EA0(path, start.x, start.y);\n" + RELOAD + "    }\n" + TAIL
BODIES = {"fn_80475260": B}
