"""Wave 42, RenderWare/RpDMorphGeometry.c: fn_80442C24, the frame allocation and the interpolator
count's register."""
SCORE = ["fn_80442C24"]
NL = chr(10)
FS = ("    u32 size = numFrames * sizeof(R1DMorphFrame);" + NL + "    R1DMorphInterpolator *interpolator = &animation->interpolators[index];" + NL +
      "    u32 i;" + NL + "    interpolator->frames = (R1DMorphFrame *)rwAlloc(size, 0x30122);" + NL)
FS2 = ("    R1DMorphInterpolator *interpolator = &animation->interpolators[index];" + NL + "    u32 i;" + NL +
       "    interpolator->frames = (R1DMorphFrame *)rwAlloc(numFrames * sizeof(R1DMorphFrame), 0x30122);" + NL)
E1 = "        error.errorCode = fn_8047DC28(0x80000013, size);" + NL + "        fn_8047DB84(&error);" + NL + "        return NULL;" + NL + "    }" + NL + "    memset(interpolator->frames, 0, size);"
E2 = "        error.errorCode = fn_8047DC28(0x80000013, numFrames * sizeof(R1DMorphFrame));" + NL + "        fn_8047DB84(&error);" + NL + "        return NULL;" + NL + "    }" + NL + "    memset(interpolator->frames, 0, numFrames * sizeof(R1DMorphFrame));"
CALL = "    animation = R1DMorphAnimationCreate(numInterpolators);"
SIG = "static inline R1DMorphAnimation *R1DMorphAnimationCreate(u32 numInterpolators) {"
REPL = {
    "base": [],
    "nosize": [(FS, FS2), (E1, E2)],
    "sint": [(SIG, "static inline R1DMorphAnimation *R1DMorphAnimationCreate(s32 numInterpolators) {")],
    "nosize_sint": [(FS, FS2), (E1, E2), (SIG, "static inline R1DMorphAnimation *R1DMorphAnimationCreate(s32 numInterpolators) {")],
}
