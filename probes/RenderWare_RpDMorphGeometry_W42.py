"""Wave 42, RenderWare/RpDMorphGeometry.c: fn_80442C24 (animation stream read)."""
SCORE = ["fn_80442C24"]
NL = chr(10)
IA = ("        R1DMorphInterpolator *interpolator;" + NL + "        u32 i;" + NL)
IB = ("        u32 i;" + NL + "        R1DMorphInterpolator *interpolator;" + NL)
CA = ("    R1DMorphAnimation *animation;" + NL + "    u32 size = numInterpolators * sizeof(R1DMorphInterpolator) + sizeof(R1DMorphAnimation);" + NL)
CB = ("    u32 size = numInterpolators * sizeof(R1DMorphInterpolator) + sizeof(R1DMorphAnimation);" + NL + "    R1DMorphAnimation *animation;" + NL)
FA = ("    u32 size = numFrames * sizeof(R1DMorphFrame);" + NL + "    R1DMorphInterpolator *interpolator = &animation->interpolators[index];" + NL)
FB = ("    R1DMorphInterpolator *interpolator = &animation->interpolators[index];" + NL + "    u32 size = numFrames * sizeof(R1DMorphFrame);" + NL)
D = ("    u32 length;" + NL + "    u32 chunkVersion;" + NL + "    u32 version;" + NL + "    u32 field1;" + NL + "    u32 numInterpolators;" + NL + "    u32 field3;" + NL + "    R1DMorphAnimation *animation;" + NL + "    u32 i;" + NL)
D2 = ("    u32 length;" + NL + "    u32 chunkVersion;" + NL + "    u32 version;" + NL + "    u32 field1;" + NL + "    u32 numInterpolators;" + NL + "    u32 field3;" + NL + "    u32 i;" + NL + "    R1DMorphAnimation *animation;" + NL)
REPL = {"base": []}
for a, ia in (("I0", []), ("I1", [(IA, IB)])):
    for b, ca in (("C0", []), ("C1", [(CA, CB)])):
        for c, fa in (("F0", []), ("F1", [(FA, FB)])):
            for d, dd in (("D0", []), ("D1", [(D, D2)])):
                REPL[a + b + c + d] = ia + ca + fa + dd
