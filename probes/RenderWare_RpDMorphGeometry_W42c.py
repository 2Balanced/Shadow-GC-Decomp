"""Wave 42, RenderWare/RpDMorphGeometry.c: fn_80442C24, the frame allocation through the
animation."""
SCORE = ["fn_80442C24"]
NL = chr(10)
OLD = """    u32 size = numFrames * sizeof(R1DMorphFrame);
    R1DMorphInterpolator *interpolator = &animation->interpolators[index];
    u32 i;
    interpolator->frames = (R1DMorphFrame *)rwAlloc(size, 0x30122);
    if (interpolator->frames == NULL) {
        R1Error error;
        error.pluginID = 0x122;
        error.errorCode = fn_8047DC28(0x80000013, size);
        fn_8047DB84(&error);
        return NULL;
    }
    memset(interpolator->frames, 0, size);
    for (i = 0; i < numFrames; i++) {
        interpolator->frames[i].nextFrame = (u32)-1;
    }
    interpolator->numFrames = numFrames;
"""
NEW = OLD.replace("    R1DMorphInterpolator *interpolator = &animation->interpolators[index];\n", "").replace("interpolator->", "animation->interpolators[index].")
NEW2 = NEW.replace("    u32 size = numFrames * sizeof(R1DMorphFrame);\n    u32 i;\n", "    u32 i;\n    u32 size = numFrames * sizeof(R1DMorphFrame);\n")
NEW3 = OLD.replace("    u32 size = numFrames * sizeof(R1DMorphFrame);\n    R1DMorphInterpolator *interpolator = &animation->interpolators[index];\n    u32 i;\n",
                   "    R1DMorphInterpolator *interpolator;\n    u32 size;\n    u32 i;\n    size = numFrames * sizeof(R1DMorphFrame);\n    interpolator = &animation->interpolators[index];\n")
NEW4 = OLD.replace("    u32 size = numFrames * sizeof(R1DMorphFrame);\n    R1DMorphInterpolator *interpolator = &animation->interpolators[index];\n    u32 i;\n",
                   "    u32 i;\n    R1DMorphInterpolator *interpolator;\n    u32 size;\n    size = numFrames * sizeof(R1DMorphFrame);\n    interpolator = &animation->interpolators[index];\n")
REPL = {"base": [], "direct": [(OLD, NEW)], "direct2": [(OLD, NEW2)], "late": [(OLD, NEW3)], "late2": [(OLD, NEW4)]}
