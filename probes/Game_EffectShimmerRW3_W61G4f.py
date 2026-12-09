"""Wave 61 (agent G4): Draw, relative to src with W61G4e x_c0_cnt applied (45 rows; case 0 is
retail's). colsim on that graph (autowant, v37 corrected to 7): case 1's head and its i loop are
retail's when (1) the falloff is built as in case 0 (its first value 1 - fx*fx right after fx,
the 1.0f constant loaded ahead of fy's temporaries, falloffX gone) with px after it, so screen[0]
is loaded after 0.5*h (B93: screen[0] f0 and 1.0f f5 as in retail), and (2) the limit's
conversion is made ahead of the phase (freq, limit, phase: the conversion constant f6 and
twoPi*phase f5). With v[1] also numbered right, colsim predicts 0 floats off."""

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]

I8 = " " * 8
I20 = " " * 20
FX1 = I20 + "fx = m_points[offset].x / (0.5f * field_0x110.x);\n"
PX1 = I20 + "px = scale * m_points[offset].x + screen[0];\n"
FY1 = I20 + "fy = m_points[offset].y / (0.5f * field_0x110.y);\n"
FO1 = (I20 + "float falloffX = 1.0f - fx * fx;\n" + I20 + "falloffY = 1.0f - fy * fy;\n"
       + I20 + "falloff = falloffX * falloffY;\n")
FO1_NEW = (FX1 + I20 + "falloff = 1.0f - fx * fx;\n" + FY1 + I20 + "falloffY = 1.0f - fy * fy;\n"
           + I20 + "falloff *= falloffY;\n" + PX1)
FR = I8 + "freq = twoPi / m_waveLength.x;\n"
PH = I8 + "phase = twoPi * m_phaseX / m_cycle.x;\n"
LI = I8 + "limit = (s32)field_0x13C;\n"
REPL = {
    "c1_fo": [(FX1 + PX1 + FY1 + FO1, FO1_NEW)],
    "c1_fo_flp": [(FX1 + PX1 + FY1 + FO1, FO1_NEW), (FR + PH + LI, FR + LI + PH)],
}

# Results: c1_fo 32 rows, c1_fo_flp 27 (@N unchanged in both). c1_fo_flp applied: every row left
# is v[1]'s (f1 here, f2 in retail) and the registers that follow from it (uEnd/vEnd of both case
# heads, the quad loop's and the set-up's f1/f2); the instruction order is retail's throughout.
# colsim on the applied source: 0 floats off when v[1]'s node (the front-end common subexpression
# v74) is numbered 32.5-48.5 (below case 0's vEnd, v48: an inner block's local) or 221.5 and up
# (a back-end temporary made at case 1's head or later), 17 where it is; moving case 0's
# waveX/uEnd/vEnd above u[1]'s common subexpression (v75) instead also gives retail's colours.
