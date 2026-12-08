"""cftcnv wave 59 (C5): fn_8040977C, does GC/2.7 drop register variables beyond the registers the
asm leaves free?  (ystr, ystr2 and zero end up in memory.)"""
SCORE = ["fn_8040977C"]
REPL = {"base": []}
UV = """    register Uint16 *u;
    register Uint16 *v;
    register Float32 *ytab;
    register Float32 *crr;"""
REPL["nr_uv"] = [(UV, UV.replace("register Uint16 *u;", "Uint16 *u;").replace("register Uint16 *v;", "Uint16 *v;"))]
REPL["nr_u"] = [(UV, UV.replace("register Uint16 *u;", "Uint16 *u;"))]
REPL["nr_y"] = [("    register Sint32 zero;\n    register Sint32 y;\n", "    register Sint32 zero;\n    Sint32 y;\n")]
