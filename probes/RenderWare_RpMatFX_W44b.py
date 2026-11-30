"""Wave 44 (w5): fn_804A1A08 round 2: the addressing read with an `if` (GC/2.7 keeps the branch
then) inside an inline function, so that its result is a value of its own (retail: r3, copied to r6)."""
import os
exec(open(os.path.join(os.path.dirname(__file__), "RenderWare_RpMatFX_W44.py")).read().split("INL = {")[0])
U = "((texture->filterAddressing >> 8) & 0xF)"
V = "((texture->filterAddressing >> 12) & 0xF)"
def inl(rt, lt, locs, order="uv"):
    b = "static inline %s MatFXTexAddressing(const RwTexture *texture) {\n" % rt
    if locs:
        if order == "uv":
            b += "    u32 u = %s;\n    u32 v = %s;\n" % (U, V)
        else:
            b += "    u32 v = %s;\n    u32 u = %s;\n" % (V, U)
        b += "    %s result = 0;\n\n    if (u == v) result = v;\n" % lt
    else:
        b += "    %s result = 0;\n\n    if (%s == %s) result = %s;\n" % (lt, U, V, V)
    return b + "    return result;\n}\n\n"
S1 = "    texture->filterAddressing = (texture->filterAddressing & 0xFFFF00FF) | (((addressing << 8) & 0xF00) | ((addressing << 12) & 0xF000));\n"
S2 = "    texture->filterAddressing = (texture->filterAddressing & 0xFFFF00FF) | (((addressing << 12) & 0xF000) | ((addressing << 8) & 0xF00));\n"
REPL = {}
for rt in ("s32", "u32"):
    for lt in ("s32", "u32"):
        for locs in (0, 1, 2):
            for sk, sv in (("s1", S1), ("s2", S2)):
                REPL["i_%s_%s_%d_%s" % (rt, lt, locs, sk)] = [(OLDSEL, SEL), (SIG, inl(rt, lt, locs, "uv" if locs < 2 else "vu") + SIG), (OLDSET, sv)]
# in place, no inline
INP = """    if (baseTexture != NULL) {
        u32 u = (baseTexture->filterAddressing >> 8) & 0xF;
        u32 v = (baseTexture->filterAddressing >> 12) & 0xF;
        s32 mode = 0;
        if (u == v) mode = v;
        addressing = mode;
        filter = baseTexture->filterAddressing & 0xFF;
    } else {
        u32 u = (heightTexture->filterAddressing >> 8) & 0xF;
        u32 v = (heightTexture->filterAddressing >> 12) & 0xF;
        s32 mode = 0;
        if (u == v) mode = v;
        addressing = mode;
        filter = heightTexture->filterAddressing & 0xFF;
    }
"""
REPL["inplace_s1"] = [(OLDSEL, INP), (OLDSET, S1)]
