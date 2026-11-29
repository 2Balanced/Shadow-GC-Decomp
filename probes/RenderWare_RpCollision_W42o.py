"""Wave 42, RenderWare/RpCollision.c: fn_80442210 (sphere query), the boxes around the centre (2)."""
SCORE = ["fn_80442210"]
NL = chr(10)
I = "    "
def cp(name): return I + name + " = center;" + NL
def op(name, sign, val, ax): return I + name + "." + ax + " " + sign + "= " + val + ";" + NL
def blk(name, sign, val): return cp(name) + "".join(op(name, sign, val, a) for a in "xyz")
BS, BI, IS, II = blk("box.sup", "+", "radius"), blk("box.inf", "-", "radius"), blk("inner.sup", "+", "half"), blk("inner.inf", "-", "half")
CUR = BS + BI + IS + II
HD = I + "float half = 0.57f * radius;" + NL
HD2 = I + "float half;" + NL
def ops(name, sign, val): return "".join(op(name, sign, val, a) for a in "xyz")
def inter(n1, s1, n2, s2, val): return "".join(op(n1, s1, val, a) + op(n2, s2, val, a) for a in "xyz")
REPL = {
    "base": [],
    "halfafter": [(HD, HD2), (CUR, BS + BI + I + "half = 0.57f * radius;" + NL + IS + II)],
    "copies_first": [(CUR, cp("box.sup") + cp("box.inf") + ops("box.sup", "+", "radius") + ops("box.inf", "-", "radius") +
                      cp("inner.sup") + cp("inner.inf") + ops("inner.sup", "+", "half") + ops("inner.inf", "-", "half"))],
    "copies_first_infops": [(CUR, cp("box.sup") + cp("box.inf") + ops("box.inf", "-", "radius") + ops("box.sup", "+", "radius") +
                      cp("inner.sup") + cp("inner.inf") + ops("inner.inf", "-", "half") + ops("inner.sup", "+", "half"))],
    "inter": [(CUR, cp("box.sup") + cp("box.inf") + inter("box.sup", "+", "box.inf", "-", "radius") +
               cp("inner.sup") + cp("inner.inf") + inter("inner.sup", "+", "inner.inf", "-", "half"))],
    "inter_inf": [(CUR, cp("box.sup") + cp("box.inf") + inter("box.inf", "-", "box.sup", "+", "radius") +
               cp("inner.sup") + cp("inner.inf") + inter("inner.inf", "-", "inner.sup", "+", "half"))],
    "halfafter_inter_inf": [(HD, HD2), (CUR, cp("box.sup") + cp("box.inf") + inter("box.inf", "-", "box.sup", "+", "radius") + I + "half = 0.57f * radius;" + NL +
               cp("inner.sup") + cp("inner.inf") + inter("inner.inf", "-", "inner.sup", "+", "half"))],
    "halfafter_cfi": [(HD, HD2), (CUR, cp("box.sup") + cp("box.inf") + ops("box.inf", "-", "radius") + ops("box.sup", "+", "radius") + I + "half = 0.57f * radius;" + NL +
                      cp("inner.sup") + cp("inner.inf") + ops("inner.inf", "-", "half") + ops("inner.sup", "+", "half"))],
}
