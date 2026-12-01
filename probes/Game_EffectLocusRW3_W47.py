"""Wave 47 (g3): EffectLocusRW3's .rodata: <cmath>'s inline sqrtf leaves its two static doubles
(0.5, 3.0) at the start of .rodata, which retail does not have."""
SCORE = ["BuildVertices__Q36Effect3RW314EffectLocusRW3Fv"]
REPL = {"base": [], "no_cmath": [("#include <cmath>\n", "")]}
# BuildVertices (trace, float class): retail colours color[0] f31, the int-to-float constant f30,
# the twelve scales f29-f18 and color[1..3] f17-f15; GC/2.7 has the constant, color[0], color[1..3]
# (numbered above the scales), then the scales. The colour as four scalars at several places.
import re as _re
_SRC = open("src/Game/EffectLocusRW3.cpp", encoding="utf-8").read().replace("\r\n", "\n")
_A = "    float color[4] = {lastR, lastG, lastB, lastA};\n"
def _scal(text, decl_old, decl_new):
    return text.replace(decl_old, decl_new)
REPL["base"] = []
_SC = "    float scaleR = "
for where in ["at", "top", "before_scales"]:
    for order in ["0123", "3210"]:
        decl = "".join("    float color%s = %s;\n" % (k, ["lastR", "lastG", "lastB", "lastA"][int(k)]) for k in order)
        pairs = []
        if where == "at":
            pairs.append((_A, decl))
        else:
            pairs.append((_A, "".join("    color%s = %s;\n" % (k, ["lastR", "lastG", "lastB", "lastA"][int(k)]) for k in order)))
            d2 = "".join("    float color%s;\n" % k for k in order)
            if where == "top":
                pairs.append(("    Mtx34f matrix;\n", d2 + "    Mtx34f matrix;\n"))
            else:
                pairs.append((_SC, d2 + _SC))
        for k in range(4):
            for ctx in ["            color[%d] = s", "        color[%d] *=", "= color[%d] *", "                color[%d] = top"]:
                pairs.append((ctx % k, (ctx % k).replace("color[%d]" % k, "color%d" % k)))
        pairs.append(("color[0] = color[1] = color[2] = color[3] = 1.0f", "color0 = color1 = color2 = color3 = 1.0f"))
        REPL["scal_%s_%s" % (where, order)] = pairs
