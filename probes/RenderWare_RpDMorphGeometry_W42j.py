"""Wave 42, RenderWare/RpDMorphGeometry.c: fn_80442C24 (animation stream read), round 4: the frame
allocation's order."""
SCORE = ["fn_80442C24"]
NL = chr(10)
A = "    size = numFrames;" + NL
B = "    size *= sizeof(R1DMorphFrame);" + NL
C = "    interpolator = &animation->m_interpolators[index];" + NL
M = "    interpolator->m_frames = (R1DMorphFrame *)rwAlloc(size, 0x30122);" + NL
CUR = A + B + C + M
REPL = {
    "base": [],
    "cab": [(CUR, C + A + B + M)],
    "acb": [(CUR, A + C + B + M)],
    "inl": [(CUR, A + B + C + "    interpolator->m_frames = (R1DMorphFrame *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(size, 0x30122);" + NL)],
    "inl_cab": [(CUR, C + A + B + "    interpolator->m_frames = (R1DMorphFrame *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(size, 0x30122);" + NL)],
}
