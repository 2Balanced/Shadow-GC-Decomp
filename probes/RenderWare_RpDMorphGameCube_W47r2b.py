"""Wave 47 (r2, round 2): fn_80444E7C - the streams' loop counters and GQR values as later webs of
function-scope variables (the coalescing lever of RpInterpolatorGameCube)."""
SCORE = ["fn_80444E7C"]
src = open("src/RenderWare/RpDMorphGameCube.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("R1Atomic *fn_80444E7C(")
b = src.index("\n}\n", a)
F = src[a:b]
def var(f, rm_i_pos, rm_i_nrm, gqr_mode):
    lines = f.split("\n")
    out = []
    blk = 0
    for l in lines:
        if l == "    if (targetFlags & 2) {": blk = 1
        if l == "    if (targetFlags & 0x10) {": blk = 2
        if l == "        u32 i;" and ((blk == 1 and rm_i_pos) or (blk == 2 and rm_i_nrm)):
            continue
        if l == "        register u32 gqr = 0;" and gqr_mode:
            if gqr_mode == "fs" or (gqr_mode == "n" and blk == 2) or (gqr_mode == "p" and blk == 1):
                out.append("        gqr = 0;")
                continue
        out.append(l)
    f2 = "\n".join(out)
    if gqr_mode:
        f2 = f2.replace("    R1Geometry *geometry;\n", "    R1Geometry *geometry;\n    register u32 gqr;\n", 1)
    return f2
REPL = {}
for ip in (0, 1):
    for inn in (0, 1):
        for g in ("", "fs", "n"):
            REPL["i%d%d_%s" % (ip, inn, g or "x")] = [(F, var(F, ip, inn, g))]
def var2(f, rm_i_pos, rm_i_nrm, gqr_mode):
    lines = f.split("\n")
    out = []
    blk = 0
    pend = False
    for l in lines:
        if l == "    if (targetFlags & 2) {": blk = 1
        if l == "    if (targetFlags & 0x10) {": blk = 2
        if l == "        u32 i;" and ((blk == 1 and rm_i_pos) or (blk == 2 and rm_i_nrm)):
            continue
        if l == "        register u32 gqr = 0;" and (gqr_mode == "fs" or (gqr_mode == "n" and blk == 2)):
            pend = True
            continue
        if pend and l == "        if (desc != NULL) {":
            out.append("        gqr = 0;")
            pend = False
        out.append(l)
    f2 = "\n".join(out)
    if gqr_mode:
        f2 = f2.replace("    R1Geometry *geometry;\n", "    R1Geometry *geometry;\n    register u32 gqr;\n", 1)
    return f2
REPL = {}
for ip in (0, 1):
    for inn in (0, 1):
        for g in ("fs", "n"):
            REPL["i%d%d_%s" % (ip, inn, g)] = [(F, var2(F, ip, inn, g))]
