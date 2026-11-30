# Wave 44: the parallel frustum (fn_80484C10), copy propagation off: the float locals in sampled
# declaration orders, with the two depth factors (1 - near, 1 - far) as locals of their own or not,
# and the negated offset in place or in its own local. Run with build/t/rs.py.
import os, random
SCORE = ["fn_80484C10"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwCamera.c"), encoding="utf-8").read()
_a = _src.index("    f32 x1;\n    f32 negX;")
_b = _src.index("    corners[0].z = corners[1].z", _a)
OLD = _src[_a:_b]
NAMES = ["x1", "negX", "x0", "farY", "y1", "y0", "farX", "nearZ", "farZ", "nearX", "offX", "offY", "nearY"]
def GEN():
    rng = random.Random(4405)
    seen = set()
    while len(seen) < 7000:
        fac = rng.choice([0, 1, 1]); neg = rng.choice([0, 1])
        names = list(NAMES)
        if fac: names += ["nearF", "farF"]
        if not neg: names.remove("negX")
        rng.shuffle(names)
        N = "negX" if neg else "offX"
        A = "nearF" if fac else "(1.0f - nearZ)"; B = "farF" if fac else "(1.0f - farZ)"
        st = ["x0 = camera->viewWindow.x;", "y0 = camera->viewWindow.y;", "nearZ = camera->nearPlane;", "farZ = camera->farPlane;",
              "offX = camera->viewOffset.x;", "offY = camera->viewOffset.y;", "x1 = -x0;", "y1 = -y0;",
              ("negX = -offX;" if neg else "offX = -offX;")]
        if fac:
            fs = ["nearF = 1.0f - nearZ;", "farF = 1.0f - farZ;"]
            if rng.random() < 0.5: st += fs
            else: st += [fs[0]]
        calc = ["nearX = %s * %s;" % (A, N), "nearY = %s * offY;" % A, "farX = %s * %s;" % (B, N), "farY = %s * offY;" % B]
        if fac and len(st) and st[-1] == "nearF = 1.0f - nearZ;":
            calc = calc[:2] + ["farF = 1.0f - farZ;"] + calc[2:]
        text = "".join("    f32 %s;\n" % n for n in names) + "\n" + "".join("    " + s + "\n" for s in st + calc)
        if text in seen: continue
        seen.add(text)
        yield text, [(OLD, text)]
