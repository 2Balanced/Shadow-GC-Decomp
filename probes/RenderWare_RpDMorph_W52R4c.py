"""Wave 52 (R4): fn_80443A74, run loops as static inline functions with their own run/point/k
counters (wave 51: retail's `li run,0; mr point,run` copies appear only in expanded inline loops;
retail has them in the normal, prelight and texture loops, not in the vertex loop)."""
import itertools, os, re
SCORE = ["fn_80443A74"]
_o = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpDMorph.c"), encoding="utf-8").read().replace("\r\n", "\n")
A = _o.index("R1Atomic *fn_80443A74(R1Atomic *atomic) {")
FN = _o[A:_o.index("\n}\n", A) + 3]
def block(flag):
    s = FN.index("                if (target->m_flags & %s) {\n" % flag)
    e = FN.index("\n                }\n", s) + len("\n                }\n")
    return FN[s:e]
BL = {f: block(f) for f in ("2", "0x10", "8", "4")}
def inner(b):
    # the loop body from 'u32 run = 0;' to the end of the for, dedented by 16
    lines = b.split("\n")[1:-2]
    return "\n".join(l[16:] if l.startswith(" " * 16) else l for l in lines) + "\n"
def helper(name, params, b, init):
    body = inner(b)
    body = body.replace("    u32 run = 0;\n    u32 point = run;\n    u32 k = 0;\n", init)
    return "static inline void %s(%s) {\n%s}\n\n" % (name, params, body)
INITS = {
    "prun": "    u32 run = 0;\n    u32 point = run;\n    u32 k = 0;\n",
    "p0": "    u32 run = 0;\n    u32 point = 0;\n    u32 k = 0;\n",
    "sep": "    u32 run;\n    u32 point;\n    u32 k;\n    run = 0;\n    point = 0;\n    k = 0;\n",
}
V3P = "R1V3d *vertices, R1V3d *deltaVertices, R1DMorphTarget *target, float delta"
NP = "R1V3d *normals, R1V3d *deltaNormals, R1DMorphTarget *target, float delta"
TP = "float *texCoords, float *deltaTexCoords, R1DMorphTarget *target, float delta"
PP = "u8 *preLitLum, u8 *deltaPreLitLum, R1DMorphTarget *target, R1DMorphGeometryData *data, R1DMorphAtomicData *atomicData, u32 i"
CALLS = {"2": ("DMorphRunsV", V3P, "vertices, deltaVertices, target, delta"),
         "0x10": ("DMorphRunsN", NP, "normals, deltaNormals, target, delta"),
         "4": ("DMorphRunsT", TP, "texCoords, deltaTexCoords, target, delta"),
         "8": ("DMorphRunsP", PP, "preLitLum, deltaPreLitLum, target, data, atomicData, i")}
REPL = {"cur": []}
for which in (("0x10", "8", "4"), ("2", "0x10", "8", "4"), ("0x10", "4"), ("0x10",), ("8",), ("4",), ("2",)):
    for ik, init in INITS.items():
        new = FN
        helpers = ""
        for f in which:
            name, params, args = CALLS[f]
            helpers += helper(name, params, BL[f], init)
            new = new.replace(BL[f], "                if (target->m_flags & %s) {\n                    %s(%s);\n                }\n" % (f, name, args))
        REPL["%s_%s" % ("-".join(which), ik)] = [(FN, helpers + new)]
