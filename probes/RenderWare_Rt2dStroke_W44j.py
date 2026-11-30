# Wave 44: the path stroke (fn_80476CF8), copy propagation off: the first side's shaded colour with
# the converted bytes as declared integer temporaries (retail: red r4, green r0, blue r4, alpha r0,
# each loaded before the store of the one before it). Scored per region with build/t/rp.py.
import os, itertools, importlib.util
_p = os.path.join(os.path.dirname(__file__), "RenderWare_Rt2dStroke_W44c.py")
_s = importlib.util.spec_from_file_location("w44c", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCORE = ["fn_80476CF8"]
I = "                "
names = ("red", "green", "blue", "alpha")
OLDST = "".join(I + "vertex[0].color.%s = col.%s;\n" % (n, n) for n in names)
assert OLDST in _m.COL0
DOLD = I + "RwRGBAReal col;\n"
def conv(ty, form, order):
    d = "".join(I + "%s i%s;\n" % (ty, k) for k in order)
    c = {n[0]: I + "i%s = (%s)col.%s;\n" % (n[0], ty, n) for n in names}
    s = {n[0]: I + "vertex[0].color.%s = i%s;\n" % (n, n[0]) for n in names}
    if form == "all":
        body = c["r"] + c["g"] + c["b"] + c["a"] + s["r"] + s["g"] + s["b"] + s["a"]
    elif form == "lag":
        body = c["r"] + c["g"] + s["r"] + c["b"] + s["g"] + c["a"] + s["b"] + s["a"]
    elif form == "seq":
        body = c["r"] + s["r"] + c["g"] + s["g"] + c["b"] + s["b"] + c["a"] + s["a"]
    return d, body
REPL = {}
for ty in ("u8", "s32", "u32"):
    for form in ("all", "lag", "seq"):
        for order in itertools.permutations("rgba"):
            d, body = conv(ty, form, order)
            new = _m.COL0.replace(OLDST, body).replace(DOLD, DOLD + d)
            REPL["%s_%s_%s" % (ty, form, "".join(order))] = [(_m.COL0, new)]
