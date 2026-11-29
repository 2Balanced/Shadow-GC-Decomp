"""Wave 42, RenderWare/RpCollision.c: fn_80442210 (sphere query), the distance from the centre to a
tree's box."""
SCORE = ["fn_80442210"]
NL = chr(10)
I = "            "
def ifelse(var, ax, assign_first=False):
    c = "sphere->center." + ax
    lo = "tree->bbox.inf." + ax
    hi = "tree->bbox.sup." + ax
    return (I + "if (" + c + " < " + lo + ") {" + NL + I + "    " + var + " = " + lo + " - " + c + ";" + NL +
            I + "} else if (" + c + " > " + hi + ") {" + NL + I + "    " + var + " = " + c + " - " + hi + ";" + NL +
            I + "} else {" + NL + I + "    " + var + " = 0.0f;" + NL + I + "}" + NL)
def tern(var, ax):
    c = "sphere->center." + ax
    lo = "tree->bbox.inf." + ax
    hi = "tree->bbox.sup." + ax
    return (I + var + " = " + c + " < " + lo + " ? " + lo + " - " + c + " : (" + c + " > " + hi + " ? " + c + " - " + hi + " : 0.0f);" + NL)
CUR = (I + "float d;" + NL + I + "float distance2;" + NL + ifelse("d", "x") + I + "distance2 = d * d;" + NL +
       ifelse("d", "y") + I + "distance2 += d * d;" + NL + ifelse("d", "z") + I + "distance2 += d * d;" + NL)
SEP = (I + "float dx;" + NL + I + "float dy;" + NL + I + "float dz;" + NL + ifelse("dx", "x") + ifelse("dy", "y") + ifelse("dz", "z"))
TERN = (I + "float dx;" + NL + I + "float dy;" + NL + I + "float dz;" + NL + tern("dx", "x") + tern("dy", "y") + tern("dz", "z"))
T2 = "            if (distance2 <= sphere->radius * sphere->radius) {"
REPL = {
    "base": [],
    "sep_expr": [(CUR, SEP), (T2, "            if (dx * dx + dy * dy + dz * dz <= sphere->radius * sphere->radius) {")],
    "sep_d2": [(CUR, SEP.replace(I + "float dz;" + NL, I + "float dz;" + NL + I + "float distance2;" + NL) + I + "distance2 = dx * dx + dy * dy + dz * dz;" + NL)],
    "tern_expr": [(CUR, TERN), (T2, "            if (dx * dx + dy * dy + dz * dz <= sphere->radius * sphere->radius) {")],
    "tern_d": [(CUR, I + "float d;" + NL + I + "float distance2;" + NL + tern("d", "x") + I + "distance2 = d * d;" + NL +
                tern("d", "y") + I + "distance2 += d * d;" + NL + tern("d", "z") + I + "distance2 += d * d;" + NL)],
    "sep_inter": [(CUR, I + "float dx;" + NL + I + "float dy;" + NL + I + "float dz;" + NL + I + "float distance2;" + NL + ifelse("dx", "x") + I + "distance2 = dx * dx;" + NL + ifelse("dy", "y") + I + "distance2 += dy * dy;" + NL + ifelse("dz", "z") + I + "distance2 += dz * dz;" + NL)],
}
