SCORE = ["fn_803F4084", "fn_803F83FC"]
exec(open("probes/CRI_sfd_mpv_w57c2c.py").read().split("REPL =")[0])
REPL = {}
REPL["t1"] = [(O, O.replace("count--;", "count -= size;"))]
REPL["t2"] = [(O, O.replace("count--;", "count = count + size;"))]
REPL["t3"] = [(O, O.replace("count--;", "count -= 2;"))]
REPL["t4"] = [(O, A.replace("    buf += size;\n    b->pair[0].len", "    buf++;\n    b->pair[0].len"))]
REPL["t5"] = [(O, A.replace("    buf += size;\n    b->pair[0].len", "    buf += 4;\n    b->pair[0].len"))]
