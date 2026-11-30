# Wave 44: the path stroke (fn_80476CF8): the side positions with scalar temporaries in every
# declaration order (scalars follow their declaration order where RwV2d members do not), and the
# converted colour bytes as declared temporaries. Scored per region with build/t/rp.py.
import os, itertools, importlib.util
_p = os.path.join(os.path.dirname(__file__), "RenderWare_Rt2dStroke_W44c.py")
_s = importlib.util.spec_from_file_location("w44c", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCORE = ["fn_80476CF8"]
I = "                "
names = ("red", "green", "blue", "alpha")
def pos(v, op, w, order, form):
    V = "vertex[%d].objVertex" % v
    D = {"a": "f32 ox;\n", "b": "f32 oy;\n", "c": "f32 px;\n", "d": "f32 py;\n"}
    out = "            {\n" + "".join(I + D[k] for k in order) + "\n"
    if form == "sep":
        out += I + "ox = node->normal.x * %s;\n" % w + I + "oy = node->normal.y * %s;\n" % w
        out += I + "px = node->pos.x %s ox;\n" % op + I + "py = node->pos.y %s oy;\n" % op
    elif form == "xy":
        out += I + "ox = node->normal.x * %s;\n" % w + I + "px = node->pos.x %s ox;\n" % op
        out += I + "oy = node->normal.y * %s;\n" % w + I + "py = node->pos.y %s oy;\n" % op
    out += I + "%s.x = px;\n" % V + I + "%s.y = py;\n" % V + I + "%s.z = z;\n            }\n" % V
    return out
REPL = {}
for which in ("top", "bot"):
    for order in itertools.permutations("abcd"):
        for form in ("sep", "xy"):
            if which == "top": rep = [(_m.POS0, pos(0, "-", "outer", order, form))]
            else: rep = [(_m.POS1, pos(1, "+", "inner", order, form))]
            REPL["%s_%s_%s" % (which, "".join(order), form)] = rep
