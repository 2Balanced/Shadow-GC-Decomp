SCORE = ["fn_803F4084", "fn_803F83FC"]
exec(open("probes/CRI_sfd_mpv_w57c2c.py").read().split("REPL =")[0])
REPL = {}
for k, s in [("s2", "buf = buf + size;"), ("s3", "buf = &buf[size];"), ("s5", "buf = (u8 *)((u32)buf + size);"), ("s6", "buf = size + buf;")]:
    REPL["A_" + k] = [(O, A.replace("    buf += size;\n    b->pair[0].len", "    " + s + "\n    b->pair[0].len"))]
    REPL["AA_" + k] = [(O, A.replace("buf += size;", s))]
