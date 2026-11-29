"""Wave 42, RenderWare/RpCollision.c: fn_80442210 (sphere query), the boxes around the centre."""
SCORE = ["fn_80442210"]
NL = chr(10)
I = "    "
def blk(name, sign, val):
    return (I + name + " = center;" + NL + I + name + ".x " + sign + "= " + val + ";" + NL +
            I + name + ".y " + sign + "= " + val + ";" + NL + I + name + ".z " + sign + "= " + val + ";" + NL)
BS, BI, IS, II = blk("box.sup", "+", "radius"), blk("box.inf", "-", "radius"), blk("inner.sup", "+", "half"), blk("inner.inf", "-", "half")
CUR = BS + BI + IS + II
def blk2(name, sign, val):
    return (I + name + ".x = center.x " + sign + " " + val + ";" + NL + I + name + ".y = center.y " + sign + " " + val + ";" + NL +
            I + name + ".z = center.z " + sign + " " + val + ";" + NL)
D = I + "R1BBox box;" + NL + I + "R1BBox inner;" + NL + I + "R1V3d center;" + NL
REPL = {
    "base": [],
    "inf_first": [(CUR, BI + BS + II + IS)],
    "inner_first": [(CUR, IS + II + BS + BI)],
    "decl_inner": [(D, I + "R1BBox inner;" + NL + I + "R1BBox box;" + NL + I + "R1V3d center;" + NL)],
    "decl_center": [(D, I + "R1V3d center;" + NL + I + "R1BBox box;" + NL + I + "R1BBox inner;" + NL)],
    "direct": [(CUR, blk2("box.sup", "+", "radius") + blk2("box.inf", "-", "radius") + blk2("inner.sup", "+", "half") + blk2("inner.inf", "-", "half"))],
    "inf_first_dc": [(CUR, BI + BS + II + IS), (D, I + "R1V3d center;" + NL + I + "R1BBox box;" + NL + I + "R1BBox inner;" + NL)],
    "inner_infirst": [(CUR, II + IS + BI + BS)],
}
