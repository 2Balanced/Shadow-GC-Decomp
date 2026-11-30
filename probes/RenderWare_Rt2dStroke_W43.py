# Wave 43: the path stroke (fn_80476CF8): the half width and the inset read where they are used
# (no locals), and the interpolation through inline helpers.
SCORE = ["fn_80476CF8"]
D_HW = "        f32 halfwidth;\n"
D_IN = "        f32 inset;\n"
A_HW = "        halfwidth = brush->halfwidth;\n"
A_IN = "        inset = path->inset;\n"
OI_OLD = "        outer = halfwidth + inset;\n        inner = halfwidth - inset;\n"
REPL = {
    "asis": [],
    "nohw": [(D_HW, ""), (A_HW, ""), (OI_OLD, "        outer = brush->halfwidth + inset;\n        inner = brush->halfwidth - inset;\n")],
    "noin": [(D_IN, ""), (A_IN, ""), (OI_OLD, "        outer = halfwidth + path->inset;\n        inner = halfwidth - path->inset;\n")],
    "none": [(D_HW, ""), (A_HW, ""), (D_IN, ""), (A_IN, ""),
             (OI_OLD, "        outer = brush->halfwidth + path->inset;\n        inner = brush->halfwidth - path->inset;\n")],
}
