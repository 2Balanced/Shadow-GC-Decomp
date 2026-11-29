"""Wave 42, RenderWare/RpDMorphGeometry.c: fn_80442C24 (animation stream read), round 3."""
SCORE = ["fn_80442C24"]
NL = chr(10)
CA = "    u32 size = numInterpolators * sizeof(R1DMorphInterpolator) + sizeof(R1DMorphAnimation);" + NL
CF = ("    u32 size = numFrames * sizeof(R1DMorphFrame);" + NL + "    R1DMorphInterpolator *interpolator = &animation->m_interpolators[index];" + NL + "    u32 i;" + NL)
CALL = "    animation = R1DMorphAnimationCreate(numInterpolators);" + NL
REPL = {
    "base": [],
    "ca1": [(CA, "    u32 size = sizeof(R1DMorphAnimation) + numInterpolators * sizeof(R1DMorphInterpolator);" + NL)],
    "ca2": [(CA, "    u32 size;" + NL), ("    animation = (R1DMorphAnimation *)rwAlloc(size, 0x3001E);", "    size = numInterpolators * sizeof(R1DMorphInterpolator) + sizeof(R1DMorphAnimation);" + NL + "    animation = (R1DMorphAnimation *)rwAlloc(size, 0x3001E);")],
    "cf1": [(CF, "    u32 size;" + NL + "    R1DMorphInterpolator *interpolator;" + NL + "    u32 i;" + NL + "    size = numFrames;" + NL + "    size *= sizeof(R1DMorphFrame);" + NL + "    interpolator = &animation->m_interpolators[index];" + NL)],
    "cf2": [(CF, "    R1DMorphInterpolator *interpolator;" + NL + "    u32 size;" + NL + "    u32 i;" + NL + "    interpolator = &animation->m_interpolators[index];" + NL + "    size = numFrames * sizeof(R1DMorphFrame);" + NL)],
    "callc": [(CALL, "    {" + NL + "        u32 count = numInterpolators;" + NL + "        animation = R1DMorphAnimationCreate(count);" + NL + "    }" + NL)],
}
