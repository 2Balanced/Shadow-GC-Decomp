"""Wave 61 (agent G4): Draw, relative to src with W61G4b o_col1 and W61G4c pl_both2 applied (81 rows).
Case 0's falloff: retail computes 1 - fx*fx and the falloff in one register (f3: fnmsubs f3 ...
fmuls f3,f3,f4), as case 1 does (f0). colsim with the two merged into one node (falloff's
declared number) gives 29 floats wrong instead of 49 (12 with v[1] also numbered right): the
falloff built in two statements, its first value 1 - fx*fx, makes them one web."""

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]

I20 = " " * 20
FO = I20 + "float falloff = (1.0f - fx * fx) * (1.0f - fy * fy);\n"
REPL = {
    "f_two": [(FO, I20 + "float falloff = 1.0f - fx * fx;\n" + I20 + "falloff *= 1.0f - fy * fy;\n")],
}

# f_two: 81 rows (another object; @N unchanged). The falloff and 1 - fx*fx are one web (v42, f3 as
# in retail); autowant: 34 floats off instead of 57. Left in case 0: fx/fy/px, the point's x and
# y, 0.5*h and the 1.0f constant. colsim on f_two's graph: the 1.0f constant's load numbered
# right after 0.5*w (ahead of the y load) gives fy, 0.5*h, y and 1.0f retail's registers (26 off,
# 9 with v[1]): the falloff's first statement right after fx makes the constant there.
FX = I20 + "float fx = m_points[index].x / (0.5f * field_0x110.x);\n"
FY = I20 + "float fy = m_points[index].y / (0.5f * field_0x110.y);\n"
REPL["f_split"] = [(FX + FY + FO, FX + I20 + "float falloff = 1.0f - fx * fx;\n" + FY
                    + I20 + "falloff *= 1.0f - fy * fy;\n")]

# f_split: 53 rows, @N unchanged. Case 0 is retail's but for fx (f10, retail f8) and the point's
# x / px (f8, retail f10). colsim on f_split's graph: fx numbered above waveY, and px and the
# point's x (a common subexpression, v72) numbered between waveY and the falloff, give case 0
# retail's registers (22 off: v[1]'s group and case 1's head; 5 with v[1]). As locals of case 0's
# i loop declared C style in that order (fx, waveY, px, the point's x, falloff, fy, py): the
# point's x is used twice, so it keeps its declared node.
PX0 = "    float px;\n"
WY0 = I20 + "float waveY = m_waveY[row + i];\n"
PXS = I20 + "px = scale * m_points[index].x + screen[0];\n"
PYS = I20 + "float py = scale * m_points[index].y + screen[1];\n"
FS_NEW = (FX + I20 + "float falloff = 1.0f - fx * fx;\n" + FY + I20 + "falloff *= 1.0f - fy * fy;\n")
DECL0 = (I20 + "float fx;\n" + I20 + "float waveY;\n" + I20 + "float px;\n" + I20 + "float pointX;\n"
         + I20 + "float falloff;\n" + I20 + "float fy;\n" + I20 + "float py;\n")
CNT0 = I20 + "count = m_counts[0] + 1;\n"
REPL["x_c0"] = [
    (PX0, ""),
    (CNT0 + I20 + "index = column", DECL0 + CNT0 + I20 + "index = column"),
    (WY0, I20 + "waveY = m_waveY[row + i];\n"),
    (FX + FY + FO, I20 + "pointX = m_points[index].x;\n"
     + I20 + "fx = pointX / (0.5f * field_0x110.x);\n" + I20 + "falloff = 1.0f - fx * fx;\n"
     + I20 + "fy = m_points[index].y / (0.5f * field_0x110.y);\n" + I20 + "falloff *= 1.0f - fy * fy;\n"),
    (PXS, I20 + "px = scale * pointX + screen[0];\n"),
    (PYS, I20 + "py = scale * m_points[index].y + screen[1];\n"),
]

# x_c0: 45 rows. Case 0 is retail's; left are v[1]'s group and case 1's head. But the point's x
# no longer a common subexpression takes one optimizer name: Draw's first constant @846 -> @845
# (retail @871; Draw's optimizer gap 208 -> 207, retail 208). count shared by both cases again
# (case 1 assigns the function-scope count) gives one back: (0, +1), code identical in W61G4c.
REPL["x_c0_cnt"] = REPL["x_c0"] + [(I20 + "int count = m_counts[0] + 1;\n", I20 + "count = m_counts[0] + 1;\n")]

# x_c0_cnt: 45 rows, code identical to x_c0, @N back to the start's (Draw's gaps 117/208, first
# constant @846). Applied (with f_split's falloff), together with W61G4b o_col1 and W61G4c pl_both2
# but count: count is shared by both cases again (case 1 declares only px of its own).
