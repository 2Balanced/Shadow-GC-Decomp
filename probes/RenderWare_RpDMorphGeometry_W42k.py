"""Wave 42, RenderWare/RpDMorphGeometry.c: fn_80442C24 (animation stream read), round 5."""
SCORE = ["fn_80442C24"]
NL = chr(10)
A = "    size = numFrames;" + NL
B = "    size *= sizeof(R1DMorphFrame);" + NL
C = "    interpolator = &animation->m_interpolators[index];" + NL
M = "    interpolator->m_frames = (R1DMorphFrame *)rwAlloc(size, 0x30122);" + NL
CUR = A + B + C + M
REPL = {
    "base": [],
    "tag": [(CUR, A + B + C + "    {" + NL + "        u32 tag = 0x30122;" + NL + "        interpolator->m_frames = (R1DMorphFrame *)rwAlloc(size, tag);" + NL + "    }" + NL)],
    "argsz": [(CUR, A + C + "    interpolator->m_frames = (R1DMorphFrame *)rwAlloc(size *= sizeof(R1DMorphFrame), 0x30122);" + NL)],
    "mul_in_call": [(CUR, A + C + "    interpolator->m_frames = (R1DMorphFrame *)rwAlloc(size * sizeof(R1DMorphFrame), 0x30122);" + NL)],
}
