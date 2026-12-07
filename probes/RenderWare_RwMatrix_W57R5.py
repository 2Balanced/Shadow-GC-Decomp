"""Wave 57 (R5): fn_8047E990's identity block: the scheduler's input order (schedtrace)."""
SCORE = ["fn_8047E990"]
src = open("src/RenderWare/RwMatrix.c", encoding="utf-8").read().replace("\r\n", "\n")
a = src.index("static inline f32 R5IdentityError")
b = src.index("\n}\n", a) + 3
OLD = src[a:b]
HEAD = OLD[:OLD.index("    x = matrix->up.x;")]
UP = OLD[OLD.index("    x = matrix->up.x;"):OLD.index("    x = matrix->at.x;")]
AT = OLD[OLD.index("    x = matrix->at.x;"):OLD.index("    x = right->x;")]
RI = OLD[OLD.index("    x = right->x;"):OLD.index("    {\n        f32 sqx = matrix->pos.x")]
POS = OLD[OLD.index("    {\n        f32 sqx = matrix->pos.x"):OLD.index("    return")]
RET = OLD[OLD.index("    return"):]
REPL = {}
def add(name, body):
    REPL[name] = [(OLD, body)]
add("base", OLD)
add("RUA", HEAD + RI + UP + AT + POS + RET)
add("URA", HEAD + UP + RI + AT + POS + RET)
PXYZ = "    x = matrix->pos.x;\n    y = matrix->pos.y;\n    z = matrix->pos.z;\n"
P1 = PXYZ + "    posError = x * x + y * y + z * z;\n"
P2 = PXYZ + "    {\n        f32 sqx = x * x;\n        f32 sqy = y * y;\n        f32 sqz = z * z;\n\n        posError = sqx + sqy + sqz;\n    }\n"
for order in ("RUA", "URA", "UAR", "RAU", "ARU", "AUR"):
    bl = {"U": UP, "A": AT, "R": RI}
    for pn, pp in (("p1", P1), ("p2", P2)):
        add(order + pn, HEAD + "".join(bl[c] for c in order) + pp + RET)
