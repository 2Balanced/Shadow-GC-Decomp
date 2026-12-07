"""Wave 57 (R5): as _W57R5g, the position's squares read through the matrix (named, not x/y/z)."""
import itertools
SCORE = ["fn_8047E990"]
exec(open("probes/RenderWare_RwMatrix_W57R5g.py", encoding="utf-8").read().split("# GRID")[0])

def body2(rp, sq, err, sub, decl="xyz"):
    s = body(rp, sq, err, "sq", sub)
    a = s.index("    x = matrix->pos.x;")
    b = s.index("    return")
    names = "posError = " if err == "four" else "error += "
    if sq == "blk":
        p = "    {\n        f32 sqx = matrix->pos.x * matrix->pos.x;\n        f32 sqy = matrix->pos.y * matrix->pos.y;\n        f32 sqz = matrix->pos.z * matrix->pos.z;\n\n        %ssqx + sqy + sqz;\n    }\n" % names
    else:
        p = "    sqx = matrix->pos.x * matrix->pos.x;\n    sqy = matrix->pos.y * matrix->pos.y;\n    sqz = matrix->pos.z * matrix->pos.z;\n    %ssqx + sqy + sqz;\n" % names
    return s[:a] + p + s[b:]

REPL = {}
for fw, rp, sq, err, sub in itertools.product(["F1", "F2", "F3"], ["ptr", "mat"], ["blk", "fn"], ["four", "acc"], ["ex"]):
    REPL["h_%s_%s_%s_%s_%s" % (fw, rp, sq, err, sub)] = H + [(IDOLD, body2(rp, sq, err, sub))] + FL[fw]
