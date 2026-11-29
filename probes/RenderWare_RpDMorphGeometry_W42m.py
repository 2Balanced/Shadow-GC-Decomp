"""Wave 42, RenderWare/RpDMorphGeometry.c: fn_80442C24, the frame helper's signature."""
import os
SCORE = ["fn_80442C24"]
NL = chr(10)
F = 'static inline R1DMorphAnimation *R1DMorphAnimationCreateFrames(R1DMorphAnimation *animation,\n                                                               u32 index, u32 numFrames) {\n    u32 size;\n    R1DMorphInterpolator *interpolator;\n    u32 i;\n    size = numFrames;\n    size *= sizeof(R1DMorphFrame);\n    interpolator = &animation->m_interpolators[index];\n    interpolator->m_frames = (R1DMorphFrame *)rwAlloc(size, 0x30122);\n    if (interpolator->m_frames == NULL) {\n        R1Error error;\n        error.pluginID = 0x122;\n        error.errorCode = fn_8047DC28(0x80000013, size);\n        fn_8047DB84(&error);\n        return NULL;\n    }\n    memset(interpolator->m_frames, 0, size);\n    for (i = 0; i < numFrames; i++) {\n        interpolator->m_frames[i].m_nextFrame = (u32)-1;\n    }\n    interpolator->m_numFrames = numFrames;\n    return animation;\n}\n'  # the source snapshot this table was written against
CALL = "            if (R1DMorphAnimationCreateFrames(animation, i, numFrames) == NULL) return NULL;"
def helper(sig, interp_line, ret):
    body = F.replace("static inline R1DMorphAnimation *R1DMorphAnimationCreateFrames(R1DMorphAnimation *animation," + NL +
                     "                                                               u32 index, u32 numFrames) {", sig)
    body = body.replace("    interpolator = &animation->m_interpolators[index];" + NL, interp_line)
    body = body.replace("    R1DMorphInterpolator *interpolator;" + NL, "" if "R1DMorphInterpolator *interpolator," in sig else "    R1DMorphInterpolator *interpolator;" + NL)
    body = body.replace("    return animation;", "    return " + ret + ";")
    return body
REPL = {
    "base": [],
    "ptr": [(F, helper("static inline R1DMorphInterpolator *R1DMorphInterpolatorCreateFrames(R1DMorphInterpolator *interpolator, u32 numFrames) {", "", "interpolator")),
            (CALL, "            if (R1DMorphInterpolatorCreateFrames(&animation->m_interpolators[i], numFrames) == NULL) return NULL;")],
    "ptr2": [(F, helper("static inline R1DMorphInterpolator *R1DMorphInterpolatorCreateFrames(u32 numFrames, R1DMorphInterpolator *interpolator) {", "", "interpolator")),
            (CALL, "            if (R1DMorphInterpolatorCreateFrames(numFrames, &animation->m_interpolators[i]) == NULL) return NULL;")],
    "ret_interp": [(F, helper("static inline R1DMorphAnimation *R1DMorphAnimationCreateFrames(R1DMorphAnimation *animation," + NL +
                     "                                                               u32 index, u32 numFrames) {", "    interpolator = &animation->m_interpolators[index];" + NL, "animation"))],
}
