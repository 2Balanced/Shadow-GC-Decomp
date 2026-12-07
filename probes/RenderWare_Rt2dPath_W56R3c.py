"""Wave 56 (R3): fn_80476510: the count read through a plain field getter (kind 4)."""
SCORE = ["fn_80476510"]
exec(open("probes/RenderWare_Rt2dPath_W56R3.py").read().split("REPL = {}")[0])
G1 = "static inline s32 PathNumSegment(Rt2dPath *path) {\n    return path->numSegment;\n}\n\n"
G2 = "static inline s32 PathNumSegment(const Rt2dPath *path) {\n    return path->numSegment;\n}\n\n"
REPL = {}
for gt, g in (("g1", G1), ("g2", G2)):
    REPL["cnt_" + gt] = [(A_DECL, g + A_DECL), (COUNT, COUNT.replace("count = path->numSegment;", "count = PathNumSegment(path);"))]
