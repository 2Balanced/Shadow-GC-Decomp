"""Wave 42, RenderWare/RpDMorphGeometry.c: fn_80442C24, the frame allocation's argument order."""
import os
SCORE = ["fn_80442C24"]
NL = chr(10)
F = 'static inline R1DMorphAnimation *R1DMorphAnimationCreateFrames(R1DMorphAnimation *animation,\n                                                               u32 index, u32 numFrames) {\n    u32 size;\n    R1DMorphInterpolator *interpolator;\n    u32 i;\n    size = numFrames;\n    size *= sizeof(R1DMorphFrame);\n    interpolator = &animation->m_interpolators[index];\n    interpolator->m_frames = (R1DMorphFrame *)rwAlloc(size, 0x30122);\n    if (interpolator->m_frames == NULL) {\n        R1Error error;\n        error.pluginID = 0x122;\n        error.errorCode = fn_8047DC28(0x80000013, size);\n        fn_8047DB84(&error);\n        return NULL;\n    }\n    memset(interpolator->m_frames, 0, size);\n    for (i = 0; i < numFrames; i++) {\n        interpolator->m_frames[i].m_nextFrame = (u32)-1;\n    }\n    interpolator->m_numFrames = numFrames;\n    return animation;\n}\n'  # the source snapshot this table was written against
def mk(alloc, err, mem, decl, pre):
    body = ("static inline R1DMorphAnimation *R1DMorphAnimationCreateFrames(R1DMorphAnimation *animation," + NL +
            "                                                               u32 index, u32 numFrames) {" + NL + decl + pre +
            "    " + alloc + NL +
            "    if (interpolator->m_frames == NULL) {" + NL + "        R1Error error;" + NL + "        error.pluginID = 0x122;" + NL +
            "        error.errorCode = fn_8047DC28(0x80000013, " + err + ");" + NL + "        fn_8047DB84(&error);" + NL + "        return NULL;" + NL + "    }" + NL +
            "    memset(interpolator->m_frames, 0, " + mem + ");" + NL +
            "    for (i = 0; i < numFrames; i++) {" + NL + "        interpolator->m_frames[i].m_nextFrame = (u32)-1;" + NL + "    }" + NL +
            "    interpolator->m_numFrames = numFrames;" + NL + "    return animation;" + NL + "}" + NL)
    return [(F, body)]
E = "numFrames * sizeof(R1DMorphFrame)"
D1 = "    R1DMorphInterpolator *interpolator;" + NL + "    u32 i;" + NL
REPL = {
    "base": [],
    "inl": mk("interpolator->m_frames = (R1DMorphFrame *)rwAlloc(" + E + ", 0x30122);", E, E, D1, "    interpolator = &animation->m_interpolators[index];" + NL),
    "inl_direct": mk("interpolator->m_frames = (R1DMorphFrame *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(" + E + ", 0x30122);", E, E, D1, "    interpolator = &animation->m_interpolators[index];" + NL),
    "direct_size": mk("interpolator->m_frames = (R1DMorphFrame *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(size, 0x30122);", "size", "size",
                      "    u32 size;" + NL + D1, "    size = numFrames;" + NL + "    size *= sizeof(R1DMorphFrame);" + NL + "    interpolator = &animation->m_interpolators[index];" + NL),
    "direct_size2": mk("interpolator->m_frames = (R1DMorphFrame *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(size, 0x30122);", "size", "size",
                      "    u32 size;" + NL + D1, "    interpolator = &animation->m_interpolators[index];" + NL + "    size = numFrames;" + NL + "    size *= sizeof(R1DMorphFrame);" + NL),
}
