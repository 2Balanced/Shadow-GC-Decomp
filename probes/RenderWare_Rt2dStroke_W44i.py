# Wave 44: the path stroke (fn_80476CF8), copy propagation off: the first side's position through
# scalar temporaries with the loads, products and differences as variables of their own or merged
# (retail: normal.x f0, normal.y f2, the products in place, pos.x f1, pos.y f3, the results f0 and
# f1), in every declaration order. Scored per region with build/t/rp.py.
import os, itertools, importlib.util
_p = os.path.join(os.path.dirname(__file__), "RenderWare_Rt2dStroke_W44c.py")
_s = importlib.util.spec_from_file_location("w44c", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCORE = ["fn_80476CF8"]
I = "                "
FORMS = {
 "F1": ("abcdef", ["a = node->normal.x * W;", "b = node->normal.y * W;", "c = node->pos.x;", "d = node->pos.y;", "e = c OP a;", "f = d OP b;"], "e", "f"),
 "F3": ("abcd", ["a = node->normal.x;", "b = node->normal.y;", "a *= W;", "b *= W;", "c = node->pos.x;", "d = node->pos.y;", "a = c OP a;", "b = d OP b;"], "a", "b"),
 "F4": ("ab", ["a = node->normal.x * W;", "b = node->normal.y * W;", "a = node->pos.x OP a;", "b = node->pos.y OP b;"], "a", "b"),
 "F5": ("abcd", ["a = node->normal.x;", "b = node->normal.y;", "a = a * W;", "b = b * W;", "c = node->pos.x OP a;", "d = node->pos.y OP b;"], "c", "d"),
 "F6": ("abcd", ["a = node->normal.x;", "a *= W;", "c = node->pos.x;", "a = c OP a;", "b = node->normal.y;", "b *= W;", "d = node->pos.y;", "b = d OP b;"], "a", "b"),
 "F7": ("abcd", ["a = node->normal.x;", "b = node->normal.y;", "a *= W;", "b *= W;", "c = node->pos.x;", "d = node->pos.y;", "a = c OP a;", "c = d OP b;"], "a", "c"),
}
def pos(v, op, w, form, order):
    vars_, stmts, rx, ry = FORMS[form]
    V = "vertex[%d].objVertex" % v
    out = "            {\n" + "".join(I + "f32 %s;\n" % k for k in order) + "\n"
    out += "".join(I + s.replace("W", w).replace("OP", op) + "\n" for s in stmts)
    out += I + "%s.x = %s;\n" % (V, rx) + I + "%s.y = %s;\n" % (V, ry) + I + "%s.z = z;\n            }\n" % V
    return out
REPL = {}
for form, (vars_, *_r) in FORMS.items():
    for order in itertools.permutations(vars_):
        REPL["%s_%s" % (form, "".join(order))] = [(_m.POS0, pos(0, "-", "outer", form, order))]
