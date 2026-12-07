"""Wave 53 (R2): fn_8044D344 with each hierarchy mode in an inline function (the parameters then
become the expansion's values, numbered above the caller's)."""
import os
SCORE = ["fn_8044D344"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"),
            encoding="utf-8", newline="").read().replace("\r\n", "\n")
SIG = "void fn_8044D344(R2Matrix *out, R2Skin *skin, R2Matrix *ltm, R2HAnimHierarchy *hierarchy) {"
a = _src.index(SIG)
b = _src.index("\n}\n", a) + 3
OLD = _src[a:b]
B1 = OLD[OLD.index("        if (hierarchy->flags & 0x2) {\n") + len("        if (hierarchy->flags & 0x2) {\n"):OLD.index("        } else if (hierarchy->flags & 0x4000) {\n")]
def ded(s, n=8):
    return "".join((l[n:] if l.startswith(" " * n) else l) + "\n" for l in s.rstrip("\n").split("\n"))
INC_OLD = "                for (i = 0; i < numUsedBones; i++) {\n"
INC = "                    b3++;\n                    b2++;\n                    usedBones++;\n"
def V(params="R2Matrix *out, R2Skin *skin, R2Matrix *ltm, R2HAnimHierarchy *hierarchy", args="out, skin, ltm, hierarchy", body=None, for4=True, decl=None):
    bb = B1
    if for4:
        bb = bb.replace(INC_OLD, "                for (i = 0; i < numUsedBones; i++, b3++, b2++, usedBones++) {\n").replace(INC, "")
    if decl is not None:
        d0 = bb.index("            R2Matrix inverse;\n"); d1 = bb.index("\n\n", d0) + 1
        bb = bb[:d0] + decl + bb[d1:]
    inl = "#pragma inline_max_size(4096)\nstatic inline void SkinBonesFromFrames(%s) {\n%s}\n\n" % (params, ded(bb))
    new = OLD.replace(B1, "            SkinBonesFromFrames(%s);\n" % args)
    return [(OLD, inl + new)]
REPL = {"i4": V(), "iw": V(for4=False)}
DL = {"v": "    R2Matrix inverse;\n", "w": "    R2Matrix boneToWorld;\n", "l": "    const R2Matrix *last;\n", "u": "    const u8 *usedBones;\n",
      "i": "    u32 i;\n", "m": "    const R2Matrix *matrices;\n", "n": "    u32 numUsedBones;\n", "t": "    const R2Matrix *boneLTM;\n"}
for o in ("vwmnliut", "vwmniult", "vwluimnt", "vwtmnliu"):
    REPL["d_" + o] = V(decl="".join(DL[c] for c in o))
